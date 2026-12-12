"""Isolate the register-count shortcut. Generate a separate public control with equal row counts."""
from collections import Counter,defaultdict
from records import build,spec,ROOT,sha
from baselines import audit,codes
import random,json,re

cfg=json.loads((ROOT/'contrast_grid.json').read_bytes())
def equalize(original):
    result={}
    for definition in spec['cases']:
        related=[item for item in original.values() if item['case']==definition['label']]
        assert Counter(x['key']['action']for x in related)==Counter(cfg['rows'].keys())
        rng=random.Random(str(cfg['seed'])+definition['label'])
        ref=related[0]
        pool=set(range(spec['record_base'],spec['record_stop']))
        ids=iter(rng.sample(sorted(pool),len(pool)))
        taken=set(codes(ref['files']['events.txt']))
        def fresh():
            while True:
                k='S'+str(next(ids))
                if k not in taken:
                    taken.add(k)
                    return k
        files={k:v for k,v in ref['files'].items()if k not in {'register.txt','inventory.txt'}}
        files['inventory.txt']=f'[{fresh()}] Two extracts are present for every reference.'
        records=[]
        witnesses=defaultdict(list)
        for item in related:
            key=item['key']
            via=key['via']
            kinds=cfg['rows'][key['action']].copy()
            rng.shuffle(kinds)
            for issuer,kind in zip(cfg['order'],kinds,strict=True):
                sid=fresh()
                description=definition[kind] if kind in definition else cfg[kind]
                records.append(f"[{sid}] Extract {issuer}. {definition['lookup']} {via} covers {description}.")
                witnesses[via].append(sid)
        rng.shuffle(records)
        files['register.txt']='\n'.join(records)
        for item in related:
            question=item['prompt'].split('Cite only the matching')[0]+cfg['instructions']
            after=item['key']
            via=after['via']
            target,=codes(question)
            event,=[codes(r)[0]for r in files['events.txt'].splitlines()if target in codes(r)]
            gold=dict(action=after['action'],via=via,evidence=sorted([event,*witnesses[via]]))
            result['packet-'+sha(question.encode())[:spec['id_width']]]=dict(group=item['group'],case=item['case'],
                files=files.copy(),prompt=question,key=gold)
    assert len(result)==len(original)
    return result

if __name__=='__main__':
    items=equalize(build())
    (ROOT/cfg['path']).write_text(json.dumps(items,indent=1,ensure_ascii=False)+'\n')
    metrics=audit(items)
    (ROOT/'equal_scores.json').write_text(json.dumps(metrics,indent=1)+'\n')
    print(metrics)
