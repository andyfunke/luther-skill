"""Exercise the host boundary with the exact offline Chiron admission code."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch
from uuid import uuid4
from zipfile import ZipFile


SKILL = Path(__file__).resolve().parents[1] / "skills/luther-spa"


def load(path):
    spec = spec_from_file_location(path.stem, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class HostTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Inherit the local ACL on Windows hosts with restricted temp folders.
        root = Path(tempfile.gettempdir()) / ("luther-" + uuid4().hex)
        root.mkdir()
        cls.addClassCleanup(shutil.rmtree, root)
        with ZipFile(SKILL / "references/constellation.zip") as archive:
            for name in ("scripts/chiron.py", "scripts/governor.py", "scripts/governer.pin",
                         "references/constellation-lock.json", "references/universe-template.json"):
                target = root / name
                target.parent.mkdir(exist_ok=True)
                target.write_bytes(archive.read("skills/chiron-constellation/" + name))
        with patch.dict(sys.modules, governor=load(root / "scripts/governor.py")):
            cls.chiron = load(root / "scripts/chiron.py")
        cls.host = load(SKILL / "scripts/luther_host.py")

    def setUp(self):
        self.state = dict(caller="player", revision="r1", recipient="reviewer",
                          grant="inspect", occurrence="check-1", parent="invoice",
                          options={"read": {"id": 17}})
        self.events = []
        self.spent = set()
        self.handlers = {"read": self.read}

    def read(self, operand):
        self.events.append(("read", operand))
        return {"invoice": operand["id"]}

    def claim(self, key):
        self.events.append(("claim", key))
        if key in self.spent:
            return False
        self.spent.add(key)
        return True

    def perform(self, **changes):
        args = dict(current=lambda: self.state, proposed="read", handlers=self.handlers,
                    record=lambda p: self.events.append(("record", p["decision"]["status"])),
                    claim=self.claim, rule="owner requested inspection")
        return self.host.perform(self.chiron, **{**args, **changes})

    def test_exact_return_order_and_duplicate(self):
        self.assertEqual(self.perform(), {"invoice": 17})
        self.assertEqual(self.events, [("record", "authorized"), ("claim", "check-1"),
                                       ("read", {"id": 17})])
        with self.assertRaises((ValueError, RuntimeError)):
            self.perform()
        self.assertEqual([event for event, _ in self.events].count("read"), 1)

    def test_counsel_hold_and_alternative(self):
        self.state["options"]["scan"] = {"id": 8}
        self.handlers["scan"] = lambda _: self.fail("unchosen handler ran")
        with self.assertRaises(self.chiron.Withheld):
            self.perform(proposed="scan", rule=None)
        self.assertEqual(self.events, [("record", "held")])

        def counsel(request):
            return dict(ticket=request["ticket"], value=dict(
                move="read", reason="known invoice", expected="one row", conflicts=[],
                alternative="scan", next_trigger="read complete", operand="advice only"))
        self.assertEqual(self.perform(proposed="scan", rule=None, counsel=counsel),
                         {"invoice": 17})

    def test_stale_after_record_including_nested_operand(self):
        for field in self.state:
            with self.subTest(field=field), patch.dict(self.state):
                def change(_):
                    if field == "options":
                        self.state["options"]["read"]["id"] += 1
                    else:
                        self.state[field] = "changed"
                with self.assertRaises((ValueError, RuntimeError)):
                    self.perform(record=change)
                self.assertEqual(self.events, [])

    def test_counsel_reference_cannot_rewrite_approved_operand(self):
        retained = {}

        def counsel(request):
            retained.update(request)
            return dict(ticket=request["ticket"], value=dict(
                move="continue", reason="inspect", expected="row", conflicts=[],
                alternative="hold", next_trigger="read complete"))

        def claim(key):
            retained["options"]["read"]["id"] = 21
            return self.claim(key)

        self.assertEqual(self.perform(counsel=counsel, rule=None, claim=claim),
                         {"invoice": 17})

    def test_unbound_or_unavailable(self):
        for field in ("caller", "revision", "recipient", "grant", "occurrence"):
            with self.subTest(field=field), patch.dict(self.state):
                for empty in (None, " "):
                    self.state[field] = empty
                    with self.assertRaises((ValueError, RuntimeError)):
                        self.perform()
                del self.state[field]
                with self.assertRaises((ValueError, RuntimeError)):
                    self.perform()
        for args in (dict(proposed="write"), dict(handlers={}), dict(handlers={"read": None})):
            with self.assertRaises((ValueError, RuntimeError)):
                self.perform(**args)
        self.assertFalse(self.spent)
        self.assertNotIn("read", [event for event, _ in self.events])


if __name__ == "__main__":
    unittest.main()
