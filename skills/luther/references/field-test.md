# From a premise to Atlas

Use this optional lesson when the reader wants to run a test with Luther or follow a real handshake. Keep the conversation on one decision the reader cares about. Offer the next useful action, show the resulting evidence and explain what changed. Do the file work yourself when the host permits it. Let the reader make the business decisions. Skip any stage they have already completed.

- **A new idea** starts at 1.
- **An approved Workshop draft** starts at 3. A shipped product needing a repair uses Constellation's maintenance route with its original run.
- **A run folder** starts at 4 or 5. Inspect without resuming or rebuilding.
- **An exported records.jsonl** starts at 6. A log alone does not establish a successful build or a verified audit.

A question about the method alone calls for explanation. If the host cannot run commands, say what remains unobserved and offer the same exercise with a reader-supplied run. Never simulate receipts or require a reader to upload private work.

## 1. Choose something that could go wrong

Ask what the reader wants to build and what would convince them it worked. If they want you to pick, offer this small practice commission.

> Our repair café checks tools out to volunteers. Make a local checkout desk that records returns and shows what is available after reopening. A returned tool may need inspection.

Ask one owner question. “A drill came back with a cracked guard. Should it show as available? Who clears it?” Use the answer to predict two observable results. For example, if only the coordinator can clear the drill, an ordinary return should leave it unavailable. After clearance it should appear once, even after reopening. Keep the example provisional until the owner decides. Save a variation for a separate check after delivery.

## 2. Watch the idea become a specification

Open [Constellation](https://github.com/andyfunke/constellation) and follow its current README, entry skill and [Workshop instructions](https://github.com/andyfunke/constellation/blob/main/skills/chiron-constellation/references/workshop.md) at one recorded revision. Use a fresh checkout for a fresh job. Keep the reader's original words. The implementation agent serves the live tickets and uses the pinned Patrons. Luther explains the work as it happens. No separate dispatcher or recorder is needed.

Show the reader one actual change in meaning. For the drill, a return ends custody while inspection controls availability. Identify the receipt and rule that express their decision. If a Patron reopens work, show the proposed answer, the objection and the changed return. Do not promise a fixed sequence or force a detour.

Show the draft, one input crossing the features, its expected result and what a mistaken implementation would do. Ask for approval and permission to build if still needed. A draft alone ends this stage. Save its path and the Workshop session folder.

## 3. Follow the approved rule into the program

For a supported local Python app use the [built-in Genesis host](https://github.com/andyfunke/constellation/blob/main/recovery/Genesis.md) from that checkout. Check its runtime and battery instructions. Bind actual approval, the draft digest and the rule-to-feature mapping. Inspect the prepared construction specification before execution. Keep the build run folder separate from Workshop.

Point to the generated test that exercises the owner's choice. Show where the product consumes the relevant state. Explain any missing case. Respect independent examination and native healing. If a check fails, preserve the failing example and distinguish who found it, who chose the next action, what changed and who rechecked it. If blocked, name the last verified step and export only available evidence with that limit. No green result by inference.

## 4. Try the delivered copy

Inspect the native report, completion state, examination, release battery and delivery manifest. Run the delivered entry point with disposable data. Change one fact while keeping the question fixed. For the drill, try returning it twice before clearance, then reopen and check both custody and availability. Compare the observation to the owner's policy. Keep this product result separate from the fact that a worker answered a ticket.

## 5. Give the reader their handshake log

Ask which run only if unclear. For the complete journey offer **two separate files**, Workshop for decisions and Genesis for construction. Never concatenate the journals. Preserve the filename `records.jsonl` under distinct session folders. For the first import prefer the build when investigating a feature crossing.

From the trusted Constellation checkout, use the Luther helper with the actual paths. Resolve the helper relative to this skill. Use a new destination outside the original run. Example commands for a checkout with these session names follow.

~~~sh
python -B /path/to/luther/scripts/export_handshakes.py runs/build1 exports/build1
python -B /path/to/luther/scripts/export_handshakes.py runs/workshop-1 exports/workshop-1
~~~

The helper calls Constellation's native auditor, selects an acknowledged execution and copies the original bytes locally. Give the reader the clickable file path or downloadable file, run name, whole-file digest, operator, scope, ticket and phase. Keep the audit summary beside the explanation. It is a different artifact from the import file. Mention HOLD reasons and interruptions without equating them with failed builds. No upload is performed.

Without the helper, run `python -B skills/chiron-constellation/scripts/audit_session.py RUN` in the same checkout. Find a primary ticket whose exact `TICKET/execute` appears in `handshakes.bound_pairs`. Read its matching R.run occurrence and the request and reply in RUN/refs. Copy RUN/receipts/records.jsonl unchanged to a fresh destination and compare SHA-256 before and after. If the audit fails, the source moves or no pair is verified, report the gap. Keep the original intact. Do not manufacture missing entries. A recording already held by the reader can still be explored as unverified.

## 6. Find the same exchange in [Atlas](https://atlas.staticdomains.app/)

Give the reader one concrete instruction using their file and their ticket.

> Open [Atlas](https://atlas.staticdomains.app/). In the Artifact inspector choose **Open archive** and select the exported **records.jsonl**. Find the operator and scope we just followed. Match the ticket and the **execute** phase. What did the next step receive?

Use the equivalent import control if the labels change. Use the URL directly. No Atlas installation or build is needed. Explain that logs can contain project identifiers and private details. Let the reader select the file in their browser unless they explicitly ask you to handle it. Do not send the file to another service. If the wrong run appears, compare the run name and the file digest before retrying.

Trace one incoming and outgoing reference against the native evidence. A ticket can appear in selection, execution and review. The phase matters. If Atlas shows only a graph or reference, use the original audited run to resolve the contents. Never infer the payload from a line on a graph. With only a log, identify the matching R.run and say which referenced bytes are missing.

## 7. Close the loop in the reader's language

Report the original prediction, what happened in the delivered product, and which handoff they located. Link the verified log and [Atlas](https://atlas.staticdomains.app/). Distinguish **export verified**, **import confirmed by the reader** or **import observed directly**. When the browser result is unknown, say **import pending** and ask for the visible operator or ticket. If import is all the reader requested, stop there. A diagram cannot prove the drill is safe to lend.
