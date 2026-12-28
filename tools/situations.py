"""Qualify the bounded situation profile against published Hecate and Supergit."""
from pathlib import Path
from itertools import product
import hashlib
import importlib.util
import json
import sys

ROOT = Path(__file__).resolve().parents[1] / 'skills/luther'
sys.path.insert(0, str(ROOT / 'scripts'))
from luther import records, pin
from quipu import branches

HECATE = 'ffcc36295c8a8ea76f6a0981b4fb28809f7f371f'
DIGEST = '160c8925b45f0e3a3bc01dd8a2507519d102858048e9648f98288b9796a9d67b'


def build(engine, master):
    pins = {r['topic']['id']: pin(r['topic']) for r in records()}
    nodes = branches(master, pins)
    routes = {' / '.join(n['path']): [pins[k] for k in n['ids']] for n in nodes}
    # A situation's path binds the object and the objective. Only the same
    # effect, scope and revision are compared within an evidence assignment.
    axes = dict(situation=list(routes), evidence=['absent', 'reported', 'direct'],
                outcome=['unknown', 'observed success', 'observed failure'],
                scope=['part', 'whole'], need=['explain', 'judge'],
                initiative=['invite a check', 'settled'])
    report = engine.enumerate_profile(axes, {
        'observation requires direct evidence': {
            'evidence': ['absent', 'reported'], 'outcome': axes['outcome'][1:]}},
        {'initiative': {'need': ['explain']}})
    # Independently reconstruct every admissible reading. Explanations alone
    # never require an intervention. Judgments must preserve the distinction.
    expected = set()
    for path, source, result, scope, need, action in product(*axes.values()):
        if source == 'direct' or result == 'unknown':
            expected.add((path, source, result, scope, need, action if need == 'judge' else None))
    got = {tuple(row['values'].get(k) for k in axes) for row in report['leaves']}
    if got != expected:
        raise ValueError('Lost or invented situation')
    report.update(routes=routes, hecate=HECATE,
                  master=hashlib.sha256(master.encode()).hexdigest())
    return report


def load_engine(checkout):
    path = Path(checkout) / 'skills/triple-hecate/scripts/admission.py'
    if hashlib.sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError('Expected admission.py from ' + HECATE)
    spec = importlib.util.spec_from_file_location('admission', path)
    engine = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(engine)
    return engine


if __name__ == "__main__":
    report = build(load_engine(sys.argv[1]), (ROOT/'references/glossary.md').read_text('utf8'))
    print(json.dumps(report, indent=2))
