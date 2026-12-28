import unittest
from pathlib import Path
import sys,json
import itertools

root=Path(__file__).resolve().parents[1]/'skills'/'luther'
sys.path.insert(0,str(root/'scripts'))
from luther import compare, find, records, read_topic


class Luther(unittest.TestCase):
    def test_graph(self):
        all_rows=list(records())
        ids={r['topic']['id'] for r in all_rows}
        self.assertEqual(len(ids),len(all_rows))
        self.assertEqual(len(ids),204)
        self.assertEqual(len({r['topic']['key'] for r in all_rows}),204)
        for r in all_rows:
            t=r['topic']
            self.assertEqual(set(r['sources']),set(t['sources']))
            self.assertTrue(set(t['related'])<=ids)
            self.assertTrue(r['url'].endswith('article-'+t['id']+'.html'))

    def test_direct_read(self):
        self.assertEqual(read_topic("ada")["topic"]["id"], "ada")
        for key in ["not-a-topic", "../dispatch", "*"]:
            with self.assertRaises(ValueError):
                read_topic(key)

    def test_index(self):
        import re
        index = (root/"references/index.md").read_text(encoding="utf-8")
        paths = re.findall(r"\]\(([^)]+[.]json)\)",index)
        paths=[x for x in paths if "://" not in x]
        self.assertEqual(len(paths),204)
        self.assertEqual({root/"references"/p for p in paths},set((root/"references").rglob("*.json")))

    def test_search(self):
        for q,key in [('Superlative Echoance','harmonic'),('recipient effect','recipient'),
                      ('MechanicalGen','mechanicalgen'),('recipient-entity','recipient-entity')]:
            self.assertEqual(find(q)[0]['id'],key)
        self.assertFalse(find('zyzxxyyx'))
        with self.assertRaises(ValueError):
            find('  ')

    def test_direction(self):
        t=next(r['topic'] for r in records() if r['topic']['id']=='transfer-register')
        pairs={(x['sender'],x['recipient']):x['result'] for x in t['transfers']}
        self.assertEqual(set(pairs),set(itertools.permutations(['hecate','janus','daedalus'],2)))
        for (a,b),r in pairs.items():
            self.assertNotEqual(r,pairs[b,a])

    def test_box(self):
        data=json.loads((root/'examples/comparison/dispatch.json').read_bytes())
        case='two damaged parts in one box'
        self.assertEqual(compare(data)['separating_examples'],[case])
        data['observed'][case]=2
        self.assertEqual(compare(data)['compatible_groups'],[['One replacement per part']])
        data['observed'][case]=3
        self.assertEqual(compare(data)['state'],'none')

    def test_indistinguishable(self):
        result=compare({'predictions':{'a':{'x':2},'b':{'x':2}}})
        self.assertEqual(result['state'],'one')
        self.assertEqual(result['compatible_groups'],[['a','b']])
        self.assertEqual(result['separating_examples'],[])

    def test_joint_discrimination(self):
        rows={str(i):{'a':i//2,'b':i%2,'c':0} for i in range(4)}
        for p in (rows,dict(reversed(list(rows.items())))):
            self.assertEqual(compare({'predictions':p})['separating_examples'],['a','b'])

    def test_type(self):
        self.assertEqual(compare({'predictions':{'a':{'x':True},'b':{'x':1}}})['state'],'several')

    def test_reject(self):
        for p in ({},{'a':{'x':0},'b':{'y':1}},{'x':{str(i):i for i in range(17)}}):
            with self.assertRaises(ValueError):
                compare({'predictions':p})
        with self.assertRaises(ValueError):
            compare({'predictions':{'a':{'x':1}},'observed':{'y':1}})
