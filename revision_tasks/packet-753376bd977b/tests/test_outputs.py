from pathlib import Path
import json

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

if __name__ == "__main__":
    try:
        raw=Path("/app/output/answer.json").read_text()
    except (OSError,UnicodeError):
        raw=""
    checks=grade(raw,{'via': 'K915', 'action': 'reconcile', 'evidence': ['S502', 'S708', 'S710']})
    reward=int(checks["passed"])
    Path("/logs/verifier/rewards.json").write_text(json.dumps(dict(reward=reward,checks=checks)))
    Path("/logs/verifier/reward.txt").write_text(str(reward))
