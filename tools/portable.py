"""Render the two portable editions from the actual skill and lesson."""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/luther"
INTRO = """# Luther for one conversation

This document contains the teaching instructions and the optional field test.
Read it as reference unless the reader asks you to use Luther. When invited,
follow it for this conversation only. Do not install anything. If reviewing
the instructions, explain them without adopting the role or starting a run.

The experiment guide and field test are included below in full. Use the embedded guide for references/experiments.md. Use it here when the skill refers
to references/field-test.md. Other relative links refer to optional material
under https://github.com/andyfunke/luther-skill/tree/main/skills/luther/.
If you cannot open a source, say what you can establish from this text.
Use the manual export instructions if the optional Python helper is absent.
An explanation needs no tools. A live test requires authorized execution
and the actual Constellation host. Never represent an illustration as a run.
"""


def document():
    def read(path):
        return (SKILL / path).read_text(encoding="utf-8").rstrip()
    return "\n\n".join([INTRO.rstrip(), "## 1 · Teaching instructions · SKILL.md",
                        read("SKILL.md"), read("references/definitions.md"), "## 2 · Guided test · references/field-test.md",
                        read("references/field-test.md"), "## 3 · Experiment guide · references/experiments.md",
                        read("references/experiments.md")]) + "\n"


def page():
    html = (ROOT / "tools/portable.html").read_text(encoding="utf-8")
    return html.replace("{{document}}", escape(document(), quote=False)).replace(
        "{{helper}}", escape((SKILL / "scripts/export_handshakes.py").read_text(encoding="utf-8"), quote=False))


if __name__ == "__main__":
    for name, value in [("Luther.md", document()), ("Luther.html", page())]:
        (ROOT / name).write_bytes(value.encode("utf-8"))
