# Luther

Luther is a human-in-the-loop instruction manual for the [Recursive Healing Algorithm (RHA)](https://andyfunke.github.io/rha-luther/). **It applies RHA’s own Patrons to the task of understanding RHA.**

If you use RHA through your AI assistant, you can learn it in the same conversation where you use it. Bring a problem, a draft, a test result or a decision you’re facing. Your assistant can use the context you’ve already given it to explain the relevant part of RHA, follow your questions and put the explanation to work on the original problem.

[Read the compendium](https://andyfunke.github.io/rha-luther/) · [Inspect the skill](skills/luther/SKILL.md) · [Browse the subject index](skills/luther/references/index.md) · [Download the repository](https://github.com/andyfunke/luther-skill/archive/refs/heads/main.zip)

## Jacquard’s Loom

[Jacquard’s Loom](https://andyfunke.github.io/rha-luther/article-loom.html) is the local desktop harness for developing and verifying software with local AI. **Current development · Incomplete.** The desktop workshop and the end-to-end construction runner have separate platform requirements.

- [Install the desktop workshop on a MacBook](https://andyfunke.github.io/rha-luther/article-loom-mac.html)
- [Connect a local model such as Gemma and verify both inference and delivery](https://andyfunke.github.io/rha-luther/article-loom-local.html)

## Try it in one conversation

Paste this into an assistant that can read web links. Replace the final question with your own.

> Use the Luther reading skill for this conversation. Read https://raw.githubusercontent.com/andyfunke/luther-skill/main/skills/luther/SKILL.md and consult https://andyfunke.github.io/rha-luther/ as needed. My tests all pass, but a customer still received the wrong bill. What could the tests have missed?

This uses the instructions for the current chat. For repeated use, install the skill once.

## Install for repeated use

**Codex.** Ask Codex to install the skill from its directory on GitHub.

```text
Use the skill installer to install https://github.com/andyfunke/luther-skill/tree/main/skills/luther
```

Start a new session after installation. Invoke Luther with a question or attach a document you want to discuss.

```text
$luther Walk me through this specification. Which choices have I already settled?
```

**Other compatible agents.** Give the host’s skill installer the [skills/luther directory](skills/luther). For a manual installation, extract the repository ZIP and copy that entire directory into the host’s skills directory. Keep SKILL.md, agents, references, examples and scripts together.

**Offline reading.** The skill includes 182 reference entries. If your assistant can open local files but cannot install skills, give it [SKILL.md](skills/luther/SKILL.md) and access to the extracted references folder. Ask it to use the local copy. The live website is optional for this workflow.

## Why use the skill?

The compendium explains the subject. The skill helps your assistant decide **which explanation would change what you can do next**. You provide the goal and judge whether an example applies. A correction can change the next step immediately.

Consider a print shop whose automated billing checks all pass.

> **Reader** — The customer sent three pages. We charged 21 cents. What did we miss?
>
> **Luther** — At seven cents per page, 21 cents is correct. At seven cents per physical sheet, three duplex pages cost 14 cents. Which unit did the customer agree to?
>
> **Reader** — We already settled that. The contract says sheets. Both functions pass their tests.
>
> **Luther** — Then check what the billing function received. Both 2 and 3 are valid integer inputs. If the caller passed the original page count instead of the calculated sheet count, each function can pass its own tests while the customer gets the wrong bill. A one-page order hides the difference. Run the three-page order through the actual caller.

The reader’s correction settles the specification question. The assistant can now move directly to the handoff between components. The same exchange introduces [SpecGen](https://andyfunke.github.io/rha-luther/article-specgen.html), [discrimination](https://andyfunke.github.io/rha-luther/article-discriminate.html) and [composition](https://andyfunke.github.io/rha-luther/article-gate4.html) through one decision.

You can ask for a shorter explanation, challenge an assumption, pursue a side question or change the objective. Luther treats progress as a change in what you can distinguish, explain or apply. You choose when the question is settled.

## How the Patrons teach RHA

A Patron combines operations you might otherwise prompt an assistant to perform separately. Luther draws on seven of them as needed.

| Patron | What it contributes to the conversation |
|---|---|
| [Ada Lovelace](skills/luther/references/patrons/ada) | Interpolates between what you already understand and the decision you want to make. |
| [Triple Hecate](skills/luther/references/patrons/hecate) | Expands a question into its consequential parts and removes explanations you no longer need. |
| [Janus](skills/luther/references/patrons/janus) | Compares plausible readings that would produce different answers. |
| [Archimedes](skills/luther/references/patrons/archimedes) | Identifies an observation that would distinguish the readings, such as the three-page order. |
| [Daedalus](skills/luther/references/patrons/daedalus) | Finds the missing information or capability when the available facts cannot settle the question. |
| [Ariadne](skills/luther/references/patrons/ariadne) | Traces a discrepancy or correction to the earliest assumption it changes. |
| [Trismegistus](skills/luther/references/patrons/megistus) | Turns the explanation into a concrete action and checks it against your original objective. |

The assistant uses these procedures within the skill. No separate Patron installations, agent swarm or fixed curriculum are required.

## Repository guide

| Directory | Contents |
|---|---|
| [Skill entry](skills/luther) | Agent instructions and host metadata |
| [Foundations](skills/luther/references/foundations) | RHA family, principles and terminology |
| [Patrons](skills/luther/references/patrons) | Profiles, individual operations and exchanges |
| [Construction](skills/luther/references/construction) | Generation, specification, contracts, TestGen and ArtifactGen |
| [Constellation](skills/luther/references/constellation) | Operation, continuation and ports grouped by actor |
| [Verification](skills/luther/references/verification) | Judgments, evidence, controls and recorded experiments |
| [Research](skills/luther/references/research) | Investigations, representation and open proposals |
| [Applications](skills/luther/references/applications) | Hypothetical commissions and selection of procedures |
| [Luther](skills/luther/references/luther) | Construction of the compendium and Quipu references |
| [Examples](skills/luther/examples) | [Worked conversations](skills/luther/examples/dialogue/conversations.md) and a [finite comparison](skills/luther/examples/comparison/comparison.md) |
| [Scripts](skills/luther/scripts) and [tests](tests) | Optional local lookup, comparison and package checks |

Each reference record retains its subject identity, original status, source references, related topics and public article URL. The [bundled snapshot](https://github.com/andyfunke/rha-luther/tree/be3c285af46890f679afa2f993d996c9a5452a54) is fixed. The online compendium can evolve independently.

## Optional local tools

Ordinary reading requires no Python setup. The helper uses Python 3.10 or later and the standard library. From the repository root, run any of the following.

```sh
python skills/luther/scripts/luther.py find "recipient effect"
python skills/luther/scripts/luther.py read archimedes
python skills/luther/scripts/luther.py compare skills/luther/examples/comparison/dispatch.json
python -B -m unittest discover -s tests
```

The comparison tool finds a smallest set of examples that separates the supplied predictions. It cannot establish that those predictions are true or that a reader has understood an explanation. The local helper makes no network requests and stores no conversations. Your assistant’s own privacy, permissions and memory settings still apply.
