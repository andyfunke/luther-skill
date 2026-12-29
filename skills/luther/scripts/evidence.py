"""Offline, revision-bound evidence selection for Luther."""
from collections import defaultdict
from functools import lru_cache
from hashlib import sha256
import json
from math import log
import re

from quipu import branches, matches, normalize

TEXT = ('definition', 'procedure', 'example')


def digest(value):
    return sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                             separators=(',', ':')).encode()).hexdigest()


def point(record, pointer):
    """Read one RFC 6901 field. Never interpret an address as a file path."""
    if not pointer.startswith(('/topic/', '/sources/')) or re.search(r'~(?![01])', pointer):
        raise ValueError('Expected a field pointer under topic or sources')
    obj = record
    for token in pointer[1:].split('/'):
        key = token.replace('~1', '/').replace('~0', '~')
        if isinstance(obj, list) and re.fullmatch(r'0|[1-9][0-9]*', key) and int(key) < len(obj):
            obj = obj[int(key)]
        elif isinstance(obj, dict) and key in obj:
            obj = obj[key]
        else:
            raise ValueError('Unresolved pointer: ' + pointer)
    return obj


def cover(masks, costs, required):
    """Assign the most constrained open spot first. Memoize equivalent suffixes."""
    if len(masks) != len(costs) or any(c < 0 for c in costs):
        raise ValueError('Bad field costs')

    @lru_cache(None)
    def visit(remaining):
        if not remaining:
            return 0, 0, ()
        choices = min(([i for i, mask in enumerate(masks) if mask & (1 << bit)]
                       for bit in range(remaining.bit_length()) if remaining & (1 << bit)), key=len)
        if not choices:
            raise ValueError('Uncovered spot')
        best = None
        for i in choices:
            if best and costs[i] > best[0]:
                continue
            cost, size, ids = visit(remaining & ~masks[i])
            option = (cost + costs[i], size + 1, tuple(sorted((*ids, i))))
            if best is None or option < best:
                best = option
        return best
    return visit(required)[2]


class Resolver:
    def __init__(self):
        from luther import ROOT, editions, pin
        self.by_pin = {}
        self.ids = {}
        self.names = defaultdict(set)
        self.index = defaultdict(set)
        self.tokens = {}
        for record in editions():
            t = record['topic']
            key = pin(t)
            if key in self.by_pin:
                raise ValueError('Duplicate edition')
            self.by_pin[key] = record
            self.ids.setdefault(t['id'], key)
            for name in (t.get('ports', {}).get('id', ''), t['title'], t['id'], *t['aliases'], record.get('glossary_name', '')):
                if name:
                    self.names[normalize(name)].add(key)
            self.tokens[key] = {}
            for field in ('title', *TEXT):
                tokens = set(normalize(t[field]).split())
                self.tokens[key][field] = tokens
                for word in tokens:
                    self.index[word].add(key)
        self.nodes = branches((ROOT/'glossary.md').read_text('utf8'), self.ids)

    def slice(self, key, pointer):
        if key not in self.by_pin:
            raise ValueError('Unknown key or stale edition')
        record = self.by_pin[key]
        value = point(record, pointer)
        t = record['topic']
        return dict(id=t['id'], pin=key, title=t['title'], pointer=pointer, status=t['status'],
                    sha256=digest(value), value=value)

    def definition_name(self, query):
        """Recognize a whole catalogue name, leaving other qualifications intact."""
        clean = normalize(query)
        if clean in self.names:
            return clean
        match = re.fullmatch(
            r'(?:please |can you |could you )?(?:define|explain|what is|what are) (.+)',
            clean)
        if not match:
            return None
        phrase = match[1]
        for tail in ('', ' in rha', ' to me'):
            if not phrase.endswith(tail):
                continue
            name = phrase.removesuffix(tail)
            for candidate in (name, re.sub(r'^(?:the|a|an) ', '', name)):
                if candidate in self.names:
                    return candidate
        return None

    def rank(self, query):
        """Return exact aliases first, otherwise score discriminating words."""
        if query in self.by_pin:
            return [query], True
        if query.startswith('luther:'):
            raise ValueError('Unknown key or stale edition')
        clean = normalize(query)
        phrase = self.definition_name(query)
        if phrase in self.names:
            return sorted(self.names[phrase]), True
        named = set()
        for name, pins in self.names.items():
            if (' ' in name and len(name) >= 6 and
                    ' ' + name + ' ' in ' ' + clean + ' '):
                named.update(pins)
        if named:
            return sorted(named), True
        terms = {w for w in clean.split() if len(w) >= 4 and
                 w not in COMMON and 0 < len(self.index.get(w, ())) < 40}
        scores = defaultdict(float)
        for word in sorted(terms):
            for key in self.index[word]:
                scores[key] += log(len(self.by_pin) / len(self.index[word])) * (
                    3 if word in self.tokens[key]['title'] else 1)
        ranked = sorted(scores, key=lambda k: (-scores[k], k))
        return [k for k in ranked if scores[k] >= max(5, scores[ranked[0]] * .78)][:3], False

    def spots(self, query):
        words = normalize(query)
        return {tag for tag, pattern in ASK.items() if re.search(r'\b(?:' + pattern + r')\b', words)}

    def candidates(self, query):
        """Keep distinct readings. A shared tag never joins two different subjects."""
        hits, exact = self.rank(query)
        if self.definition_name(query) and not query.startswith('luther:'):
            return [(self.by_pin[key]['topic']['title'], [(key, 'definition', {'definition'})],
                     {'definition'}) for key in hits]
        tags = self.spots(query)
        matched = matches(self.nodes, query)
        typed = [n for n in matched if n['fields']]
        # An operation has its own actor and ports. An overview cannot replace them.
        if 'sources' in tags and hits:
            typed = []
        if tags & set(PORTS) and any(self.by_pin[k]['topic'].get('ports') for k in hits):
            typed = []
        plans = []
        for node in typed:
            choices = [(self.ids[k], field, set(labels)) for k, field, labels in node['fields']]
            available = set.union(*(labels for _, _, labels in choices))
            obligations = available - OPTIONAL
            obligations |= tags & available
            plans.append((node['path'][-2], choices, obligations))
        if plans:
            return plans
        if not exact and matched:
            hits = [self.ids[k] for k in matched[0]['ids'][:2]]
        for key in dict.fromkeys(hits):
            topic = self.by_pin[key]['topic']
            fields = {'definition'} if tags == {'definition'} else {'definition', 'procedure'}
            if tags & {'example', 'limits', 'observed'} or re.search(r'\d', topic['example']):
                fields.add('example')
            ports = {PORTS[tag] for tag in tags & set(PORTS)
                     if PORTS[tag].split('/')[-1] in topic.get('ports', {})}
            if ports:
                fields = ports if not tags - set(PORTS) - {'definition'} else fields | ports
            if 'sources' in tags:
                fields.add('sources')
            choices = [(key, field, {field}) for field in sorted(fields)]
            plans.append((topic['title'], choices, fields))
        return plans

    def resolve(self, query):
        if not isinstance(query, str) or not query.strip():
            raise ValueError('Supply one question')
        result = dict(fields=[], open=[], alternatives=[])
        if re.search(r'\b(my|our|this) (own )?(run|session|execution)\b', normalize(query)):
            result['open'].append('Actual run needs its receipt. Documentation is insufficient.')
            return result
        plans = self.candidates(query)
        if not plans:
            result['open'].append('No reliable subject. Use find/read or ask for the missing distinction.')
        if len(plans) > 1:
            result['alternatives'] = [name for name, _, _ in plans]
            result['open'].append('Check these subjects separately before choosing or combining them.')
        selected = {}
        for name, rows, needed in plans:
            # Do not optimize across unrelated subjects or discard a required qualifier.
            bits = {tag: 1 << i for i, tag in enumerate(sorted(needed))}
            fields, masks, costs = [], [], []
            for key, path, labels in rows:
                mask = sum(bits[t] for t in labels & needed)
                if not mask:
                    continue
                field = self.slice(key, '/topic/' + path)
                fields.append(field)
                masks.append(mask)
                costs.append(len(json.dumps(field['value'], ensure_ascii=False).encode()))
            for i in cover(masks, costs, sum(bits.values())):
                field = fields[i]
                addr = (field['pin'], field['pointer'])
                field['covers'] = sorted(tag for tag in needed if bits[tag] & masks[i])
                if addr in selected:
                    field['covers'] = sorted(set(field['covers'] + selected[addr]['covers']))
                selected[addr] = field
        result['fields'] = list(selected.values())
        return result

    def brief(self, questions):
        """One pre-inference payload for hosts that own initial context."""
        from luther import ROOT
        return dict(instructions=(ROOT.parent/'SKILL.md').read_text('utf-8'),
                    evidence=self.batch(questions))

    def batch(self, questions):
        """Project each unique field once. Index answers back to the caller's order."""
        if not isinstance(questions, list) or not questions:
            raise ValueError('Expected a nonempty list of questions')
        sources, answers = {}, []
        for query in questions:
            result = self.resolve(query)
            refs = []
            for field in result['fields']:
                key = field['pin']
                source = sources.setdefault(key, dict(id=field['id'], title=field['title'],
                                                      status=field['status'], fields={}))
                source['fields'][field['pointer']] = field['value']
                refs.append([key, field['pointer']])
            answers.append(dict(use=refs, open=result['open'], alternatives=result['alternatives']))
        return dict(sources=sources, questions=answers)

COMMON = set('what when where which about have does were would should could someone before after actually your this that their these thing there every something project'.split())
PORTS = dict(inputs='ports/inputs', outputs='ports/outputs', actor='ports/actor')
OPTIONAL = {'replication'}
ASK = {
    'definition': 'define|definition|what is|what are|meaning',
    'example': 'example|demonstration|trial|how many|experiment|figures',
    'procedure': 'how does|what happens|procedure|steps|how do',
    'execution': 'run|execute|executes|execution|runs',
    'retry': 'retry|retries|chances|sent back|how often|returns',
    'blocking': 'blocks?|holds?|stops?|unresolved|continue',
    'inputs': 'inputs?|receives?|accepts?',
    'outputs': 'outputs?|produces?|emits?',
    'actor': 'who performs|actor|which actor|who executes|who runs',
    'sources': 'sources?|citations?',
    'limits': 'guarantee|proves?|cost|cause|caused',
    'replication': 'replicate|replication|reproduce',
}
