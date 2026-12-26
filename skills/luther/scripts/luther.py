"""Offline retrieval and finite discrimination for Luther. No network or session storage."""
import argparse
from itertools import combinations
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1] / 'references'


def records():
    for path in sorted(ROOT.rglob('*.json')):
        yield json.loads(path.read_bytes())


def read_topic(topic_id):
    if not re.fullmatch(r'[a-z0-9-]+', topic_id):
        raise ValueError('Invalid topic ID')
    paths = list(ROOT.rglob(topic_id + '.json'))
    if len(paths) != 1:
        raise ValueError('Expected one topic. Use find to search.')
    return json.loads(paths[0].read_bytes())


def words(s):
    return re.findall(r'\w+', s.casefold())


def find(query):
    terms = words(query)
    if not terms:
        raise ValueError("Supply a term or topic ID")
    hits = []
    for record in records():
        t = record['topic']
        names = [' '.join(words(v)) for v in (t['id'], t['title'], *t['aliases'])]
        title = ' '.join(names)
        body = ' '.join(words(' '.join([t['definition'], t['procedure'], t['example'],
                              *t.get('sections', {}).values(), json.dumps(t.get('transfers', []), ensure_ascii=False)])))
        if not all(q in (title + ' ' + body).split() for q in terms):
            continue
        rank = (t['id'] != query.casefold(), ' '.join(terms) not in names,
                -sum(q in title.split() for q in terms), t['title'])
        hits.append((rank, {k: t[k] for k in ('id', 'title', 'status')} | {'url': record['url']}))
    return [v for _, v in sorted(hits, key=lambda x:x[0])][:10]


def compare(data):
    """Minimum distinct additional cases. Identical prediction vectors stay grouped."""
    if not isinstance(data, dict):
        raise ValueError("Expected an object containing predictions")
    p = data.get('predictions')
    known = data.get('observed', {})
    if not isinstance(p, dict) or not p or not isinstance(known, dict):
        raise ValueError("Expected named predictions and an optional observation map")
    if len(p) > 32 or any(not isinstance(row, dict) or not row for row in p.values()):
        raise ValueError("Use 1–32 alternatives with nonempty prediction maps")
    cases = list(next(iter(p.values())))
    if len(cases) > 16 or any(set(row) != set(cases) for row in p.values()):
        raise ValueError("Use the same 1–16 examples for every alternative")
    if set(known) - set(cases):
        raise ValueError("Observation outside supplied examples")
    def token(x):
        return json.dumps(x, ensure_ascii=False, allow_nan=False, sort_keys=True)
    groups = {}
    for name,row in p.items():
        if all(token(row[k]) == token(v) for k,v in known.items()):
            groups.setdefault(tuple(token(row[k]) for k in cases), []).append(name)
    signatures = list(groups)
    possible = [i for i,c in enumerate(cases) if c not in known]
    def separates(choice):
        return len({tuple(v[i] for i in choice) for v in signatures}) == len(signatures)
    choice = next(c for n in range(len(possible)+1)
                  for c in combinations(possible,n) if separates(c))
    return dict(state=['none','one','several'][min(2,len(groups))],
                compatible_groups=list(groups.values()),
                separating_examples=[cases[i] for i in choice],
                predictions={cases[i]:{n:p[n][cases[i]] for g in groups.values() for n in g}
                             for i in choice})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('op', choices=['read','find','compare'])
    parser.add_argument('value')
    args=parser.parse_args()
    try:
        if args.op=='find':
            out=find(args.value)
        elif args.op=='read':
            out=read_topic(args.value)
        else:
            out=compare(json.loads(Path(args.value).read_text(encoding='utf-8-sig')))
    except (OSError, ValueError) as e:
        parser.error(str(e))
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
