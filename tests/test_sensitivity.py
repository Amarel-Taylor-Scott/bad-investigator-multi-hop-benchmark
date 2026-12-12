import unittest,sys,json
from pathlib import Path
from collections import Counter
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base))
from records import build,spec,sha
from repeat import settings,collect,change
from partition import validate,grid
from contrast import equalize
from baselines import audit
from summarize import report

class TestVerification(unittest.TestCase):
    def test_stats(self):
        cases=build()
        rows=collect()
        self.assertEqual(len(rows),settings['cap'])
        self.assertEqual(rows,json.loads((base/'marks.json').read_bytes()))
        scores=json.loads((base/'stability.json').read_bytes())
        self.assertEqual(scores['models'],report(rows))
        for name,value in scores['inputs'].items():self.assertEqual(sha((base/name).read_bytes()),value)
        for a in scores['models'].values():
            self.assertAlmostEqual(a['macro'],a['full']/a['attempts'])
            self.assertLessEqual(a['always'],a['ever'])
            self.assertGreaterEqual(a['macro'],a['worst_track'])
        for incomplete in [rows[:-1],rows+[rows[0]]]:
            with self.assertRaises(ValueError):report(incomplete)

    def test_equivalence(self):
        cases=build()
        for k,r in cases.items():
            remapped=change(r,k)
            self.assertEqual(remapped,change(r,k))
            self.assertEqual(remapped['key']['action'],r['key']['action'])
            self.assertNotEqual(remapped['key']['via'],r['key']['via'])
        matched=equalize(cases)
        self.assertEqual(len(set(len(x['key']['evidence'])for x in matched.values())),1)
        self.assertEqual(matched,json.loads((base/'equal_records.json').read_bytes()))
        forms=Counter(x['key']['action']for x in matched.values())
        self.assertEqual(len(set(forms.values())),1)
        first,second=audit(cases),audit(matched)
        for view in settings['views']:
            self.assertEqual(first[view]['missed_concerns'],first[view]['concerns'])
            self.assertEqual(second[view]['passed'],forms['reconcile'])
            self.assertGreater(first[view]['passed'],second[view]['passed'])

    def test_groups(self):
        def example(uid,label):
            return dict(id=uid,split=label,**{k:[uid]for k in grid['relations']},**{k:False for k in grid['flags']})
        a=example('u',grid['public_name'])
        b=example('v',grid['private_name'])
        self.assertEqual(validate([a,b])['shared_groups'],0)
        for key in grid['relations']:
            for val in ([],a[key]):
                with self.assertRaises(ValueError):validate([a,dict(b,**{key:val})])
        for key in grid['flags']:
            with self.assertRaises(ValueError):validate([a,dict(b,**{key:True})])
        with self.assertRaises(ValueError):validate([a,b,b])
