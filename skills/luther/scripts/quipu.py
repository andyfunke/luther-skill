"""Read Luther's tab-indented Quipu occurrences. No separate routing database."""
import re

START = '<!-- situations -->'
END = '<!-- /situations -->'


def normalize(text):
    return ' '.join(re.findall(r'\w+', text.casefold()))


def branches(text, pins):
    """Resolve paths to their parent without deriving record identity from position."""
    if text.count(START) != 1 or text.count(END) != 1:
        raise ValueError('Expected one situation tree')
    lines = text.split(START)[1].split(END)[0].strip('\n').splitlines()
    stack, nodes = [], {}
    for line in lines:
        m = re.fullmatch(r'(\t*)- (\S.*)', line)
        if not m or len(m[1]) > len(stack):
            raise ValueError('Invalid Quipu indentation: ' + line)
        stack = stack[:len(m[1])]
        label = m[2]
        if label.startswith(('? ', '! ', '@ ', '= ')):
            path = tuple(stack)
            if len(path) < 3:
                raise ValueError('Missing category, question or distinction')
            node = nodes.setdefault(path, dict(path=path, include=[], exclude=[], ids=[], fields=[]))
            if label.startswith('= '):
                _, key, claim = label.split()
                field, tags = claim.split('=')
                if key not in node['ids'] or not all(tags.split(',')):
                    raise ValueError('Unbound field ' + label)
                node['fields'].append((key, field, tags.split(',')))
            elif label.startswith('@ '):
                _, key, pin = label.split()
                if pins.get(key) != pin or key in node['ids']:
                    raise ValueError('Unknown, repeated or stale target ' + key)
                node['ids'].append(key)
            else:
                field = 'include' if label.startswith('? ') else 'exclude'
                for phrase in label[2:].split(' | '):
                    terms = [normalize(part) for part in phrase.split(' + ')]
                    if not all(terms):
                        raise ValueError('Empty match')
                    node[field].append(terms)
        else:
            stack.append(label)
    if not nodes or any(not b['ids'] or not b['include'] for b in nodes.values()):
        raise ValueError('Missing situation or destination')
    return list(nodes.values())


def matches(nodes, query):
    words = ' ' + normalize(query) + ' '

    def score(terms):
        return sum(len(t.split()) for t in terms) if all(' ' + t + ' ' in words for t in terms) else 0

    hits = []
    for node in nodes:
        strength = max(map(score, node['include']))
        if strength and not any(map(score, node['exclude'])):
            hits.append((strength, node))
    return [node for _, node in sorted(hits, key=lambda item: -item[0])]


def flash(nodes):
    return ['- ' + ' / '.join(n['path'][:-1]) + ' ' + n['path'][-1] +
            ' → ' + ', '.join(n['ids']) for n in nodes]
