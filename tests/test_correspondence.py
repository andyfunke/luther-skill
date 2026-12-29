"""Question-to-edition correspondence at the public packet boundary."""
import copy
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'skills/luther/scripts'))
from evidence import Resolver


class Correspondence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reader = Resolver()

    def test_revision_round_trip(self):
        r = self.reader
        pins = sorted(r.names['loom'])
        self.assertEqual(len(pins), 2)
        for order in (pins, pins[::-1], ['loom', 'loom']):
            packet = json.loads(json.dumps(r.brief(order)['evidence']))
            self.assertEqual(set(packet['sources']), set(pins))
            for question, item in zip(order, packet['questions']):
                self.assertEqual({ref[0] for ref in item['use']},
                                 set(pins) if question == 'loom' else {question})
                for key, path in item['use']:
                    field = packet['sources'][key]['fields'][path]
                    self.assertEqual(field, r.slice(key, path)['value'])

    def test_definition_frames_preserve_all_editions(self):
        r = self.reader
        for term, pins in r.names.items():
            for frame in ('What is {}?', 'What is {} in RHA?',
                          'Please define {}.', 'Can you explain {} to me?'):
                question = frame.format(term)
                self.assertEqual(set(r.rank(question)[0]), pins, question)
                result = r.resolve(question)
                self.assertEqual({(f['pin'], f['pointer']) for f in result['fields']},
                                 {(pin, '/topic/definition') for pin in pins}, question)
                self.assertEqual(bool(result['open']), len(pins) > 1, question)

    def test_do_not_discard_qualifiers(self):
        r = self.reader
        for q in ('What is Horus in Loom?', 'What is the difference between Horus and Janus?',
                  'What is Horus in RHA and who runs horus.born?', 'What is my run?'):
            self.assertIsNone(r.definition_name(q))
        self.assertNotEqual(r.rank('What is Horus in RHA?'),
                            r.rank('What is horus.born in RHA?'))
        self.assertTrue(r.resolve('What is my run?')['open'])
