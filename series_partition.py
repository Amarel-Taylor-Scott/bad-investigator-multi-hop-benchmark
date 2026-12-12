"""Check that new records match a three-way plan. Read only an explicit local manifest."""
from pathlib import Path
from collections import Counter
import json,sys
from partition import grid,validate

plan=json.loads((Path(__file__).parent/'series_grid.json').read_bytes())
def check(rows):
    result=validate(rows,plan['partitions'])
    expected={(group['name'],side):group[side]for group in plan['groups']for side in plan['partitions']}
    counts=Counter()
    for row in rows:
        side=row[grid['partition_field']]
        used=row.get(plan['prior_use_flag'])
        if type(used)is not bool or (side==plan['audit_name'] and used):raise ValueError('unknown or reused audit material')
        counts[row.get(plan['group_field']),side]+=1
    if counts!=expected:raise ValueError('unexpected allocation')
    return dict(**result,matched_plan=True)
if __name__=='__main__':
    print(json.dumps(check(json.loads(Path(sys.argv[1]).read_bytes()))))
