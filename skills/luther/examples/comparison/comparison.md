# Choosing a distinguishing example

Use this when the reader is considering explicit alternatives. It is a small independent application of the Archimedes idea in Luther. The helper does not call Constellation or infer predictions from prose.

Run `python scripts/luther.py compare examples/comparison/dispatch.json` from the skill directory. In the example a single damaged part agrees with both imagined policies. Two boxes containing one damaged part each also agree. A single box containing two damaged parts distinguishes the policies. In conversation, show the box. The reader rarely needs the matrix.

Supply a JSON object with a predictions map of hypothesis names to example-to-outcome maps. All hypotheses must predict every example. An optional observed map names example outcomes already established. Keep conjectures separate from observations. Use simple labels or JSON values with consistent units. Unknowns are omitted from observed. JSON null counts as an actual outcome.

The helper filters incompatible hypotheses, groups identical remaining prediction vectors and returns the first smallest set of additional columns distinguishing every surviving group. Column order in the first row resolves ties. The exact search is bounded to 16 examples and 32 alternatives. Every example costs one. Typed values remain distinct.

- **none** — Revisit the evidence or alternatives. Do not select a winner.
- **one** — One pattern survives within this table. Different causes can still predict that pattern.
- **several** — Use a returned contrast if it helps the reader. An observation must actually be obtained before eliminating alternatives.

If all candidates predict the same outcome on the available examples, look for a new observation or state the limit. In a noisy experiment a difference in point estimates alone does not establish a distinction. Keep the example illustrative unless the investigation supports the comparison.
