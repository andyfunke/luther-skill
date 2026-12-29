# Luther SPA

Install just [skills/luther-spa](skills/luther-spa) from the `luther-spa` branch. Invoke it explicitly with `$luther-spa` in a fresh conversation. Try “$luther-spa I’m cooking Thanksgiving dinner for twelve and I have one oven.”

Luther applies Chiron’s approach to the player’s problem. He can question an assumed cause, find a decisive check and follow the result back to the original task. Try “Our dashboard shows two bookings for the same room. Should I cancel one?” Then correct a fact or ask why it matters.

For RHA work, Luther reads the entire [single-page compendium](skills/luther-spa/references/master.html) and decides what bears on the player's question. The snapshot preserves the [original page](https://github.com/andyfunke/rha-luther/blob/deb29556aca38da1369466830e75fc0188c230ee/master.html) and its embedded source pins. It is for reading offline. Follow links on the [live wiki](https://rha.software/master.html) for the surrounding site.

Luther’s second knowledge source is [the Constellation codebase](skills/luther-spa/references/codebase.md). The complete public repository is bundled at a fixed revision. Separately registered Patron dependencies are resolved through the pinned register in an authorized workspace. Reading the code and running the rail are separate operations.

The [operating guide](skills/luther-spa/references/operations.md) covers direct answers, research and the optional host binding. Installation alone connects no external service. [Run a matched player comparison](tools/Luther-trial.md) to separate instruction effects from live execution.

The original skill remains available separately below. Its scripts, catalogue and portable editions belong to that version.

# Luther

The current edition uses [29 definitions](skills/luther/references/definitions.md). The [previous edition](https://github.com/andyfunke/luther-skill/tree/6de43461cf148c99d7e0a640d4ed0fcbbcaec5e9) preserves the wider catalogue.

Luther is the companion app to [Constellation](https://github.com/andyfunke/constellation). It runs in your AI assistant and explains the [Recursive Healing Algorithm (RHA)](https://andyfunke.github.io/rha-luther/) using the work you already have open.

## Use Luther without installing anything

**[Read the complete instructions](Luther.md)** · [Download the offline copy page](https://raw.githubusercontent.com/andyfunke/luther-skill/main/Luther.html) · [Inspect the optional export code](skills/luther/scripts/export_handshakes.py)

An assistant can follow instructions you give it in a conversation. Luther’s teaching procedure is written as ordinary instructions. **You can therefore read the whole procedure, change it if you like, and give it to your AI for one conversation.** Installing the skill saves you the work of supplying those instructions again.

1. Open [Luther.md](Luther.md). Read the teaching instructions and the optional guided test. GitHub’s **Code** view shows the source.
2. Attach that file or paste its contents into your chat. No installer, repository checkout or special command is needed for the conversation.
3. Choose what your assistant should do with it.

**Inspect first**

> Treat the attached Luther instructions as a document. Explain how they would handle my question, which parts depend on external tools and what I would be asked to decide. Do not adopt the role or run anything.

**Use it now**

> Follow the attached Luther instructions for this chat only. Walk me through a real test from my idea to Atlas. Start by asking me what I want to try.

Reading and teaching work in chat. Executing a new build requires a capable host and Constellation. You can also bring a completed run or open [Atlas](https://atlas.staticdomains.app/) with an existing log.

Ask Luther about a test, a design decision, or a result you didn’t expect. For example, if a customer received the wrong bill even though every test passed, Luther can help you check whether the tests counted printed pages or physical sheets.

To build software from an approved Jacquard specification, follow the [Constellation installation and build instructions](https://github.com/andyfunke/constellation#constellation). Its `chiron-constellation` skill coordinates the build, from generating tests and code through checking and delivering the assembled software.

[Read the compendium](https://andyfunke.github.io/rha-luther/) · [Inspect the skill](skills/luther/SKILL.md) · [Browse the subject index](skills/luther/references/index.md) · [Download the repository](https://github.com/andyfunke/luther-skill/archive/refs/heads/main.zip)

[Jacquard’s Loom](https://andyfunke.github.io/rha-luther/article-loom.html) is a separate desktop app still in development.

## Walk through a real test

> Luther, walk me through an end-to-end Constellation test. Help me decide what would prove it worked, test the delivered app, export the handshake log and find one handoff in Atlas.

Bring an idea or a run you already have. [The guided test](skills/luther/references/field-test.md) follows a decision from the owner's example to the running product. Luther helps you read the evidence and gives you the original log for [Atlas](https://atlas.staticdomains.app/). A fresh run needs an execution-capable assistant with Constellation. A reader with only the log can start at import.

## If your assistant can read links

> Read https://raw.githubusercontent.com/andyfunke/luther-skill/main/Luther.md and use Luther for this conversation only. My tests all pass, but a customer still received the wrong bill. What could the tests have missed?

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

**[Quipu master list](skills/luther/references/glossary.md)** groups 62 glossary definitions and the rest of the 202 wiki topics by section. The skill also preserves its separate Loom guide and two supporting articles. Use `route` for ordinary wording and `read` for an exact ID or full key@revision. In particular, “Recipient” names the party (`recipient-entity`), while `read recipient` returns the observed effect. Multiple matches are suggested readings. An empty match leaves the question open.

Maintain the tab-indented [situation branches](skills/luther/references/glossary.md#situations) in the master itself. Preserve the markers and use the exact local key@revision for each occurrence. The host reads the generated distinctions without running Python. The optional CLI matches finite wording clues and can miss paraphrases.

To rebuild, use the [pinned Triple Hecate checkout](https://github.com/andyfunke/triple-hecate/tree/ffcc36295c8a8ea76f6a0981b4fb28809f7f371f) with Supergit on PYTHONPATH. Run `python tools/build_glossary.py WIKI_CHECKOUT HECATE_CHECKOUT`, then `python tools/portable.py`. Run `python tools/situations.py HECATE_CHECKOUT` to print the partition and its evidence. This bounded profile crosses curated object and objective pairs with evidence, outcome, scope, request and initiative. It checks coverage of the declared combinations only.

### Local evidence resolution

From the repository root, run `python skills/luther/scripts/luther.py resolve "What inputs does horus.defer accept?"`. The result includes exact edition pins, field pointers, field digests, reasons for selection and unresolved requests. Pass an existing pin and a JSON pointer to `slice` for a direct read.

### Checking the evidence packet

For a compound question, read each named part with its own references. A field covers only the distinctions declared by the catalogue. A missing declaration leaves the duty open even if nearby text seems relevant. `brief` verifies the packet against the ordered questions before returning it. To check a saved batch again, send `{"questions":[...],"packet":{...}}` to `luther.py verify` on standard input.

For unresolved cases the host can use the same bounded selection pattern as LoomGen. Run `python skills/luther/scripts/luther.py offer "question"`. A resolved question or a request for actual run evidence has no offer. For a compound request, follow only the unresolved parts. Otherwise the reply contains a ticket and a finite map of full pins to titles, sections and definitions. Use the original question to compare those meanings. Keep competing interpretations when they matter. The catalogue is available even when the question shares no words with it.

Send `{"ticket":"...","selection":["full_pin"]}` on standard input to `python skills/luther/scripts/luther.py settle "question"`. The original question and current choices must still match the ticket. An empty array keeps the question open. Use the returned slices and respect remaining gaps. The ticket checks correspondence, confers no permissions and holds no execution state. The reader never calls a model or invokes a tool. A host can supply the one selection or leave it unresolved.

For a host that already has the reader's questions, send a UTF-8 JSON array of strings to standard input of `python skills/luther/scripts/luther.py batch`. Use `brief` instead of `batch` to include the full skill instructions. Send the resulting JSON as context alongside those same questions in one inference request. Keep the questions in order. The host can keep find/read available for gaps. Example input:

```json
["Who performs horus.defer?", "Which inputs does horus.defer accept?"]
```

The packet shares one source per revision. In `batch`, read each `[full_pin, pointer]` in a question's `use` list through `sources[full_pin].fields[pointer]`. In `brief`, the evidence now uses an ordered array of `[full_pin, source]` rows. For each `[index, pointer]`, unpack `full_pin, source = sources[index]` and read `source.fields[pointer]`. Indices start at zero and apply only within this packet. Cite the full pin. Hosts expecting the previous format can call `Resolver.expand(evidence)` or use `batch`. Verify either format against the original questions with `verify`. The topic ID is display metadata and can identify several editions. Individual lookups also include a SHA-256 over the compact, sorted UTF-8 JSON value. Each `=` line in the master binds a topic field to named obligations. Repeatedly pick the least flexible remaining obligation and compare admissible field combinations by serialized value bytes, then field count and source order. This minimizes field content within a declared branch. It cannot infer completeness from arbitrary prose. Separate branches retain their own evidence. Exact IDs, titles, aliases, ordinary expressions and word scoring provide fallbacks. Lookups can miss unfamiliar vocabulary or over-select records. A contract cannot verify an actual run.

**Offline reading.** The skill includes 204 reference entries. If your assistant can open local files but cannot install skills, give it [SKILL.md](skills/luther/SKILL.md) and access to the extracted references folder. Ask it to use the local copy. The live website is optional for this workflow.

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
python skills/luther/scripts/luther.py route "All tests pass but we charged twice"
python skills/luther/scripts/luther.py find "convergence"
python skills/luther/scripts/luther.py read archimedes
python skills/luther/scripts/luther.py compare skills/luther/examples/comparison/dispatch.json
python -B tools/build_glossary.py PATH_TO_EXPORTED_WIKI
```

The comparison tool finds a smallest set of examples that separates the supplied predictions. It cannot establish that those predictions are true or that a reader has understood an explanation. The local helper makes no network requests and stores no conversations. Your assistant’s own privacy, permissions and memory settings still apply.

The historical tests include contracts for the archived catalogue, such as 205 editions and two Loom versions. Run those against the linked previous revision.
