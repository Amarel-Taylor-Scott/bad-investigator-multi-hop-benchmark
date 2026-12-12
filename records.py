"""Compile matched public records. The task requests an action and an auditable evidence path."""
from pathlib import Path
import hashlib,json,random
ROOT=Path(__file__).resolve().parent
spec=json.loads((ROOT/'grid.json').read_text())
def sha(raw):return hashlib.sha256(raw).hexdigest()

def build():
    rng=random.Random(spec['seed'])
    def identifiers(prefix):
        seen=set()
        def new():
            while True:
                value=prefix+str(rng.randrange(spec['record_base'],spec['record_stop']))
                if value not in seen:
                    seen.add(value)
                    return value
        return new
    result={}
    for domain in spec['cases']:
        source,first,second=map(identifiers,('S','T','K'))
        target={k:first() for k in spec['modes']}
        link={k:second() for k in target}
        events={k:source() for k in target}
        inventory=source()
        temp={k:[]for k in target}
        mapping={'review':['concern'],'alternative':['other'],'missing':[],'conflict':['concern','other']}
        rows=[]
        for k,classes in mapping.items():
            for classification in classes:
                ident=source()
                temp[k].append(ident)
                rows.append(f"[{ident}] {domain['lookup']} {link[k]} covers {domain[classification]}.")
        event_rows=[f"[{events[k]}] {target[k]} {domain['via']} {link[k]}."for k in target]
        rng.shuffle(rows);rng.shuffle(event_rows)
        docs={'events.txt':'\n'.join(event_rows),'register.txt':'\n'.join(rows),
              'inventory.txt':f'[{inventory}] The attached register lists every available allocation. Other allocations have not been supplied.',
              'policy.txt':domain['policy'],'intake.txt':domain['note']}
        for k in target:
            prompt='\n\n'.join([spec['header'],domain['start']+' '+target[k]+'.',spec['answer_instruction']])
            slug='packet-'+sha(prompt.encode())[:spec['id_width']]
            gold={'action':spec['options'][k],'via':link[k],'evidence':sorted([events[k]]+(temp[k]or[inventory]))}
            if slug in result:raise ValueError(slug)
            result[slug]=dict(group=domain['group'],case=domain['label'],prompt=prompt,files=docs.copy(),key=gold)
    return dict(sorted(result.items()))

def material(item):
    return item['prompt']+'\n\n'+'\n\n'.join(path+'\n'+body for path,body in sorted(item['files'].items()))

def grade(text,key):
    def unique(pairs):
        if len(pairs)!=len(dict(pairs)):raise ValueError('duplicate key')
        return dict(pairs)
    try:
        a=json.loads(text,object_pairs_hook=unique)
    except (ValueError,TypeError,RecursionError):a={}
    if type(a)is not dict:a={}
    evidence=a.get('evidence')
    valid=bool(set(a)==set(key) and type(evidence)is list and all(type(x)is str for x in evidence)
               and type(a.get('action'))is str and type(a.get('via'))is str)
    action=a.get('action')==key['action']
    route=a.get('via')==key['via']
    cite=valid and sorted(evidence)==key['evidence']
    return dict(schema=valid,action=action,via=route,evidence=cite,passed=valid and action and route and cite,
                flagged=a.get('action')=='flag')

if __name__=='__main__':
    (ROOT/'cases.json').write_text(json.dumps(build(),indent=1,ensure_ascii=False)+'\n')
