"""Offline, revision-bound evidence selection for Luther."""
from collections import defaultdict
from copy import deepcopy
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
        self.operations = sorted({normalize(r['topic']['ports']['id']) for r in self.by_pin.values()
                                  if r['topic'].get('ports')}, key=lambda n: (-len(n), n))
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
        framed = re.fullmatch(
            r'(?:what does (.+?) (?:receive|accept|emit|produce)|'
            r'(?:who runs|who executes|which actor performs) (.+)|'
            r'what (?:inputs|outputs) does (.+?) (?:receive|accept|emit|produce)|'
            r'(?:what is|define) (.+?) and what are its (?:inputs|outputs))', clean)
        if framed:
            subject = next(name for name in framed.groups() if name)
            if subject in self.names:
                return sorted(self.names[subject]), True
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

    def candidates(self, query, selected=None):
        """Keep distinct readings. A shared tag never joins two different subjects."""
        hits, exact = (selected, True) if selected else self.rank(query)
        if self.definition_name(query) and not query.startswith('luther:'):
            return [(self.by_pin[key]['topic']['title'], [(key, 'definition', {'definition'})],
                     {'definition'}) for key in hits]
        tags = self._duties(query)
        matched = [] if selected else matches(self.nodes, query)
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
                fields = ports | ({'definition'} if 'definition' in tags else set()) if not tags - set(PORTS) - {'definition'} else fields | ports
            if 'sources' in tags:
                fields.add('sources')
            choices = [(key, field, {field}) for field in sorted(fields)]
            plans.append((topic['title'], choices, fields))
        return plans

    def _subjects(self, query):
        """Split only independently named subjects. Keep a shared predicate intact."""
        clean = normalize(query)
        pair = re.fullmatch(r'(?:what is the difference between|compare) (.+?) (?:and|with) (.+)', clean)
        if pair:
            parts = ['define ' + name for name in pair.groups()]
            if all(self.definition_name(part) for part in parts):
                return parts
        parts = re.split(r'\s+and\s+(?=(?:who|what|which|how|define|explain)\b)', query, flags=re.I)
        if len(parts) > 1 and all(self.rank(part)[1] for part in parts):
            return parts
        return [query]

    def _duties(self, query):
        if self.definition_name(query):
            return {'definition'}
        text = normalize(query)
        # An operation's own spelling (e.g. horus.reproduce) is not a duty.
        for name in self.operations:
            text = re.sub(r'\b' + re.escape(name) + r'\b', ' ', text)
        tags = self.spots(text)
        if 'actor' in tags and 'execution' not in self.spots(re.sub(r'\bwho (?:runs|executes)\b', '', text)):
            tags.discard('execution')
        if tags & set(PORTS) and ' and what are its ' not in text:
            tags.discard('definition')
        return tags

    def _read(self, query, selected=None):
        result = self._project(query, selected)
        requested = self._duties(query)
        supported = set()
        for field in result['fields']:
            supported.update(field['covers'])
            path = field['pointer'].removeprefix('/topic/')
            supported.add(path)
            for role, location in PORTS.items():
                if location == path:
                    supported.add(role)
        missing = sorted(requested - supported)
        if missing:
            result['missing'] = missing
            result['open'].append('No explicit field coverage for ' + ', '.join(missing) + '.')
        return result

    def resolve(self, query):
        if not isinstance(query, str) or not query.strip():
            raise ValueError('Supply one question')
        if self._personal(query):
            return dict(fields=[], open=['Actual run needs its receipt. Documentation is insufficient.'],
                        alternatives=[])
        parts = self._subjects(query)
        if len(parts) == 1:
            return self._read(query)
        result = dict(fields=[], open=[], alternatives=[], parts=[])
        seen = set()
        for part in parts:
            answer = self._read(part)
            addresses = []
            for field in answer['fields']:
                pair = (field['pin'], field['pointer'])
                addresses.append(list(pair))
                if pair not in seen:
                    result['fields'].append(field)
                    seen.add(pair)
            for key in ('open', 'alternatives'):
                result[key].extend(answer[key])
            result['parts'].append(dict(question=part, use=addresses, open=answer['open']))
        return result

    @staticmethod
    def _personal(query):
        return re.search(r'\b(my|our|this) (own )?(run|session|execution)\b', normalize(query))

    def offer(self, query):
        """A host may request one bounded choice. No model or tool is invoked here."""
        result = self.resolve(query)
        if not result['open'] or self._personal(query):
            return None
        if 'parts' in result:
            return {'unresolved': [part['question'] for part in result['parts'] if part['open']]}
        pins = {f['pin'] for f in result['fields']}
        if not pins or result.get('missing'):
            pins = set(self.by_pin)
        choices = {}
        for pin in sorted(pins):
            topic = self.by_pin[pin]['topic']
            choices[pin] = [topic['title'], topic['section'], topic['definition']]
        ticket = digest([query, choices, result['open']])
        return dict(ticket=ticket, choices=choices, open=result['open'])

    def settle(self, query, ticket, selection):
        """Accept only exact, distinct offered pins for this question and catalogue."""
        offer = self.offer(query)
        if not offer or 'ticket' not in offer or ticket != offer['ticket']:
            raise ValueError('No matching offer')
        if (not isinstance(selection, list) or
                any(not isinstance(k, str) or k not in offer['choices'] for k in selection)
                or len(set(selection)) != len(selection)):
            raise ValueError('Invalid selection')
        if not selection:
            return self.resolve(query)
        answer = self._read(query, selection)
        previous = self.resolve(query)
        if previous.get('missing') and previous['fields']:
            present = {(f['pin'], f['pointer']) for f in answer['fields']}
            for field in previous['fields']:
                if (field['pin'], field['pointer']) not in present:
                    answer['fields'].append(field)
            if {f['pin'] for f in previous['fields']} != set(selection):
                answer['open'].append('Confirm the selected subject before attributing its fields to another.')
        return answer

    def _project(self, query, selected=None):
        result = dict(fields=[], open=[], alternatives=[])
        plans = self.candidates(query, selected)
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

    @staticmethod
    def indexed(packet):
        """Encode a canonical batch using zero-based positions local to this packet."""
        result = deepcopy(packet)
        sources = result['sources']
        positions = {pin: i for i, pin in enumerate(sources)}
        result['sources'] = [[pin, source] for pin, source in sources.items()]
        for question in result['questions']:
            for ref in question['use']:
                ref[0] = positions[ref[0]]
        return result

    @staticmethod
    def expand(packet):
        """Decode a local table. Use verify to authenticate it against the questions."""
        result = deepcopy(packet)
        try:
            table = result['sources']
            if not isinstance(table, list):
                raise ValueError('Expected an indexed packet')
            sources = {}
            for row in table:
                if not isinstance(row, list) or len(row) != 2:
                    raise ValueError('Invalid source row')
                pin, source = row
                if not isinstance(pin, str) or pin in sources:
                    raise ValueError('Invalid or duplicate pin')
                sources[pin] = source
            for question in result['questions']:
                for ref in question['use']:
                    index, path = ref
                    if type(index) is not int or not 0 <= index < len(table):
                        raise ValueError('Invalid packet-local index')
                    pin, source = table[index]
                    if path not in source['fields']:
                        raise ValueError('Unbound field')
                    ref[0] = pin
            result['sources'] = sources
        except (KeyError, TypeError, IndexError) as exc:
            raise ValueError('Malformed indexed packet') from exc
        return result

    def verify(self, questions, packet):
        """Reconstruct the ordered projection and read every reference back."""
        expected = self.batch(questions)
        if isinstance(packet, dict) and isinstance(packet.get('sources'), list):
            if digest(packet) != digest(self.indexed(expected)):
                raise ValueError('Indexed packet differs from requested projection')
            packet = self.expand(packet)
        if digest(packet) != digest(expected):
            raise ValueError('Packet differs from requested projection')
        for question in packet['questions']:
            for key, path in question['use']:
                value = packet['sources'][key]['fields'][path]
                if digest(value) != self.slice(key, path)['sha256']:
                    raise ValueError('Source value differs from the pinned field')
        return True

    def brief(self, questions):
        """One pre-inference payload for hosts that own initial context."""
        from luther import ROOT
        packet = self.indexed(self.batch(questions))
        self.verify(questions, packet)
        return dict(instructions=(ROOT.parent/'SKILL.md').read_text('utf-8'),
                    evidence=packet)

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
                source['fields'][field['pointer']] = deepcopy(field['value'])
                refs.append([key, field['pointer']])
            answers.append(dict(use=refs, **{k: v for k, v in result.items() if k != 'fields'}))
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
