# Luther

An agent skill for reading [Luther, the interactive RHA compendium](https://andyfunke.github.io/rha-luther/) with your own AI assistant. Bring a question, a decision, a draft or a problem you already understand. Luther uses it to explain an idea from RHA and follows the conversation wherever it becomes useful.

## Start a conversation

If your assistant can read GitHub, paste this into a new chat.

> Use [Luther](https://github.com/andyfunke/luther-skill/blob/main/skills/luther/SKILL.md) as a reading guide for this conversation. Begin with a decision from my work if you know one. Otherwise show me a concrete example of something I can already determine before asking an AI to generate it.

If your assistant cannot access the link, [download the repository](https://github.com/andyfunke/luther-skill/archive/refs/heads/main.zip) and supply the `skills/luther` folder to a compatible assistant. A chat link on its own does not install anything.

## Install for repeated use

For an agent that supports the Agent Skills format, install the folder [skills/luther](skills/luther) with its contents intact. In Codex, you can ask the skill installer to install `https://github.com/andyfunke/luther-skill/tree/main/skills/luther`. Start a new session after installation and invoke `$luther`.

Examples

- `$luther We have ten tests and they all pass. Why is our customer still getting the wrong bill?`
- `$luther Help me figure out which part of this review process I can specify once and reuse.`
- `$luther I understand the difference between code and tests. Where does Archimedes enter?`
- `$luther Give me a one-paragraph explanation of Superlativity in terms of editing an essay.`

## What the skill does

Lovelace chooses a useful continuation from the reader’s present question. Hecate identifies the distinctions worth preserving. Janus supplies competing readings. Archimedes looks for an observation that separates them. Daedalus identifies a missing condition when the available information cannot settle the question. Megistus applies the idea back to the original work. Ariadne helps locate a mistaken assumption when the reader corrects it.

These procedures compose as needed inside the reader’s existing assistant. There is no compulsory syllabus, progress score, background service or separate model. A one-sentence question can receive a one-sentence answer.

## Offline use and evidence

The skill bundles [182 reference entries](skills/luther/references/index.md) from the [pinned compendium](https://github.com/andyfunke/rha-luther/tree/cfd434f3c57f1109438cb1817071f3640ece3acb). Public article links can change after this revision. The skill has no external runtime dependencies for ordinary reading. The optional local helper uses Python 3.10 or newer and the standard library. It searches the bundled material or compares predictions supplied by the reader. It performs no network access and records no session history. Your assistant’s own privacy, memory and tool settings still apply.

See the [worked conversations](skills/luther/references/conversations.md) and [finite comparison example](skills/luther/references/comparison.md). To check the package, run `python -B -m unittest discover -s tests` from the repository root. The tests cover the reference snapshot and helper operations. Actual teaching quality depends on the assistant and reader.
