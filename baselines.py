"""Measure how much structure reveals when all case language is discarded."""
from records import build,grade,ROOT
from repeat import change
from collections import Counter
import re,json

def codes(text):
    return re.findall(r'\b[STK][0-9]+\b',text)

def minimal(item):
    target,=codes(item['prompt'])
    start,=[codes(line) for line in item['files']['events.txt'].splitlines()if target in codes(line)]
    evidence,_,via=start
    matches=[codes(row)[0] for row in item['files']['register.txt'].splitlines()if via in codes(row)]
    action='request'if not matches else 'reconcile'if len(matches)>1 else 'clear'
    return {'action':action,'via':via,'evidence':[evidence]+(matches or codes(item['files']['inventory.txt']))}

def audit(data):
    out={}
    for view,fn in [('original',lambda item,key:item),('changed',change)]:
        scores=Counter()
        for name,org in data.items():
            q=fn(org,name)
            answer=minimal({'prompt':q['prompt'],'files':q['files']})
            result=grade(json.dumps(answer),q['key'])
            scores.update(n=1,passed=result['passed'],correct_link=result['via'],correct_sources=result['evidence'],
                          concerns=q['key']['action']=='flag',missed_concerns=q['key']['action']=='flag'and not result['flagged'])
        out[view]=dict(scores)
    return out
if __name__=='__main__':
    result=audit(build())
    print(result)
    (ROOT/'baseline_scores.json').write_text(json.dumps(result,indent=1)+'\n')
