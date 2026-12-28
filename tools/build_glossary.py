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


def build(wiki, engine):
    def source(path):
        return subprocess.check_output(["git", "-C", wiki, "show", REV + ":" + path])

    graph = json.loads(source("agent/graph.json"))
    topics = graph["topics"]
    terms = {g["topic"]: g for g in json.loads(source("agent/glossary.json"))}
    pins = json.loads(source("master-hashkeys.json"))["entries"]
    master = source("master.html").decode()
    from quipu import START, END, branches, flash
    master_file = REF / 'glossary.md'
    current = master_file.read_text('utf8')
    if current.count(START) != 1 or current.count(END) != 1:
        raise ValueError('Missing Quipu tree')
    outline = current[current.index(START):current.index(END)+len(END)]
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
    from situations import build as qualify
    report = qualify(engine, outline)
    admitted = {r['values']['situation'] for r in report['leaves']}
    current_pins = {}
    for key, path in paths.items():
        t = json.loads(path.read_bytes())['topic']
        current_pins[key] = t['key'] + '@' + t['revision']
    nodes = branches(outline, current_pins)
    table = flash([n for n in nodes if ' / '.join(n['path']) in admitted])
    skill = SKILL / 'SKILL.md'
    before, rest = skill.read_text("utf-8").split("<!-- routes -->")
    _, after = rest.split("<!-- /routes -->")
    write(skill, before + "<!-- routes -->\n" + "\n".join(table) + "\n<!-- /routes -->" + after)
    rows.extend(['', '## Situations', '',
                 'Edit the tab-indented bullets here. Each path gives the reason to read a subject. '
                 'A question mark gives examples, + requires both clues, | separates variants, '
                 '! excludes a reading @ points to an exact local edition and = binds a field to the distinctions it supports. '
                 'Read the source to preserve literal tabs.', '', '```text', outline, '```', ''])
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
    from situations import load_engine
    build(sys.argv[1], load_engine(sys.argv[2]))
