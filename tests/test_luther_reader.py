"""Run against a prepared Constellation checkout with its native Polaris module."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from luther_reader import bind, handoff, recipient_value

class Reader(unittest.TestCase):
    def setUp(self):
        self.row = dict(requests=[dict(question="Give two ideas"),
                                  dict(question="Second?", context={})],
                        answers=["A or B"])
        self.turn = dict(question="Give two ideas", answer="A or B")

    def test_turn(self):
        self.assertEqual(handoff(self.row), "absent")
        self.row["requests"][1]["context"]["conversation"] = [self.turn]
        self.assertEqual(handoff(self.row), "available")
        self.turn["answer"] = "A or C"
        self.assertIsNone(handoff(self.row))
        self.assertIsNone(handoff({}))

    def test_recipient(self):
        record = dict(ticket="t", revision="r", consumed=True, current=True)
        accepted = dict(record, value={"count": 0})
        wire = dict(record, reader={"count": 0})
        self.assertEqual(recipient_value(record, accepted, wire), "matched")
        wire["reader"] = {"count": False}
        self.assertEqual(recipient_value(record, accepted, wire), "mismatched")
        wire["revision"] = "old"
        self.assertIsNone(recipient_value(record, accepted, wire))

    def test_native(self):
        try:
            import polaris
        except ImportError:
            self.skipTest("Supply Constellation scripts on PYTHONPATH")
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "row.json"
            path.write_text(json.dumps(self.row))
            reader = bind(polaris, "rev", "Atlas", path, "turn", ["read"], handoff)
            frame = dict(ticket="T", operator="janus.compare", scope="ROOT",
                         address="A", attempt=1, revision="rev")
            claim = dict(input="turn", path=["read"], expected="available", counterexample="absent")
            def check():
                return reader.check(frame, dict(joined=claim), lambda key, obj: polaris.digest(obj))["status"]
            self.assertEqual(check(), "contradiction")
            claim.update(expected="absent", counterexample="available")
            self.assertEqual(check(), "corresponds")
            claim["path"] = ["other"]
            self.assertEqual(check(), "hold")
            claim["path"] = ["read"]
            path.write_text("{}")
            self.assertEqual(check(), "hold")
