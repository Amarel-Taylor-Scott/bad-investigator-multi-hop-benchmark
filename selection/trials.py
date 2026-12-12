"""Replay repeated selections on previously verified requests without network access."""

from collections import Counter
from datetime import datetime
from fractions import Fraction
import json
import re
import measure as source
from measure import require

folder = source.folder
grid = json.loads((folder / "trial_grid.json").read_bytes())


def read_rounds():
    trials = []
    for n in range(1, grid["rounds"] + 1):
        rows = source.read(folder / f"round-{n}.jsonl")
        require(rows and all(r["trial"] == n for r in rows), "wrong trial file")
        trials.extend(rows)
    return trials, source.read(folder / "trial_retries.jsonl")


def evaluate(records, retries):
    originals = source.read(folder / grid["source"])
    previous = source.read(folder / "retries.jsonl")
    source.report(originals, previous)
    cutoff = max(datetime.fromisoformat(r["time"]) for r in originals + previous)
    pairs = source.sources()
    prefix = source.cfg["prefix"]
    keys = {q: a[:prefix] for q, a in pairs.items()}
    models = source.cfg["models"]
    require(
        grid["order"] in source.cfg["orders"] and grid["rounds"] > 1, "invalid plan"
    )
    planned = {
        (r["model"], r["q"]): r["request_sha256"]
        for r in originals
        if r["order"] == grid["order"]
    }
    rounds = range(1, grid["rounds"] + 1)
    expected = {(m, q, n) for m, q in planned for n in rounds}
    by = {}
    stamps = set()

    def index(row):
        required = {"model", "q", "order", "request_sha256", "trial", "time"}
        output = {"error"} if "error" in row else {"response_sha256", "selected"}
        require(set(row) == required | output, "unregistered fields")
        key = row["model"], row["q"], row["trial"]
        require(type(row["trial"]) is int and key in expected, "unplanned trial")
        require(
            row["order"] == grid["order"]
            and row["request_sha256"] == planned[row["model"], row["q"]],
            "input mismatch",
        )
        stamp = datetime.fromisoformat(row["time"])
        require(
            stamp > cutoff and (row["request_sha256"], stamp) not in stamps,
            "reused observation",
        )
        stamps.add((row["request_sha256"], stamp))
        if "error" in row:
            require(re.fullmatch("[a-zA-Z0-9]+", row["error"]), "invalid failure code")
        else:
            selection = row["selected"]
            require(
                re.fullmatch("[a-f0-9]+", row["response_sha256"])
                and len(row["response_sha256"]) == len(row["q"]),
                "invalid digest",
            )
            if selection is not None:
                require(
                    selection in keys.values()
                    and source.sha(selection.encode()) == row["response_sha256"],
                    "choice mismatch",
                )
        return key

    for r in records:
        key = index(r)
        require(key not in by, "duplicate trial")
        by[key] = r
    require(by.keys() == expected, "missing scheduled trial")
    for m, q in planned:
        times = [datetime.fromisoformat(by[m, q, n]["time"]) for n in rounds]
        require(times == sorted(times), "trial order changed")
    pending = {k for k, r in by.items() if r.get("error") == source.cfg["retry_status"]}
    for row in retries:
        k = index(row)
        require(
            k in pending
            and datetime.fromisoformat(row["time"])
            > datetime.fromisoformat(by[k]["time"]),
            "unplanned retry",
        )
        by[k] = row
        pending.remove(k)
    require(not pending, "missing planned retry")
    measured = {}
    for model in models:
        rows = [by[model, q, n] for q in pairs for n in rounds]
        hits = {
            q: [int(by[model, q, n].get("selected") == keys[q]) for n in rounds]
            for q in pairs
        }
        histogram = Counter(sum(x) for x in hits.values())
        total = sum(map(sum, hits.values()))
        unavailable = sum("error" in r for r in rows)
        invalid = sum("error" not in r and r["selected"] is None for r in rows)
        macro = sum(Fraction(sum(x), len(x)) for x in hits.values()) / len(hits)
        require(macro == Fraction(total, len(rows)), "round coverage differs")
        measured[model] = dict(
            scheduled=len(rows),
            correct=total,
            mean_per_question=str(macro),
            completed=len(rows) - unavailable,
            errors=unavailable,
            invalid=invalid,
            other_passage=len(rows) - total - unavailable - invalid,
            all_correct=histogram[len(rounds)],
            none_correct=histogram[0],
            mixed=len(hits) - histogram[0] - histogram[len(rounds)],
            questions_by_correct_runs={
                str(k): histogram[k] for k in range(len(rounds) + 1)
            },
            correct_per_round=[sum(col) for col in zip(*hits.values(), strict=True)],
        )
    return dict(
        questions=len(keys),
        passages=len(set(keys.values())),
        order=grid["order"],
        rounds=len(rounds),
        scheduled=len(expected),
        retries=len(retries),
        attempts=len(records) + len(retries),
        failures_before_retry=dict(
            Counter(r["error"] for r in records if "error" in r)
        ),
        measured=measured,
    )


if __name__ == "__main__":
    print(json.dumps(evaluate(*read_rounds()), indent=source.cfg["indent"]))
