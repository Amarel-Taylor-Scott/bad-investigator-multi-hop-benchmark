"""Check record identity independently from the answer key, plus replay and packaging."""
from collections import Counter,defaultdict
import json,re,unittest,sys,runpy,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from records import build,grade,material,sha,spec
from evaluate import evaluate
from compile_packets import compile_packets

class Verification(unittest.TestCase):
    def test_identity(self):
        groups=defaultdict(list)
        for k,r in build().items():
            groups[r['case']].append(r)
            event=next(q for q in r['files']['events.txt'].splitlines()if q.split()[1]+'.' in r['prompt'])
            via=event.split()[-1].rstrip('.')
            rows=[q for q in r['files']['register.txt'].splitlines() if via in q]
            sources=[event]+(rows or [r['files']['inventory.txt']])
            self.assertEqual(via,r['key']['via'])
            self.assertEqual(sorted(q.split()[0].strip('[]')for q in sources),r['key']['evidence'])
            definition=next(x for x in spec['cases']if x['label']==r['case'])
            present={t for t in ['concern','other'] if any(definition[t] in q for q in rows)}
            action='request' if not present else 'reconcile' if len(present)>1 else 'flag' if 'concern'in present else 'clear'
            self.assertEqual(r['key']['action'],action)
            self.assertNotIn(k,material(r))
        for family in groups.values():
            self.assertEqual(len({json.dumps(x['files'])for x in family}),1)
            self.assertEqual(Counter(q['key']['action'] for q in family),Counter(spec['options'].values()))

    def test_controls(self):
        for k,r in build().items():
            key=r['key']
            self.assertTrue(grade(json.dumps(key),key)['passed'])
            for x in ['', '{}', json.dumps(dict(key,evidence=key['evidence'][:-1])),
                      json.dumps(dict(key,evidence=key['evidence']*2)),json.dumps(dict(key,via=True)),
                      json.dumps(dict(key,extra=True)),json.dumps(key)[:-1]+',"via":"X"}']:
                self.assertFalse(grade(x,key)['passed'])
            test=runpy.run_path(str(ROOT/'tasks'/k/'tests/test_outputs.py'))
            self.assertTrue(test['grade'](json.dumps(key),key)['passed'])

    def test_replay(self):
        rows=list(map(json.loads,(ROOT/'responses.jsonl').read_text().splitlines()))
        score=evaluate(build(),rows)
        saved=json.loads((ROOT/'scores.json').read_bytes())
        for key,values in score.items():self.assertEqual(saved[key],values)
        for name,h in saved['inputs'].items():self.assertEqual(sha((ROOT/name).read_bytes()),h)
        r=next(x for x in rows if 'final'in x)
        r['final']+=' '
        with self.assertRaises(AssertionError):evaluate(build(),rows)

    def test_compilation(self):
        def files(root):
            return {str(p.relative_to(root)):sha(p.read_bytes())for p in root.rglob('*') if p.is_file() and p.suffix!='.pyc'}
        current=files(ROOT/'tasks')
        with tempfile.TemporaryDirectory()as path:
            compile_packets(Path(path))
            self.assertEqual(current,files(Path(path)))
        receipt=json.loads((ROOT/'controls.json').read_bytes())
        self.assertEqual(current,receipt['file_sha256'])
        self.assertEqual(len(receipt['traces']),len(build()))
        self.assertTrue(all(t['status']=='PASS'for t in receipt['traces']))
