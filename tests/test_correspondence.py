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
