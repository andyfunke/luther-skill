"""Rebuild Luther from the committed wiki tree, ignoring working copy changes."""
import json
from pathlib import Path
import subprocess
import sys

SKILL = Path(__file__).resolve().parents[1] / "skills/luther"
REF = SKILL / "references"
REV = "d6c5e876e632cf39d490dd60fbd1e2c8e31a2db5"
SITE = "https://andyfunke.github.io/rha-luther/"
REPO = "https://github.com/andyfunke/rha-luther/blob/" + REV
FOLDERS = {
    "Experiments": "verification/experiments",
    "Research register": "research/representation",
    "Technological Charter": "foundations/charter",
    "Constellation operation register": "constellation/register",
    "Control and reliability": "foundations/control",
}


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((text.rstrip() + "\n").encode())


def build(wiki):
    def source(path):
        return subprocess.check_output(["git", "-C", wiki, "show", REV + ":" + path])

    graph = json.loads(source("agent/graph.json"))
    topics = graph["topics"]
    terms = {g["topic"]: g for g in json.loads(source("agent/glossary.json"))}
    pins = json.loads(source("master-hashkeys.json"))["entries"]
    master = source("master.html").decode()
    categories = json.loads((SKILL / "scripts/categories.json").read_bytes())
    paths = {p.stem: p for p in REF.rglob("*.json")}
    if set(paths) - topics.keys() != {"loom-mac", "loom-local"} or terms.keys() - topics.keys():
        raise ValueError("Review unmatched glossary or skill records")
    sections = {}
    for key, t in topics.items():
        pin = t["key"] + "@" + t["revision"]
        if pins[t["key"]]["pin"] != pin or 'id="' + pin + '"' not in master:
            raise ValueError("Unresolved master pin for " + key)
        if key not in paths:
            paths[key] = REF / FOLDERS[t["section"]] / (key + ".json")
        sections.setdefault(t["section"], []).append(key)

    table = ["| Reader's wording | Glossary IDs to consider |", "|---|---|"]
    for c in categories:
        if set(c["ids"]) - terms.keys():
            raise ValueError(c["name"])
        table.append("| " + c["name"] + " (" + ", ".join(c["phrases"][:2]) +
                     ") | " + ", ".join(c["ids"]) + " |")
    skill = SKILL / "SKILL.md"
    before, rest = skill.read_text("utf-8").split("<!-- routes -->")
    _, after = rest.split("<!-- /routes -->")
    write(skill, before + "<!-- routes -->\n" + "\n".join(table) + "\n<!-- /routes -->" + after)

    for key, t in topics.items():
        path = paths[key]
        record = dict(topic=t, url=SITE + "article-" + key + ".html",
                      sources={s: graph["sources"][s] for s in t["sources"]})
        if key in terms and terms[key]["name"] != t["title"]:
            record["glossary_name"] = terms[key]["name"]
        old = json.loads(path.read_bytes()) if path.exists() else None
        if key == "loom":
            # Preserve the skill's development guide alongside the wiki proposal.
            record = dict(old, wiki_edition=record)
        if old != record:
            write(path, json.dumps(record, ensure_ascii=False, indent=2))

    rows = ["# Luther · Quipu master list", "",
            f"[{len(terms)} glossary terms]({REPO}/agent/glossary.json) across "
            f"[{len(topics)} wiki topics]({REPO}/agent/graph.json). "
            "Each row starts with the complete key@revision. Append it to "
            + SITE + "master.html# to locate the published passage when available. "
            "The section and row order are navigation aids. Follow the local link for the record. "
            "For Loom the wiki pin selects wiki_edition, while the default record is the development guide."]
    for heading, keys in sections.items():
        rows.extend(["", "## " + heading, ""])
        for key in sorted(keys, key=lambda k: k not in terms):
            t = topics[key]
            label = terms[key]["name"] if key in terms else t["title"]
            definition = " — " + terms[key]["definition"] if key in terms else ""
            path = paths[key].relative_to(REF).as_posix()
            rows.append(f"- `{t['key']}@{t['revision']}` [{label}]({path}) (`{key}`){definition}")
    rows.extend(["", "## Skill supplements", ""])
    for key in ("loom", "loom-local", "loom-mac"):
        t = json.loads(paths[key].read_bytes())["topic"]
        rows.append(f"- `{t['key']}@{t['revision']}` [{t['title']}]({paths[key].relative_to(REF).as_posix()})")
    write(REF / "glossary.md", "\n".join(rows))

    index = ["# Luther subject index", "",
             f"{len(paths)} local subjects. See the [Quipu master list](glossary.md) for definitions, "
             "wiki revisions and skill supplements. Live articles can change independently."]
    for folder in sorted({p.parent for p in paths.values()}):
        index.extend(["", "## " + folder.relative_to(REF).as_posix(), ""])
        for path in sorted(folder.glob("*.json")):
            t = json.loads(path.read_bytes())["topic"]
            index.append(f"- [{t['title']}]({path.relative_to(REF).as_posix()}) — {t['status']}")
    write(REF / "index.md", "\n".join(index))


if __name__ == "__main__":
    build(sys.argv[1])
