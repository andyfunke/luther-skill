import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SKILL = Path(__file__).resolve().parents[1] / "skills/luther"
sys.path.insert(0, str(SKILL / "scripts"))
from export_handshakes import export


class FieldTest(unittest.TestCase):
    def test_module_is_reachable(self):
        self.assertIn("references/field-test.md", (SKILL / "SKILL.md").read_text("utf8"))
        guide = (SKILL / "references/field-test.md").read_text("utf8")
        self.assertIn("https://atlas.staticdomains.app/", guide)
        self.assertIn("export_handshakes.py", guide)

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.run_dir = Path(folder.name) / "run"
        self.dest = self.run_dir.parent / "exports"
        self.source = self.run_dir / "receipts/records.jsonl"
        self.source.parent.mkdir(parents=True)
        entry = dict(name="R.run", exchange="wire/execute",
                     occurrence=dict(ticket="wire", phase="execute", operator="horus.wire"))
        self.data = json.dumps(dict(record=entry)).encode() + b"\n"
        self.source.write_bytes(self.data)
        self.audit = dict(last_line_sha256=hashlib.sha256(self.data.rstrip()).hexdigest(),
                          handshakes=dict(bound_pairs=["wire/execute"], exchanges=1, holds_by_reason={}),
                          exchanges=[dict(ticket="wire", operator="horus.wire", request="a", reply="b")],
                          interrupted=[])

    def invoke(self, status=0, change=False):
        def auditor(*args, **kwargs):
            if change:
                self.source.write_bytes(self.data * 2)
            return subprocess.CompletedProcess([], status, json.dumps(self.audit), "bad chain")
        with patch.object(Path, "is_file", return_value=True), patch("subprocess.run", auditor):
            return export(self.run_dir, self.dest)

    def test_exact_bytes_and_no_overwrite(self):
        result = self.invoke()
        self.assertEqual(Path(result["file"]).read_bytes(), self.data)
        self.assertEqual(result["sha256"], hashlib.sha256(self.data).hexdigest())
        self.assertEqual(result["occurrence"]["ticket"], "wire")
        with self.assertRaises(FileExistsError):
            self.invoke()

    def test_failed_audit(self):
        with self.assertRaisesRegex(ValueError, "bad chain"):
            self.invoke(status=1)
        self.assertFalse(self.dest.exists())

    def test_changed_during_audit(self):
        with self.assertRaisesRegex(ValueError, "changed"):
            self.invoke(change=True)
        self.assertFalse(self.dest.exists())

    def test_review_is_not_execution(self):
        self.audit["handshakes"]["bound_pairs"] = ["wire/review"]
        with self.assertRaisesRegex(ValueError, "No verified"):
            self.invoke()

    def test_protect_run(self):
        with self.assertRaisesRegex(ValueError, "outside"):
            export(self.run_dir, self.run_dir / "copy")
