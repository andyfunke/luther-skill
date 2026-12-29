"""The wire format must recover the original ordered Quipu projection."""
import copy
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'skills/luther/scripts'))
from evidence import Resolver


class Indices(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reader = Resolver()

    def test_reversible(self):
        r = self.reader
        pins = sorted(r.names['loom'])
        for qs in [pins, pins[::-1], ['loom', 'loom'], ['florp zzyxy']]:
            canonical = r.batch(qs)
            packet = json.loads(json.dumps(r.indexed(canonical), sort_keys=True))
            self.assertEqual([row[0] for row in packet['sources']], list(canonical['sources']))
            self.assertEqual(r.expand(packet), canonical)
            self.assertTrue(r.verify(qs, packet))
            self.assertTrue(r.verify(qs, canonical))

    def test_wrong_indices(self):
        r = self.reader
        qs = sorted(r.names['loom'])
        packet = r.indexed(r.batch(qs))
        for value in [-1, 1, 2, True, False, 0.0, '0', None]:
            bad = copy.deepcopy(packet)
            bad['questions'][0]['use'][0][0] = value
            self.assertRaises(ValueError, r.verify, qs, bad)

    def test_wrong_table(self):
        r = self.reader
        qs = sorted(r.names['loom'])
        packet = r.indexed(r.batch(qs))
        for change in ('swap', 'duplicate', 'stale', 'drop', 'pointer', 'value'):
            bad = copy.deepcopy(packet)
            table = bad['sources']
            if change == 'swap':
                table.reverse()
            elif change == 'duplicate':
                table.append(table[0])
            elif change == 'stale':
                table[0][0] += '0'
            elif change == 'drop':
                table.pop()
            elif change == 'pointer':
                bad['questions'][0]['use'][0][1] = '/missing'
            else:
                table[0][1]['fields'].clear()
            self.assertRaises(ValueError, r.verify, qs, bad)

    def test_brief_uses_one_pin_for_repeated_fields(self):
        r = self.reader
        qs = ['What is Horus?'] * 4
        packet = r.brief(qs)['evidence']
        self.assertIsInstance(packet['sources'], list)
        self.assertEqual(len(packet['sources']), 1)
        self.assertEqual(json.dumps(packet).count(packet['sources'][0][0]), 1)
        self.assertEqual(r.expand(packet), r.batch(qs))
        self.assertTrue(all(q['use'] == [[0, '/topic/definition']] for q in packet['questions']))
