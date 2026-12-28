# Luther assessment reader

The assessment host supplies the registered Constellation implementation. Verified with [Workshop at 8702dcd](https://github.com/andyfunke/constellation/commit/8702dcd02783ed0d7b8987ca0694db040bc0ca92). The helper itself has no dispatch or grading capability.

Put the verified Constellation skills/chiron-constellation/scripts directory on PYTHONPATH. Run `python -B -m unittest discover -s tests -p test_luther_reader.py`. A skipped native test means the integration has not been checked.

For a continuity check, capture two consecutive requests and the first displayed answer in a fresh browser context with the same active selection. Store them locally in a JSON object with keys `requests` and `answers`, both arrays. Never fill missing turns in the capture. Bind the exact revision and path used by the Workshop proposal.

```python
import polaris
from luther_reader import bind, handoff

reader = bind(polaris, revision, "Atlas", capture, "turn", ["read"], handoff)
# Pass polaris=reader to the assessment host's existing workshop.start call.
```

The joined claim has input `turn`, path `["read"]`, expected `available` and counterexample `absent`. Changed or uninterpretable observations hold. The observer receives neither the expected result nor the proposed answer.

For a receipt, first select the exact recipient and witness from the originating run. Pass a measurement function that calls `recipient_value(event, accepted, wire)` on those records. The host must bind the run and edge before comparison. Only current, consumed records with a common ticket and revision qualify. Equal reader and producer values establish transfer only. Neither test measures understanding, downstream usefulness or release readiness.
