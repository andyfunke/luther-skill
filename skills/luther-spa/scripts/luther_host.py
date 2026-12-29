"""Direct host actions only. The host owns the verified Chiron binding and grants."""
from copy import deepcopy
import json


def _snapshot(current):
    data = json.dumps(current(), allow_nan=False, sort_keys=True, separators=(",", ":"))
    frame = json.loads(data)
    if not isinstance(frame, dict):
        raise ValueError("missing host context")
    for field in ("caller", "revision", "recipient", "occurrence", "grant", "parent"):
        if not isinstance(frame.get(field), str) or not frame[field].strip():
            raise ValueError("missing " + field)
    if not isinstance(frame.get("options"), dict):
        raise ValueError("missing options")
    return data, frame


def perform(chiron, *, current, proposed, handlers, record, claim, rule=None, counsel=None):
    """Return a single handler result. Caller must serialize grants and effects.

    current supplies a fresh host-owned JSON context. record persists a decision
    or raises. claim atomically reserves a unique occurrence, returning True once.
    Keep the claim after an exception and reconcile before considering another.
    """
    frozen, frame = _snapshot(current)
    options = frame["options"]
    if proposed not in options:
        raise ValueError("proposal outside grant")
    bound = {key: handlers.get(key) for key in options}
    if not all(callable(fn) for fn in bound.values()):
        raise ValueError("unbound handler")
    packet = chiron.admit(
        frame["caller"], frame["revision"], proposed, options,
        parent=frame["parent"], rule=rule, counsel=counsel,
        evidence={k: v for k, v in frame.items() if k != "options"},
    )

    # Detach the approved operands from any references retained by counsel.
    packet = deepcopy(packet)

    def check():
        if _snapshot(current)[0] != frozen or any(
            handlers.get(k) is not v for k, v in bound.items()
        ):
            raise ValueError("host context changed, reconcile before continuing")

    def guarded(target):
        def invoke(operand, advice):
            check()
            if claim(frame["occurrence"]) is not True:
                raise RuntimeError("already claimed or uncertain, reconcile prior effect")
            check()
            # Counsel chooses an eligible target. Only the host supplies its data.
            return bound[target](operand)
        return invoke

    return chiron.realize(packet, {k: guarded(k) for k in options},
                          lambda decision: record(deepcopy(decision)))
