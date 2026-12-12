"""Average at the level of the investigative scenario. Missing planned cells stop reporting."""
import json
from statistics import mean
from collections import Counter,defaultdict
from records import ROOT,build,spec,sha
from repeat import settings,collect

def grouped(rows,key):
    g=defaultdict(list)
    for row in rows:g[row[key]].append(row)
    return g

def macro(rows):
    if not rows:raise ValueError("empty group")
    def score(d,keys):
        if not keys:return mean(int(x['passed']) for x in d)
        return mean(score(q,keys[1:])for q in grouped(d,keys[0]).values())
    return score(rows,['group','case','packet','view'])

def describe(rows):
    targets=grouped(rows,'packet')
    scenarios=grouped(rows,'case')
    complete=sum(all(x['passed']for x in t)for t in targets.values())
    any_pass=sum(any(x['passed']for x in t)for t in targets.values())
    clear=[x for x in rows if x['expected']=='clear']
    flags=[x for x in rows if x['expected']=='flag']
    uncertain=[x for x in rows if x['expected'] in ['request','reconcile']]
    return dict(attempts=len(rows),full=sum(x['passed']for x in rows),errors=sum(x['error']for x in rows),
        invalid=sum(not x['schema']and not x['error'] for x in rows),
        macro=macro(rows),targets=len(targets),always=complete,ever=any_pass,
        scenario_count=len(scenarios),scenarios_all=sum(all(x['passed'] for x in t)for t in scenarios.values()),
        false_flags=sum(x['flagged']for x in clear),clear_n=len(clear),missed=sum(not x['flagged']for x in flags),
        concern_n=len(flags),uncertain_errors=sum(not x['action']for x in uncertain),uncertain_n=len(uncertain),
        track={k:macro(v)for k,v in grouped(rows,'group').items()})

def report(rows):
    cases=build()
    expected={(m,k,w,n) for m in spec['models']for k in cases for w in settings['views']for n in range(settings['repeats'])}
    got=Counter((x['model'],x['packet'],x['view'],x['trial']) for x in rows)
    if got!=Counter(expected):raise ValueError("missing or repeated planned cell")
    for x in rows:
        if any(x[k]!=cases[x['packet']][k] for k in ['case','group']):raise ValueError("scenario mismatch")
    result={}
    for model,data in grouped(rows,'model').items():
        block=describe(data)
        block['views']={k:describe(v)for k,v in grouped(data,'view').items()}
        block['worst_track']=min(block['track'].values())
        leave=[macro([x for x in data if x['case']!=name])for name in grouped(data,'case')]
        block['drop_one_range']=[min(leave),max(leave)]
        result[model]=block
    return result
if __name__=='__main__':
    rows=collect()
    assert rows==json.load(open(ROOT/'marks.json'))
    res=report(rows)
    receipt=dict(models=res,inputs={n:sha((ROOT/n).read_bytes())for n in ('marks.json','trials.jsonl','repeat.py','repeat_grid.json','records.py','grid.json','summarize.py')})
    (ROOT/'stability.json').write_text(json.dumps(receipt,indent=1)+'\n')
    for m,item in res.items():
        print(m,{k:v for k,v in item.items()if k!='views'},[(k,x['full'],x['attempts'],x['always'])for k,x in item['views'].items()])
