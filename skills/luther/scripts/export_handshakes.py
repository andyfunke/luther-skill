"""Export one native Constellation log from a trusted checkout. No network access."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def export(run, destination):
    run = Path(run).resolve()
    destination = Path(destination).resolve()
    if destination.is_relative_to(run):
        raise ValueError("Choose an export folder outside the recorded run")
    source = run / "receipts/records.jsonl"
    auditor = Path("skills/chiron-constellation/scripts/audit_session.py")
    if not auditor.is_file():
        raise ValueError("Run from the trusted Constellation checkout for this session")
    data = source.read_bytes()
    result = subprocess.run(
        [sys.executable, "-B", "-X", "utf8", str(auditor), str(run)],
        capture_output=True, encoding="utf-8", check=False,
    )
    if result.returncode:
        raise ValueError(result.stderr.strip() or "Native audit failed")
    audit = json.loads(result.stdout)
    h = audit["handshakes"]
    if not data.splitlines() or hashlib.sha256(data.splitlines()[-1]).hexdigest() != audit["last_line_sha256"] or source.read_bytes() != data:
        raise ValueError("Journal changed or empty. Wait for a settled run and retry")
    pairs = set(h["bound_pairs"])
    steps = [s for s in audit["exchanges"] if s["ticket"] + "/execute" in pairs]
    if not steps:
        raise ValueError("No verified primary execution pair")
    step = next((s for s in steps if s["operator"] == "horus.wire"), steps[0])
    occurrence = next((r["occurrence"] for line in data.splitlines()
                       for r in [json.loads(line)["record"]]
                       if r["name"] == "R.run" and r["exchange"] == step["ticket"] + "/execute"), None)
    if not occurrence:
        raise ValueError("Missing execution record")
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "records.jsonl"
    with target.open("xb") as f:
        f.write(data)
    if target.read_bytes() != data:
        raise ValueError("Export differs from the original")
    return dict(file=str(target), sha256=hashlib.sha256(data).hexdigest(),
                occurrence=occurrence, request=step["request"], reply=step["reply"],
                exchanges=h["exchanges"], verified_pairs=len(pairs),
                holds=h["holds_by_reason"], interrupted=audit["interrupted"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(export(args.run, args.destination), indent=2))
    except (ValueError, OSError, KeyError, TypeError) as exc:
        parser.exit(1, f"Export stopped. {exc}\n")
