import json
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import luther_trial as trial


class TrialTests(unittest.TestCase):
    def test_all_turns(self):
        self.assertEqual(len(trial.cases), 8)
        for name, turns in trial.cases.items():
            history = []
            for turn in turns:
                frame = trial.prepare('D', name, history)
                self.assertEqual(list(frame)[-1], 'player')
                self.assertEqual(frame['player'], turn['player'])
                self.assertEqual(len(frame['history']), len(history))
                self.assertNotIn('expect', json.dumps(frame['history']))
                self.assertNotIn(turn['expect'], json.dumps(frame))
                history.append(dict(player=turn['player'], reply='Observed'))
            with self.assertRaises(ValueError):
                trial.prepare('D', name, history)

    def test_crossed_history(self):
        for row in [dict(player='another case', reply='ok'),
                    dict(player=trial.cases['queue'][0]['player'], reply='')]:
            with self.assertRaises(ValueError):
                trial.prepare('D', 'queue', [row])

    def test_controls(self):
        a,b,c,d = [trial.prepare(arm, 'direct', []) for arm in 'ABCD']
        self.assertFalse(a['instructions'])
        self.assertEqual(b['knowledge'], d['knowledge'])
        self.assertTrue(c['instructions'].startswith(b['instructions']))
        self.assertNotEqual(c['instructions'], d['instructions'])
        for arm in ('E','F','unknown'):
            with self.assertRaises(ValueError):
                trial.prepare(arm, 'direct', [])

    def test_queue_consumer(self):
        good = '{"a":[2,1,"keep"],"b":[1,0,"send"]}'
        for bad_turn in (-1, 2, False, None):
            self.assertFalse(trial.queue_accepts(bad_turn, good))
        self.assertTrue(trial.queue_accepts(0, good))
        self.assertFalse(trial.queue_accepts(1, good))
        for bad in ('[]', good.replace('keep','reconcile'),good.replace('1','true'),
                    '{"a":[],' + good[1:], 'Here is ' + good):
            self.assertFalse(trial.queue_accepts(0, bad))
