"""Read-only observation functions for a Constellation Workshop assessment host."""
import hashlib
import json
from pathlib import Path


def handoff(row):
    """Compare a displayed exchange with the next actual request in the same selection."""
    try:
        first, second = row["requests"]
        question, answer = first["question"], row["answers"][0]
        if not all(isinstance(v, str) and v.strip() for v in (question, answer, second["question"])):
            return None
        context = second["context"]
        if not isinstance(context, dict):
            return None
        turns = context.get("conversation", [])
        if not isinstance(turns, list):
            return None
        if not turns:
            return "absent"
        if turns[-1] == {"question": question, "answer": answer}:
            return "available"
    except (KeyError, TypeError, IndexError, ValueError):
        return None


def recipient_value(event, accepted, wire):
    """Compare one independently selected wire and its accepted producer record."""
    try:
        for field in ("ticket", "revision"):
            if not event[field] or event[field] != accepted[field] or event[field] != wire[field]:
                return None
        for record in (event, accepted):
            if record["current"] is not True or record["consumed"] is not True:
                return None
        def canonical(obj):
            return json.dumps(obj, sort_keys=True, allow_nan=False)
        return "matched" if canonical(wire["reader"]) == canonical(accepted["value"]) else "mismatched"
    except (KeyError, TypeError, ValueError):
        return None


def bind(polaris, revision, recipient, source, subject, path, measure, *, effects=None):
    """Bind a frozen observation to the native Workshop reader. Missing evidence holds."""
    source = Path(source)
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    route = polaris.canonical([subject, path])

    def observe(request):
        if polaris.canonical([request["input"], request["path"]]) != route:
            return None
        try:
            data = source.read_bytes()
            if hashlib.sha256(data).hexdigest() != digest:
                return None
            actual = measure(json.loads(data))
        except (OSError, ValueError, KeyError, TypeError, IndexError):
            return None
        return None if actual is None else dict(request, actual=actual)

    return polaris.Polaris(revision, recipient + "/" + digest, observe, effects=effects)
