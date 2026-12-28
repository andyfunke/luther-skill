"""Reader-level obligations, including probes outside the frozen comparison."""
import itertools
import random
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'skills/luther'
sys.path.insert(0, str(ROOT/'scripts'))
import evidence as ev
from luther import editions, pin


class Slicing(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.engine = ev.Resolver()
        cls.records = {pin(r['topic']): r for r in editions()}

    def test_identity(self):
        for key, record in self.records.items():
            self.assertEqual(self.engine.slice(key, '/topic/definition')['value'],
                             record['topic']['definition'])
        with self.assertRaises(ValueError):
            self.engine.slice(key + '0', '/topic/definition')
        for path in ('', '/topic', '/topic/../../', '/topic/sections/~2'):
            with self.assertRaises(ValueError):
                self.engine.slice(key, path)

    def test_coverage(self):
        result = self.engine.resolve('Before construction, does Born run tests, how often may the writer retry and what blocks release?')
        self.assertFalse(result['open'])
        self.assertEqual(len(result['fields']), 1)
        row = result['fields'][0]
        self.assertIn('not its feature', row['value'])
        self.assertEqual(row['pointer'], '/topic/procedure')
        self.assertEqual(row['id'], 'port-horus-born')
        self.assertTrue({'execution', 'retry', 'blocking'} <= set(row['covers']))
        self.assertEqual(row['status'], 'Static contract')

    def test_outside_battery(self):
        for key, topic in self.records.items():
            t = topic['topic']
            if t.get('ports', {}).get('inputs'):
                field = self.engine.slice(key, '/topic/ports/inputs/0')
                self.assertEqual(field['value'], t['ports']['inputs'][0])
        row = self.engine.resolve('What inputs does horus.defer accept?')
        self.assertIn('/topic/ports/inputs', [r['pointer'] for r in row['fields']])
        self.assertTrue(self.engine.resolve('florp zzyxy')['open'])
        self.assertTrue(self.engine.resolve('Exactly when did my run start?')['open'])
        self.assertEqual(self.engine.resolve('Define Quipu'), self.engine.resolve('Define Quipu'))
        self.assertTrue(self.engine.resolve('Define Quipu')['fields'])

    def test_exhaustive(self):
        rng = random.Random(810)
        for n in range(1, 8):
            for _ in range(20):
                costs = [rng.randrange(1, 90) for _ in range(n)]
                masks = [rng.randrange(1, 16) for _ in costs]
                target = 0
                for mask in masks:
                    target |= mask
                candidates = []
                for bits in itertools.product([0, 1], repeat=n):
                    total = 0
                    ids = tuple(i for i, bit in enumerate(bits) if bit)
                    for i in ids:
                        total |= masks[i]
                    if total == target:
                        candidates.append((sum(costs[i] for i in ids), len(ids), ids))
                self.assertEqual(ev.cover(masks, costs, target), min(candidates)[2])

    def test_tied_and_missing(self):
        self.assertEqual(ev.cover([1, 1], [3, 3], 1), (0,))
        self.assertRaises(ValueError, ev.cover, [1], [1], 3)

    def test_batch(self):
        query = 'What inputs does horus.defer accept?'
        out = self.engine.batch([query, query, 'florp zzyxy'])
        self.assertEqual(len(out['sources']), 1)
        self.assertEqual(out['questions'][0], out['questions'][1])
        self.assertTrue(out['questions'][2]['open'])
        self.assertEqual(self.engine.resolve('Which actor performs horus.defer?')['fields'][0]['value'], 'horus')
        self.assertEqual(self.engine.resolve('What are the outputs of horus.defer?')['fields'][0]['pointer'],
                         '/topic/ports/outputs')
        self.assertFalse(self.engine.resolve('Which model of bicycle should I buy?')['fields'])

    def test_other_operations(self):
        for record in self.records.values():
            ports = record['topic'].get('ports', {})
            if ports.get('inputs') and ports.get('id'):
                query = 'What inputs does ' + ports['id'] + ' receive?'
                fields = self.engine.resolve(query)['fields']
                self.assertIn((pin(record['topic']), '/topic/ports/inputs'),
                              [(x['pin'], x['pointer']) for x in fields], query)

    def test_question_words_do_not_discard_obligations(self):
        fields = self.engine.resolve('What are the details saved in horus.defer and can the other work proceed?')['fields']
        self.assertIn('/topic/procedure', [x['pointer'] for x in fields])
        data = self.engine.resolve('What did a Harmonic used to be called and how do we test it?')
        self.assertEqual({x['pointer'] for x in data['fields']}, {'/topic/procedure', '/topic/definition'})

    def test_named_context(self):
        packet = self.engine.brief(['What do you call credit for a file that already existed?'])
        self.assertIn('instructions', packet)
        source = next(iter(packet['evidence']['sources'].values()))
        self.assertEqual(source['title'], 'Exoconvergence')
        self.assertEqual(source['id'], 'exo')
        self.assertEqual(self.engine.slice(next(iter(packet['evidence']['sources'])),
                                           '/topic/title')['value'], source['title'])
