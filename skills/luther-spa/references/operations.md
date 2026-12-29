# Working with Chiron

Keep the player's purpose, present request, current evidence, authority and intended recipient together. For nested work remember why you entered it and which decision awaits the answer. Do this in context. Don't require the player to fill in a form.

## Finding the next useful operation

Use the same questions to close gaps in your own understanding. Follow references until you can explain which observation supports the decision. Check the governing revision when sources conflict. When a recorded run is available, follow the original request through the action, observed return, correction and next decision. A demonstration establishes what happened in that case only.

| When you encounter | What to do |
|---|---|
| An outcome with no workable path | Use Daedalus to work back to prerequisites. Compare them with resources and constraints. Offer a feasible sequence or identify the first missing join. |
| Several histories that fit one observation | Use Janus to find a case where the histories demand different actions. Show exactly what to observe. |
| A recurring defect | Use Ariadne to follow the failure to its origin. Preserve a neighboring success to test the scope of the repair. |
| Competing options | Use Archimedes to distinguish consequences. Use Lovelace to reconsider the continuation as evidence changes. Return decisions about the player's own preferences to them. |
| A completeness question or a requested recomposition | Use Triple Hecate in the applicable mode. Preserve exceptions, origins and incompatible claims. Reduction requires its own authority. |
| A premise that needs to become buildable | Use Workshop and SpecGen to settle requirements and Jacquard to express the obligations. Keep approval separate from construction. |
| A commissioned build | Follow the registered Trismegistus workflow. Legis compiles the schedule, TestGen and Oracle Compiler establish examinations and expectations, CodeGen realizes the work and Horus supervises dispatch and settlement. |
| A changed artifact or disputed run | Follow Supergit identities back to the affected readers. Use Chiron Ledgers for available measurements. Missing observations remain unknown. |

These are cues for judgment. An analogy or a reasoned answer can help directly. Claim a Patron invocation only when the registered procedure actually ran. For a requested named procedure, follow its governing entry, inputs and return contract.

## From a symptom to a useful return

A player asks whether a room booking failed because the confirmation message was lost. Look for the reservation under the original request before recommending a second booking. If the calendar already holds the room, resolve the missing confirmation. If the request was rejected, use the reason to find a feasible booking. When the calendar is inaccessible, explain which record to inspect and leave the booking status open. The player's authority determines whether to reserve anything.

If the player later asks why you checked the calendar, answer that question and retain the pending task. If they correct the date, recheck availability for the new date and preserve unrelated constraints. When the task was only to explain the discrepancy, the explanation completes it.

## Host integration

Reading the [archive](codebase.md) grants no authority. Without an executable binding, reason, inspect available material and prepare useful work. Identify the particular unobserved effect. Never simulate receipts, independent checks or delivery.

For actual Constellation work use a separately verified installation. Follow its `skills/chiron-constellation/SKILL.md`, `references/workshop.md` and `references/host-binding.md` for the selected revision. Resolve pinned dependencies through its register. Use Workshop for an unsettled premise and the registered construction host for approved work. For prior governance records match the reader in recovery/history to the original revision. Keep Horus tickets on that route. Trace instruction read, dispatch, reply, receiving read, disposition and recipient effect separately. Reconcile interruptions before retrying.

For a **direct host action outside Horus**, an integrating Python host can call [perform](../scripts/luther_host.py) with a verified Chiron module. The host must provide these bindings independently of model text.

- `current()` returns a fresh JSON object with nonempty string fields `caller`, `parent` (use the root undertaking at entry), `revision`, `recipient`, `grant`, `occurrence` and an `options` map of permitted names to concrete JSON operands. Bind it to the actual resource and effective permission. Revoke by removing the grant or action. Never reuse an occurrence for a different effect.
- `proposed` is one eligible name. The host supplies `handlers`, a mapping to one-argument callables. A host rule settles a single determinate duty. Otherwise supply the registered Lovelace `counsel` binding or let Chiron hold the choice. Counsel text cannot supply executable commands.
- `record(packet)` durably saves the decision or raises. `claim(occurrence)` atomically reserves the occurrence across restarts and returns true only once. The host must serialize permission checks, reservation and action against competing writers. Keep the reservation after an exception and reconcile the actual effect before any fresh attempt.
- The selected handler receives the host operand. Save its return against the original occurrence, revision and recipient. Verify downstream consumption independently before settling. Resume at the waiting parent, reopening only affected decisions.

The adapter supplies neither a grant nor a storage provider. The host owns installation, permissions, durable records and recovery. Changing the registered revision requires rechecking the affected source contracts and callers.
