"""Keep the no-install handoff synchronized with both source files."""
from pathlib import Path
import sys
import unittest
from html import escape

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import portable


class Portable(unittest.TestCase):
    def test_portable_editions(self):
        text = (ROOT / "Luther.md").read_text("utf-8")
        page = (ROOT / "Luther.html").read_text("utf-8")
        self.assertEqual(text, portable.document())
        self.assertEqual(page, portable.page())
        self.assertIn(escape(text, quote=False), page)
        for src in ("SKILL.md", "references/field-test.md", "references/experiments.md"):
            self.assertIn((portable.SKILL / src).read_text("utf-8").rstrip(), text)
        self.assertNotIn("{{document}}", page)
        self.assertNotIn("{{helper}}", page)
