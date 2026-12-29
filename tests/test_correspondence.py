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
            self.assertTrue(r.verify(order, packet))
            packet = r.expand(packet)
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

    def test_compound_scopes_and_ports(self):
        r = self.reader
        query = 'What is Horus in RHA and who runs horus.born?'
        self.assertEqual({(x['id'], x['pointer']) for x in r.resolve(query)['fields']},
                         {('horus', '/topic/definition'), ('port-horus-born', '/topic/ports/actor')})
        comparison = r.resolve('What is the difference between Horus and Janus in RHA?')
        self.assertEqual({x['id'] for x in comparison['fields']}, {'horus', 'janus'})
        for pin, rec in r.by_pin.items():
            port = rec['topic'].get('ports')
            if not port:
                continue
            for role in ('actor', 'inputs', 'outputs'):
                reply = r.resolve(port['id'] + ' ' + role)
                self.assertEqual([(x['pin'], x['pointer']) for x in reply['fields']],
                                 [(pin, '/topic/ports/' + role)])
        self.assertTrue(r.resolve('Exactly who runs my run?')['open'])

    def test_offered_population_and_refusal(self):
        r = self.reader
        q = 'florp zzyxy'
        offer = r.offer(q)
        self.assertEqual(len(offer['choices']), len(r.by_pin))
        key = next(iter(r.names['janus']))
        token = offer['ticket']
        self.assertEqual({f['pin'] for f in r.settle(q, token, [key])['fields']}, {key})
        self.assertTrue(r.settle(q, token, [])['open'])
        for selection in ([key, key], [key+'0'], ['invented'], key, [False]):
            self.assertRaises(ValueError, r.settle, q, token, selection)
        self.assertRaises(ValueError, r.settle, q+' now', token, [key])
        loom = r.offer('What is Loom?')
        self.assertEqual(set(loom['choices']), r.names['loom'])
        self.assertRaises(ValueError, r.settle, 'What is Loom?', loom['ticket'], [key])
        self.assertEqual(len(r.settle('What is Loom?', loom['ticket'], list(loom['choices']))['fields']), 2)
        self.assertIsNone(r.offer('What is Janus?'))
        self.assertIsNone(r.offer('When did my run start?'))

    def test_missing_ports_do_not_invent_a_contract(self):
        r = self.reader
        reply = r.resolve('What inputs does Exoconvergence receive?')
        self.assertIn('inputs', reply['missing'])
        self.assertTrue(reply['open'])
        self.assertNotIn('/topic/ports/inputs', [x['pointer'] for x in reply['fields']])

    def test_receiving_reader(self):
        r = self.reader
        questions = ['What is Horus?', 'What is Janus?']
        packet = r.batch(questions)
        self.assertTrue(r.verify(questions, packet))
        altered = copy.deepcopy(packet)
        altered['questions'].reverse()
        self.assertRaises(ValueError, r.verify, questions, altered)
        altered = copy.deepcopy(packet)
        pin, path = altered['questions'][0]['use'][0]
        altered['sources'][pin]['fields'][path] = 'wrong'
        self.assertRaises(ValueError, r.verify, questions, altered)
        altered = copy.deepcopy(packet)
        altered['questions'][0]['use'].clear()
        self.assertRaises(ValueError, r.verify, questions, altered)

    def test_subject_does_not_imply_a_specific_operation(self):
        r = self.reader
        for query in ('What does Horus receive?', 'What is Horus and what are its inputs?'):
            result = r.resolve(query)
            self.assertEqual({f['id'] for f in result['fields']}, {'horus'})
            self.assertIn('inputs', result['missing'])
        result = r.resolve('What is horus.defer and what are its outputs?')
        self.assertEqual({f['pointer'] for f in result['fields']},
                         {'/topic/definition', '/topic/ports/outputs'})

    def test_recovery_preserves_supported_evidence(self):
        r = self.reader
        question = 'What does Horus receive?'
        offer = r.offer(question)
        key = next(iter(r.names['horus defer']))
        answer = r.settle(question, offer['ticket'], [key])
        self.assertEqual({f['id'] for f in answer['fields']}, {'horus', 'port-horus-defer'})
        self.assertTrue(answer['open'])
