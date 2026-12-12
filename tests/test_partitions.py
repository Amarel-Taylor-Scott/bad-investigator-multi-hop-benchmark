"""All rows below are generated identifiers. No private case text is used."""
from pathlib import Path
import sys,unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from series_partition import check,plan,grid
from revision import cfg

class TestPartition(unittest.TestCase):
    def setUp(self):
        self.rows=[]
        for area in plan['groups']:
            for side in plan['partitions']:
                for _ in range(area[side]):
                    uid=str(len(self.rows))
                    self.rows.append(dict(id=uid,group=area['name'],split=side,
                        **{k:False for k in grid['flags']+[plan['prior_use_flag']]},
                        **{k:[uid] for k in grid['relations']}))
    def test_plan(self):
        self.assertEqual(check(self.rows)['records'],sum(area[side]for area in plan['groups'] for side in plan['partitions']))
        self.assertEqual([x['name']for x in plan['groups']],[x['name']for x in cfg['cases']])
        with self.assertRaises(ValueError):check(self.rows[:-1])
    def test_prior_use(self):
        row=next(r for r in self.rows if r['split']==plan['audit_name'])
        for key in grid['flags']+[plan['prior_use_flag']]:
            row[key]=True
            with self.assertRaises(ValueError):check(self.rows)
            row[key]=False
        del row[plan['prior_use_flag']]
        with self.assertRaises(ValueError):check(self.rows)
    def test_interim_audit_overlap(self):
        audit=next(r for r in self.rows if r['split']==plan['audit_name'])
        interim=next(r for r in self.rows if r['split']not in (plan['audit_name'],grid['public_name']))
        for relation in grid['relations']:
            audit[relation].extend(interim[relation])
            with self.assertRaises(ValueError):check(self.rows)
            audit[relation].pop()
