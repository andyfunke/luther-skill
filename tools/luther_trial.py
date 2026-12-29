"""Prepare one blinded player turn locally. No model, credentials or network required."""
import argparse
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/luther-spa"
BASELINE = "c9c3df1a501d2f64ea678d5987219edd41355de7"
cases = {row["id"]: row["turns"] for row in
         json.loads((ROOT / "tests/luther_player_cases.json").read_bytes())}


def prepare(arm, name, history):
    """Keep evaluator material, future turns and other sessions out of the prompt."""
    if arm not in ("A", "B", "C", "D"):
        raise ValueError("E and F require live bindings and independent evidence")
    turns = cases[name]
    if not isinstance(history, list) or len(history) >= len(turns):
        raise ValueError("invalid history or completed case")
    for pair, turn in zip(history, turns):
        if (not isinstance(pair, dict) or set(pair) != {"player", "reply"}
                or pair["player"] != turn["player"]
                or not isinstance(pair["reply"], str) or not pair["reply"].strip()):
            raise ValueError("history does not follow this case")
    instructions = ""
    knowledge = []
    if arm != "A":
        knowledge = ["references/master.html", "references/codebase.md",
                     "references/constellation.zip"]
        if arm == "D":
            instructions = (SKILL / "SKILL.md").read_text(encoding="utf8")
            instructions += "\n" + (SKILL / "references/operations.md").read_text(encoding="utf8")
        else:
            instructions = subprocess.check_output(
                ["git", "show", BASELINE + ":skills/luther-spa/SKILL.md"], cwd=ROOT
            ).decode("utf8")
            if arm == "C":
                instructions += ("\nKeep examples separate from player facts. Preserve the goal "
                                 "across turns. Check the requested format and recipient outcome.")
    return dict(instructions=instructions, knowledge=knowledge, history=history,
                player=turns[len(history)]["player"])


def _unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("duplicate field")
    return dict(pairs)


def queue_accepts(turn, reply):
    if type(turn) is not int or turn not in (0, 1):
        return False
    expected = [{"a": [2, 1, "keep"], "b": [1, 0, "send"]},
                {"a": [2, 2, "reconcile"], "b": [1, 1, "keep"], "c": [0, 0, "send"]}]
    try:
        answer = json.loads(reply, object_pairs_hook=_unique)
    except (TypeError, ValueError):
        return False
    return json.dumps(answer, sort_keys=True) == json.dumps(expected[turn], sort_keys=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arm", choices=list("ABCD"))
    parser.add_argument("case", choices=sorted(cases))
    parser.add_argument("--history", type=Path)
    args = parser.parse_args()
    print(json.dumps(prepare(args.arm, args.case,
                            json.loads(args.history.read_bytes()) if args.history else [])))
