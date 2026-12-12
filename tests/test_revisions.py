"""Independently recover the answer from the printed records at each requested cutoff."""
from pathlib import Path
from collections import defaultdict, Counter
import json,tempfile,sys,unittest
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from revision import generate,score,cfg
from compile_packets import compile_packets
from records import sha,spec,material

class TestRevision(unittest.TestCase):
    def test_dates(self):
        packets=generate()
        self.assertEqual(packets,json.loads((ROOT/'revision_cases.json').read_bytes()))
        groups=defaultdict(list)
        for code,q in packets.items():
            groups[q['case'],q['target']].append(q)
            self.assertNotIn(code,material(q))
            definition=next(t for t in cfg['cases']if t['name']==q['case'])
            event,=[line for line in q['files']['ledger.txt'].splitlines()if line.split()[1]==q['target']]
            via=event.split()[-1].strip('.')
            latest={}
            for line in q['files']['extracts.txt'].splitlines():
                stem,src,stamp,desc=line.split(' | ')
                sid,key=stem.split()
                day=stamp.split()[-1]
                if via!=key or day>q['date']:continue
                if src not in latest or latest[src][0]<day:latest[src]=(day,sid.strip('[]'),desc.rstrip('.'))
            self.assertEqual(set(latest),set(cfg['sources']))
            facts={v[-1]for v in latest.values()}
            if facts=={cfg['u'],cfg['v']}:action='request'
            elif facts=={definition['x']}:action='flag'
            elif facts=={definition['y']}:action='clear'
            elif facts=={definition['x'],definition['y']}:action='reconcile'
            else:self.fail('unhandled evidence')
            self.assertEqual(q['key'],dict(action=action,via=via,evidence=sorted([event.split()[0].strip('[]')]+[v[1]for v in latest.values()])))
        changes=Counter()
        for group in groups.values():
            self.assertEqual(sorted(v['date']for v in group),cfg['dates'])
            self.assertEqual(len({material(v).replace(v['date'],'DATE')for v in group}),1)
            self.assertEqual(len({tuple(v['key']['evidence'])for v in group}),len(cfg['dates']))
            changes[len({v['key']['action']for v in group})>1]+=1
        self.assertEqual(changes[True],changes[False])
        for day in cfg['dates']:
            self.assertEqual(Counter(v['key']['action']for v in packets.values()if v['date']==day),Counter({a:len(cfg['cases'])for a in cfg['values']}))

    def test_results(self):
        data=generate()
        rows=list(map(json.loads,(ROOT/'revision_answers.jsonl').read_text().splitlines()))
        saved=json.loads((ROOT/'revision_scores.json').read_bytes())
        for key,v in score(data,rows).items():self.assertEqual(saved[key],v)
        for k,digest in saved['inputs'].items():self.assertEqual(sha((ROOT/k).read_bytes()),digest)
        for invalid in [rows[:-1],rows+[rows[0]],rows[1:]+[rows[-1]]]:
            with self.assertRaises(ValueError):score(data,invalid)
        next(x for x in rows if 'final'in x)['final']+=' '
        with self.assertRaises(ValueError):score(data,rows)

    def test_packages(self):
        def files(root):return {str(p.relative_to(root)):sha(p.read_bytes())for p in root.rglob('*')if p.is_file()and p.suffix!='.pyc'}
        actual=files(ROOT/'revision_tasks')
        with tempfile.TemporaryDirectory()as tmp:
            compile_packets(Path(tmp),generate())
            self.assertEqual(files(Path(tmp)),actual)
        audit=json.loads((ROOT/'revision_controls.json').read_bytes())
        self.assertEqual(audit['file_sha256'],actual)
        self.assertEqual(len(audit['traces']),len(generate()))
        self.assertTrue(all(row['status']=='PASS'for row in audit['traces']))
