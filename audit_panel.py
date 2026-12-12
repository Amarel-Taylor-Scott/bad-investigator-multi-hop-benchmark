"""Recount the Kaggle grade table and verify its digest. Only print aggregate counts."""

import csv
import json
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path


def recount(source):
    archive = json.loads(Path(__file__).with_name("archive_counts.json").read_bytes())
    if (
        sha256(source.read_bytes()).hexdigest()
        != archive["checksums"]["panel_grades.csv"]
    ):
        raise ValueError("The grade table differs from the audited edition")
    keys = set()
    cells, judges, arms = Counter(), Counter(), Counter()
    with source.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            cell = (row["model"], row["arm"], row["prompt_id"])
            key = (*cell, row["judge"])
            if not all(key) or key in keys:
                raise ValueError("duplicate or missing field")
            keys.add(key)
            judges[row["judge"]] += 1
            arms[row["arm"]] += 1
            cells[cell] += 1
    result = {
        "grade_rows": len(keys),
        "response_cells": len(cells),
        "subjects": len({model for model, _, _ in cells}),
        "prompt_ids": len({uid for _, _, uid in cells}),
        "judges": dict(judges),
        "arms": dict(arms),
        "judges_per_cell": {str(n): k for n, k in Counter(cells.values()).items()},
    }
    if any(archive["panel"][k] != v for k, v in result.items()):
        raise ValueError("counts differ")
    return result


if __name__ == "__main__":
    print(json.dumps(recount(Path(sys.argv[1]))))
