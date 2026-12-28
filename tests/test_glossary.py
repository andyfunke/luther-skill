import json
from pathlib import Path
import re
import sys
import unittest

skill = Path(__file__).resolve().parents[1] / 'skills/luther'
sys.path.insert(0, str(skill / 'scripts'))
from luther import editions, find, pin, read_topic, route


class Glossary(unittest.TestCase):
    def test_master(self):
        text = (skill / 'references/glossary.md').read_text('utf-8')
        pins = re.findall(r"`(luther:[0-9a-f]{20}@[0-9a-f]{64})`", text)
        self.assertEqual(len(pins), 205)
        self.assertCountEqual(pins, [pin(r['topic']) for r in editions()])
        self.assertEqual(len(set(pins)), len(pins))
        terms = re.findall(r"\[([^\]]+)\]\([^)]+\.json\) \(`([\w-]+)`\) — ", text)
        self.assertEqual(len(terms), 62)
        for name, key in terms:
            with self.subTest(name=name):
                self.assertEqual(route(name)[0]['id'], key)

    def test_revision(self):
        guide = read_topic('loom')
        wiki = guide['wiki_edition']
        self.assertNotEqual(pin(guide['topic']), pin(wiki['topic']))
        self.assertEqual(read_topic(pin(wiki['topic'])), wiki)
        with self.assertRaises(ValueError):
            read_topic(guide['topic']['key'] + '@' + '0' * 64)
        self.assertEqual(read_topic('recipient')['topic']['id'], 'recipient')
        self.assertEqual(route('What is a recipient?')[0]['id'], 'recipient-entity')
        self.assertEqual(route('recipient effect')[0]['id'], 'recipient')

    def test_questions(self):
        cases = {
            'How can I get started with my idea?': 'workshop',
            'Does a smaller model work?': 'rha-techno-capability',
            'It keeps retrying the same broken fix': 'healing',
            'Which change broke this?': 'supergit',
            'How can I tell two approaches apart?': 'archimedes',
            'Who decides if we can continue?': 'ada',
            'What could go wrong here?': 'hecate',
            'Which acceptance criteria should I write?': 'jacquard',
            'How do I build this in one go?': 'factory',
            'Can we remove duplicates?': 'megistus',
            'Are we done yet?': 'convergence',
            'Who received the output?': 'receipt',
        }
        for query, expected in cases.items():
            with self.subTest(query=query):
                self.assertEqual(route(query)[0]['id'], expected)
        for query in ['All tests pass but we charged twice', 'Everything passed but I got billed twice']:
            results = find(query)
            self.assertTrue({'recipient', 'frozen'} <= {r['id'] for r in results})
            self.assertEqual(len(results), len({r['pin'] for r in results}))
        for query in ['What should I cook for dinner?', 'What next?', 'Handsome handoffs']:
            self.assertEqual(route(query), [])

    def test_situations(self):
        for question, key in [
            ('How do I know Loom is using my local model?', 'loom-local'),
            ('Do all these tests check the same thing?', 'megistus'),
            ('Nobody got their repaired bike back', 'recipient'),
            ('How do I calibrate Parallax?', 'parallax'),
        ]:
            self.assertEqual(find(question)[0]['id'], key)
        for q in ['Which model of bicycle should I buy?', 'I have an idea for dinner']:
            self.assertFalse(route(q))
        self.assertTrue(find('recovery'))
        for row in find('recovery'):
            self.assertEqual(read_topic(row['pin'])['topic']['id'], row['id'])
        both = route('All tests pass but the output went to the wrong destination and never arrived')
        self.assertTrue({'receipt', 'frozen'} <= {r['id'] for r in both})

    def test_occurrences(self):
        from quipu import branches, flash
        from luther import records
        text = (skill / 'references/glossary.md').read_text('utf8')
        pins = {r['topic']['id']: pin(r['topic']) for r in records()}
        nodes = branches(text, pins)
        self.assertGreater(len({n['path'] for n in nodes if 'recipient' in n['ids']}), 1)
        self.assertIn('\n'.join(flash(nodes)), (skill / 'SKILL.md').read_text('utf8'))
        for bad in [text.replace('\t- ', '\t\t- ', 1), text.replace(pins['recipient'], 'stale', 1)]:
            with self.assertRaises(ValueError):
                branches(bad, pins)
