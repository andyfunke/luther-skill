"""Offline retrieval and finite discrimination for Luther. No network or session storage."""
import argparse
from quipu import branches, matches as match_situations
from itertools import combinations
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1] / 'references'


def records():
    for path in sorted(ROOT.rglob('*.json')):
        yield json.loads(path.read_bytes())


def read_topic(topic_id):
    if topic_id.startswith('luther:'):
        for record in editions():
            if pin(record['topic']) == topic_id:
                return record
        raise ValueError('Unknown key or revision')
    if not re.fullmatch(r'[a-z0-9-]+', topic_id):
        raise ValueError('Invalid topic ID')
    paths = list(ROOT.rglob(topic_id + '.json'))
    if len(paths) != 1:
        raise ValueError('Expected one topic. Use find to search.')
    return json.loads(paths[0].read_bytes())


def words(s):
    return re.findall(r'\w+', s.casefold())


def pin(t):
    return t['key'] + '@' + t['revision']


def editions():
    for record in records():
        yield record
        if 'wiki_edition' in record:
            yield record['wiki_edition']


def route(query):
    """Return candidate readings. One question can touch several branches."""
    phrase = ' '.join(words(query))
    if not phrase:
        raise ValueError('Supply a question or term')
    original = phrase
    phrase = re.sub(r'^(?:what (?:is|are)|explain|define) (?:an? |the )?', '', phrase)
    if query.startswith('luther:'):
        matches = [('pin', read_topic(query))]
    else:
        data = list(records())
        by_id = {r['topic']['id']: r for r in data}
        matches = []
        for r in data:
            t = r['topic']
            if phrase in [' '.join(words(v)) for v in (t['id'], t['title'], *t['aliases'])]:
                matches.append(('subject', r))
        # In conversation "recipient" names the party. Explicit read IDs stay literal.
        glossary = [r for r in data if phrase == ' '.join(words(r.get('glossary_name', r['topic']['title'])))]
        if glossary:
            matches = [('name', r) for r in glossary]
        elif query.casefold() in by_id:
            matches = [('id', by_id[query.casefold()])]
        # Keep explicit subjects and applicable situations together. A full
        # identifier is authoritative, while natural language can span paths.
        pins = {k: pin(r['topic']) for k, r in by_id.items()}
        nodes = branches((ROOT / 'glossary.md').read_text('utf8'), pins)
        if not matches:
            for node in match_situations(nodes, query):
                matches.extend((' / '.join(node['path']), by_id[k]) for k in node['ids'])
            explicit = []
            for k, r in by_id.items():
                t = r['topic']
                for term in [t['title'], *t['aliases']]:
                    name = ' '.join(words(term))
                    if (len(name.split()) > 1 and len(name) > 5 and
                            ' ' + name + ' ' in ' ' + original + ' '):
                        explicit.append(('named subject', r))
                        break
            matches = explicit + matches
    results = {}
    for reason, record in matches:
        t = record['topic']
        result = results.setdefault(pin(t), dict(id=t['id'], title=t['title'], pin=pin(t),
                                                status=t['status'], url=record['url'], via=[]))
        result['via'].append(reason)
    return list(results.values())


def find(query):
    candidates = route(query)
    if query.startswith('luther:'):
        return candidates
    terms = words(query)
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
        hits.append((rank, {k: t[k] for k in ('id', 'title', 'status')} |
                     {'url': record['url'], 'pin': pin(t), 'via': ['article search']}))
    ordered = {r['pin']: r for r in candidates}
    for _, hit in sorted(hits, key=lambda x: x[0])[:10]:
        ordered.setdefault(hit['pin'], hit)
    return list(ordered.values())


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
    parser.add_argument('op', choices=['offer','settle','verify','brief','resolve','slice','batch','route','read','find','compare'])
    parser.add_argument('value', nargs='?')
    parser.add_argument('pointer', nargs='?')
    args=parser.parse_args()
    try:
        if args.op not in ('batch','brief','verify') and args.value is None:
            parser.error('Supply a value')
        if args.op in ('resolve', 'batch', 'brief', 'slice', 'offer', 'settle', 'verify'):
            from evidence import Resolver
            engine = Resolver()
            if args.op == 'resolve':
                out = engine.resolve(args.value)
            elif args.op == 'offer':
                out = engine.offer(args.value)
            elif args.op == 'slice':
                if not args.pointer:
                    parser.error('Supply a JSON pointer')
                out = engine.slice(args.value, args.pointer)
            else:
                import sys
                questions = json.loads(sys.stdin.buffer.read().decode('utf-8-sig'))
                if args.op == 'settle':
                    if not isinstance(questions, dict) or set(questions) != {'ticket', 'selection'}:
                        raise ValueError('Expected ticket and selection')
                    out = engine.settle(args.value, questions['ticket'], questions['selection'])
                elif args.op == 'verify':
                    if not isinstance(questions, dict) or set(questions) != {'questions', 'packet'}:
                        raise ValueError('Expected questions and packet')
                    out = {'verified': engine.verify(questions['questions'], questions['packet'])}
                else:
                    out = engine.brief(questions) if args.op == 'brief' else engine.batch(questions)
        elif args.op=='route':
            out=route(args.value)
        elif args.op=='find':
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
