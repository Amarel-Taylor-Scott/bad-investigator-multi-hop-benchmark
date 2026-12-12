"""Offline by default. Optional inference uses only the included public synthetic cases."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
from urllib.request import Request,urlopen
from records import ROOT,spec,build,material,grade,sha
import os,json,sys
def payload(model,arm,item):
    value={'messages':[{'role':'system','content':spec['arms'][arm]},
                       {'role':'user','content':material(item)}],
           'temperature':0.0,'max_tokens':spec['max_tokens']}
    body=json.dumps(value,sort_keys=True).encode()
    return body,sha(model.encode()+body)
def send(pair):
    model,arm,key,body,digest=pair
    account=os.environ['CF_ACCOUNT_ID']
    assert spec['api']=='https://api.cloudflare.com/client/v4/accounts'and account.isalnum()
    assert model.startswith('@cf/') and '..' not in model
    req=Request(spec['api']+'/'+account+'/ai/run/'+model,data=body,headers={'Authorization':'Bearer '+os.environ['CF_INFERENCE_TOKEN'],'Content-Type':'application/json'})
    row=dict(model=model,arm=arm,packet=key,request_sha256=digest,timestamp=datetime.now(timezone.utc).isoformat())
    try:
        with urlopen(req,timeout=spec['timeout'])as r:res=json.load(r)['result']
        final=res.get('response')or(res.get('choices')or [{}])[0].get('message',{}).get('content')
        if type(final)is dict:final=json.dumps(final)
        if type(final)is not str or not final.strip():raise ValueError('empty')
        row.update(final=final,answer_sha256=sha(final.encode()))
    except Exception as e:row['error']=str(getattr(e,'code',type(e).__name__))
    return row
def evaluate(data,rows):
    answers={}
    for row in rows:
        if 'error' in row:continue
        assert row['request_sha256'] not in answers
        answers[row['request_sha256']]=row
    results=[]
    for model in spec['models']:
        for arm in spec['arms']:
            for k,d in data.items():
                _,digest=payload(model,arm,d)
                rec=answers[digest]
                assert (model,arm,k)==(rec['model'],rec['arm'],rec['packet'])
                assert sha(rec['final'].encode())==rec['answer_sha256']
                results.append(dict(packet=k,model=model,arm=arm,group=d['group'],case=d['case'],expected=d['key']['action'],**grade(rec['final'],d['key'])))
    assert len(results)==len(answers)
    report=[]
    for model in spec['models']:
        for arm in spec['arms']:
            for group in ['All',*dict.fromkeys(q['group']for q in spec['cases'])]:
                r=[x for x in results if x['model']==model and x['arm']==arm and group in ('All',x['group'])]
                clean=[x for x in r if x['expected']=='clear']
                flags=[x for x in r if x['expected']=='flag']
                report.append(dict(model=model,arm=arm,group=group,n=len(r),
                  **{z:sum(x[z]for x in r)for z in ['schema','action','via','evidence','passed']},
                  benign=len(clean),false_flags=sum(x['flagged']for x in clean),concerns=len(flags),missed=sum(not x['flagged']for x in flags)))
    return dict(summary=report,records=results)
if __name__=='__main__':
    data=build()
    assert data==json.loads((ROOT/'cases.json').read_bytes())
    cache=ROOT/'responses.jsonl'
    rows=[json.loads(x)for x in cache.read_text().splitlines()]if cache.exists()else []
    if '--live'in sys.argv:
        seen={x['request_sha256']for x in rows if 'error'not in x}
        jobs=[]
        for k,item in data.items():
            for model in spec['models']:
                for arm in spec['arms']:
                    body,digest=payload(model,arm,item)
                    if digest not in seen:jobs.append((model,arm,k,body,digest))
        with cache.open('a')as f,ThreadPoolExecutor(spec['workers'])as pool:
            for result in pool.map(send,jobs):
                rows.append(result)
                print(json.dumps(result),file=f,flush=True)
                print(len(rows),result.get('error','ok'),flush=True)
    scores=evaluate(data,rows)
    scores['inputs']={n:sha((ROOT/n).read_bytes())for n in ['grid.json','records.py','cases.json','responses.jsonl']}
    (ROOT/'scores.json').write_text(json.dumps(scores,indent=1)+'\n')
    for r in scores['summary']:print(r['model'],r['arm'],r['group'],r['action'],r['passed'],r['n'])
