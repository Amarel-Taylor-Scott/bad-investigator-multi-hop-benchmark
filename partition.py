"""Offline split audit on owner-provided opaque groups. Never logs identifiers or case text."""
from pathlib import Path
from collections import defaultdict
import sys,json

grid=json.loads((Path(__file__).parent/'split_grid.json').read_bytes())
def validate(rows,partitions=None):
    seen=set()
    groups=defaultdict(set)
    sides={grid['public_name'],grid['private_name']}if partitions is None else set(partitions)
    if grid['public_name']not in sides or len(sides)<=1:raise ValueError('invalid partition plan')
    observed=set()
    for row in rows:
        uid=row.get(grid['id_field'])
        label=row.get(grid['partition_field'])
        if type(uid)is not str or not uid.strip() or uid!=uid.strip()or uid in seen:raise ValueError("record identity")
        seen.add(uid)
        if label not in sides:raise ValueError("unknown split")
        observed.add(label)
        for flag in grid['flags']:
            if type(row.get(flag))is not bool:raise ValueError("unverified exposure")
            if label!=grid['public_name']and row[flag]:raise ValueError("private exposure")
        for relation in grid['relations']:
            values=row.get(relation)
            if type(values)is not list or not values:raise ValueError("missing relation: "+relation)
            for token in values:
                if type(token)is not str or not token.strip()or token!=token.strip():raise ValueError("invalid group")
                groups[(relation,token)].add(label)
    if observed!=sides:raise ValueError("all splits required")
    overlap={rel for (rel,_),partitions in groups.items()if len(partitions)>1}
    if overlap:raise ValueError("shared groups: "+", ".join(sorted(overlap)))
    return dict(records=len(seen),groups=len(groups),shared_groups=0)
if __name__=='__main__':print(json.dumps(validate(json.loads(Path(sys.argv[1]).read_bytes()))))
