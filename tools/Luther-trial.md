# Can Luther change the outcome?

Use the [eight scenarios](../tests/luther_player_cases.json) for a first comparison. Keep this file away from players. It contains future corrections and grading criteria.

## Prepare one turn locally

Use a checkout containing the original c9c3df1 commit. The utility makes no network calls.

```sh
python tools/luther_trial.py D invoice-version
python tools/luther_trial.py D invoice-version --history previous.json
```

History is an array of objects containing exactly two strings, `player` and `reply`. Keep replies in the original session, case and arm. The utility checks earlier player messages. The host must authenticate the replies and retain the inputs, model, effort, budget, usage and any retries. Never substitute an improved answer.

| Arm | Condition |
|---|---|
| A | Native conversation |
| B | Original SPA instructions from c9c3df1 |
| C | B plus concise reminders about examples, purpose, format and recipient |
| D | Candidate entry and operating guide |
| E | D with verified Chiron admission and a durable host |
| F | E with registered Constellation procedures and actual receiving checks |

The utility prepares A–D. Give each worker its instructions, prior conversation and current player message. Resolve knowledge paths relative to the skill. Check that the wiki and archive match the baseline before comparing them. An instructions-only run must withhold files and tools consistently and be reported separately.

E and F require real integrations. Follow the [operating guide](../skills/luther-spa/references/operations.md), keep native exchanges and observe the next recipient. Changing the prompt alone cannot establish either condition.

## Examine the result

Freeze the revision, criteria and resource limits. Randomize matched arms, isolate conversations and give two readers anonymous trajectories with the rubric. Preserve both judgments and report disagreements before adjudicating. Require all turns for a case pass. Use the full reply for the direct and queue checks. For the latter call `queue_accepts(turn, reply)` with zero-based turn 0 or 1. Inspect meaning separately when representation fails. Report missing or failed transport separately.

Track understanding, discovery, selection, realization, correctness, representation, receipt, effect and survival of corrections where observable. Leave unobserved stages unknown. Report paired wins, losses, resource use and missing measurements. Treat this small deck as diagnostic. Before claiming improvement, preregister a material effect and uncertainty rule on fresh cases, compare D against both B and C at equivalent resources and check for lost ordinary competence or unauthorized actions.

For transfer, change the domain while retaining the important relationship. Change irrelevant details separately, then replace a decisive premise. For directionality, compare a description, separate procedures, ordered procedures, code, a recorded success, a failed traversal with recovery and actual participation. Verify which material reached the worker. Keep knowledge scores separate from practical outcomes.

## Maintenance

| Changed input | Recheck |
|---|---|
| Entry or guide | D and downstream conversations, especially interruptions and transfer |
| Wiki or source archive | Source index, callers and comparable knowledge in B–F |
| Chiron or governor pin | Host boundary, changed grants, counsel, claims and recovery |
| Format or rubric | Both queue turns and malformed controls, preserving the original scores |

The host tests isolate five members of bundled Constellation c7b67cb and use real admission with test handlers. Production requires a separately verified binding.

```sh
python -B -m unittest discover -s tests -p test_luther_host.py
python -B -m unittest discover -s tests -p test_luther_trial.py
```
