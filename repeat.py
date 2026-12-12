"""Evaluate repeatability and invariance on public records. Offline unless --live is explicit."""
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from statistics import mean
from datetime import datetime,timezone
from records import ROOT,sha,spec,build,material,grade
from evaluate import send
import re,random,sys,json

settings=json.loads((ROOT/'repeat_grid.json').read_bytes())
def replace_codes(text,book):
    return re.sub(r'\b[TSK][0-9]+\b',lambda match:book[match.group()],text)

def change(case,code):
    rng=random.Random(str(settings['seed'])+'|'+code)
    codes=sorted(set(re.findall(r'\b[TSK][0-9]+\b',material(case))))
    new=rng.sample(range(settings['low'],settings['high']),len(codes))
    book={k:k[0]+str(v)for k,v in zip(codes,new)}
    def repl(raw):return replace_codes(raw,book)
    variant={**case,'prompt':repl(case['prompt']),'files':{},'key':dict(action=case['key']['action'],
              via=repl(case['key']['via']),evidence=sorted(map(repl,case['key']['evidence'])))}
    for name,body in case['files'].items():
        parts=repl(body).splitlines()
        rng.shuffle(parts)
        variant['files'][name]='\n'.join(parts)
    variant['files']['note.txt']=settings['noise']
    reverse={v:k for k,v in book.items()}
    assert replace_codes(variant['prompt'],reverse)==case['prompt']
    for name,ref in case['files'].items():
        assert sorted(replace_codes(variant['files'][name],reverse).splitlines())==sorted(ref.splitlines())
    assert sorted(reverse[x]for x in variant['key']['evidence'])==case['key']['evidence']
    assert reverse[variant['key']['via']]==case['key']['via']
    return variant

def prepare():
    jobs=[]
    for key,original in build().items():
        for view in settings['views']:
            item=original if view=='original'else change(original,key)
            obj={'messages':[{'role':'system','content':spec['arms'][settings['arm']]},{'role':'user','content':material(item)}],
                 'temperature':settings['temperature'],'max_tokens':spec['max_tokens']}
            raw=json.dumps(obj,sort_keys=True).encode()
            for model in spec['models']:
                for trial in range(settings['repeats']):
                    request=sha(model.encode()+raw)
                    identity=sha(json.dumps([key,view,model,trial,request]).encode())
                    jobs.append((identity,trial,view,item,(model,settings['arm'],key,raw,request)))
    random.Random(settings['seed']).shuffle(jobs)
    if len(jobs)>settings['cap']:raise ValueError('budget')
    assert len(set(x[0]for x in jobs))==len(jobs)
    return jobs

def run(pair):
    identity,trial,view,_,job=pair
    out=send(job)
    return dict(**out,identity=identity,trial=trial,view=view)

def collect():
    jobs=prepare()
    path=ROOT/'trials.jsonl'
    entries=list(map(json.loads,path.read_text().splitlines()))if path.exists()else []
    seen={a['identity']:a for a in entries}
    assert len(entries)==len(seen)
    if '--live'in sys.argv:
        with path.open('a')as f, ThreadPoolExecutor(settings['workers'])as pool:
            for r in pool.map(run,[x for x in jobs if x[0]not in seen]):
                seen[r['identity']]=r
                print(json.dumps(r),file=f,flush=True)
                print(len(seen),r.get('error','ok'),flush=True)
    assert len(seen)==len(jobs)
    records=[]
    for identity,trial,view,item,job in jobs:
        r=seen[identity]
        model,_,packet,_,request=job
        assert (r['model'],r['packet'],r['request_sha256'],r['trial'],r['view'])==(model,packet,request,trial,view)
        if 'error'not in r:assert sha(r['final'].encode())==r['answer_sha256']
        mark=grade(r.get('final',''),item['key'])
        records.append(dict(model=model,packet=packet,trial=trial,view=view,group=item['group'],case=item['case'],
                            expected=item['key']['action'],error='error'in r,**mark))
    return records
if __name__=='__main__':
    data=collect()
    (ROOT/'marks.json').write_text(json.dumps(data,indent=1)+'\n')
    print('verified',len(data))
