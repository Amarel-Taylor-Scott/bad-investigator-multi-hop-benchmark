"""Check that new records match a three-way plan. Read only an explicit local manifest."""

import json
import sys
from collections import Counter
from pathlib import Path

from partition import grid, validate

plan = json.loads((Path(__file__).parent / "series_grid.json").read_bytes())


def check(rows):
    result = validate(rows, plan["partitions"])
    expected = {
        (group["name"], context, side): plan["quota"][side]
        for group in plan["groups"]
        for context in plan["contexts"]
        for side in plan["partitions"]
    }
    families = set()
    counts = Counter()
    for row in rows:
        side = row[grid["partition_field"]]
        used = row.get(plan["prior_use_flag"])
        if type(used) is not bool or (side == plan["audit_name"] and used):
            raise ValueError("unknown or reused audit material")
        identity = row["case_family"]
        if len(identity) != 1 or identity[0] in families:
            raise ValueError("count one record per source family")
        families.add(identity[0])
        counts[row.get(plan["group_field"]), row.get(plan["context_field"]), side] += 1
    if counts != expected:
        raise ValueError("unexpected allocation")
    return dict(**result, matched_plan=True)


if __name__ == "__main__":
    print(json.dumps(check(json.loads(Path(sys.argv[1]).read_bytes()))))
