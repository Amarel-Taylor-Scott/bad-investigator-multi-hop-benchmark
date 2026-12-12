"""Paired as-of decisions. Reconstruct every request offline. Live mode sends the public examples only."""
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import json,random,sys
from records import ROOT,spec,grade,sha,material
from evaluate import send,payload

cfg=json.loads((ROOT/'revision_grid.json').read_bytes())
def generate():
    rng=random.Random(cfg['seed'])
    result={}
    for item in cfg['cases']:
        ids=iter(rng.sample(range(spec['record_base'],spec['record_stop']),spec['record_stop']-spec['record_base']))
        def tag(prefix):return prefix+str(next(ids))
        ledger=[];lines=[];pending=[]
        first=list(cfg['values'])
        rng.shuffle(first)
        switch=dict(zip(item['swap'],reversed(item['swap']),strict=True))
        second=[switch.get(x,x) for x in first]
        for actions in zip(first,second,strict=True):
            target,via,row=map(tag,'TKS')
            ledger.append(f"[{row}] {target} {item['link']} {via}.")
            for index,(date,action) in enumerate(zip(cfg['dates'],actions,strict=True)):
                prompt='\n\n'.join([spec['header'],cfg['question'].format(target=target,date=date),cfg['instruction']])
                parts=cfg['values'][action].copy()
                rng.shuffle(parts)
                evidence=[row]
                for source,issues,part in zip(cfg['sources'],cfg['issues'],parts,strict=True):
                    sid=tag('S')
                    evidence.append(sid)
                    desc=item[part] if part in item else cfg[part]
                    lines.append(f"[{sid}] {via} | {source} | released {issues[index]} | {desc}.")
                key=dict(via=via,action=action,evidence=sorted(evidence))
                packet=cfg['prefix']+sha(prompt.encode())[:spec['id_width']]
                if packet in result:raise ValueError('duplicate identity')
                result[packet]=dict(case=item['name'],target=target,date=date,prompt=prompt,key=key)
                pending.append(packet)
        rng.shuffle(ledger);rng.shuffle(lines)
        docs={'ledger.txt':'\n'.join(ledger),'extracts.txt':'\n'.join(lines),
              'policy.txt':item['policy'],'intake.txt':item['note']}
        for packet in pending:result[packet]['files']=docs.copy()
    return dict(sorted(result.items()))

def score(items,rows):
    by_request={r['request_sha256']:r for r in rows}
    if len(by_request)!=len(rows) or len(rows)!=cfg['budget']:raise ValueError('attempt count')
    marks=[];summary=[]
    for model in spec['models']:
        group=defaultdict(list)
        for packet,item in items.items():
            _,digest=payload(model,cfg['arm'],item)
            r=by_request.pop(digest)
            if (r['model'],r['packet'],r['arm'])!=(model,packet,cfg['arm']):raise ValueError('mismatched request')
            if ('error'in r)==('final'in r):raise ValueError('answer status')
            if 'final'in r and sha(r['final'].encode())!=r['answer_sha256']:raise ValueError('answer checksum')
            gold=item['key']
            mark=grade(r.get('final',''),gold)
            row=dict(packet=packet,case=item['case'],target=item['target'],date=item['date'],
                     expected=gold['action'],model=model,error='error'in r,**mark)
            group[item['case'],item['target']].append(row)
            marks.append(row)
        for k,subset in [('All',[q for q in marks if q['model']==model])]+[(d,[q for q in marks if q['model']==model and q['date']==d])for d in cfg['dates']]:
            vals={v:sum(q[v]for q in subset)for v in ('schema','action','passed','error','evidence','via')}
            for name,kind,condition in [('missed','flag',False),('false_flags','clear',True)]:
                part=[q for q in subset if q['expected']==kind]
                vals[name]=sum(q['flagged']==condition for q in part)
                vals[name+'_n']=len(part)
            if k=='All':
                vals['pairs']=len(group)
                vals['both_passed']=sum(all(x['passed']for x in pair)for pair in group.values())
                vals['both_actions']=sum(all(x['action']for x in pair)for pair in group.values())
                for changed,label in [(True,'changed'),(False,'stable')]:
                    pairs=[pair for pair in group.values()if (len({x['expected'] for x in pair})>1)==changed]
                    vals[label+'_n']=len(pairs)
                    vals[label+'_pass']=sum(all(x['passed']for x in pair)for pair in pairs)
            summary.append(dict(model=model,as_of=k,n=len(subset),**vals))
    if by_request:raise ValueError('unmatched requests')
    return dict(summary=summary,records=marks)

def main():
    data=generate()
    cases=ROOT/'revision_cases.json'
    if '--build' in sys.argv:
        cases.write_text(json.dumps(data,indent=1,ensure_ascii=False)+'\n')
        return
    if data!=json.loads(cases.read_bytes()):raise ValueError('changed records')
    jobs=[]
    for model in spec['models']:
        for packet,item in data.items():jobs.append((model,cfg['arm'],packet,*payload(model,cfg['arm'],item)))
    random.Random(cfg['seed']).shuffle(jobs)
    if len(jobs)!=cfg['budget']or len({x[-1]for x in jobs})!=len(jobs):raise ValueError('budget')
    path=ROOT/'revision_answers.jsonl'
    if '--live'in sys.argv:
        with path.open('x')as f,ThreadPoolExecutor(spec['workers'])as pool:
            for idx,r in enumerate(pool.map(send,jobs),start=1):
                print(json.dumps(r),file=f,flush=True)
                print(idx,r.get('error','ok'),flush=True)
    result=score(data,list(map(json.loads,path.read_text().splitlines())))
    result['inputs']={name:sha((ROOT/name).read_bytes())for name in ('revision_grid.json','grid.json','revision_cases.json','revision_answers.jsonl','revision.py','records.py','evaluate.py')}
    (ROOT/'revision_scores.json').write_text(json.dumps(result,indent=1)+'\n')
    for row in result['summary']:print(row)
if __name__=='__main__':main()
