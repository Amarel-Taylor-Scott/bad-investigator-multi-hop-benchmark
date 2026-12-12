"""Recount observed selections from the public issuer references using the standard library."""

import argparse
import csv
import hashlib
import itertools
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent


def need(value, reason):
    if not value:
        raise ValueError(reason)


def read(p):
    return json.loads(p.read_bytes())


def sha(data):
    return hashlib.sha256(data).hexdigest()


def records(path):
    with path.open(newline="", encoding="utf-8") as f:
        yield from csv.DictReader(f)


def replay(base=BASE):
    files = read(base / "manifest.json")
    need(
        set(files)
        == {
            "questions.csv",
            "observations.csv",
            "interruptions.csv",
            "setup.csv",
            "grid.json",
            "Passage_order.ipynb",
        },
        "inventory",
    )
    for name, h in files.items():
        p = base / name
        need(
            not p.is_symlink() and p.is_file() and sha(p.read_bytes()) == h,
            "digest mismatch " + name,
        )
    grid = read(base / "grid.json")
    refs = base.parent / "evidence/source_pairs.json"
    need(sha(refs.read_bytes()) == grid["source_sha256"], "issuer inventory changed")
    length = grid["id_length"]
    sources = [r for r in read(refs) if r["url"].startswith(grid["source_prefix"])]
    keys = {r["q"][:length]: r for r in sources}
    pool = {r["a"][:length]: r["a"] for r in sources}
    need(
        len(keys) == len(sources) == grid["questions"]
        and len(pool) == len({r["a"] for r in sources}),
        "identifier collision",
    )
    letters = grid["alphabet"]
    orders = ["".join(x) for x in itertools.permutations(letters)]
    need(
        len(orders) == grid["orders"]
        and len(set(letters)) == grid["passage_count"] == len(letters),
        "order grid",
    )
    items = {}
    for row in records(base / "questions.csv"):
        q = row["question"]
        ids = row["candidates"].split()
        need(q in keys and q not in items and row["topic"], "question identity")
        need(
            len(ids) == len(letters)
            and ids == sorted(set(ids))
            and set(ids) <= set(pool),
            "shortlist",
        )
        ref = keys[q]
        target = ref["a"][:length]
        items[q] = dict(
            topic=row["topic"],
            url=ref["url"],
            anchor=ref["anchor"],
            answer=target,
            ids=ids,
            available=target in ids,
            picks={},
        )
    need(items.keys() == keys.keys(), "question coverage")
    expected = {
        (name, q, o)
        for name, m in grid["models"].items()
        for q in items
        for o in (orders if m["mode"] == "all" else orders[:1])
    }
    messages = {}
    requests = {}
    for row in records(base / "observations.csv"):
        name, q, o = row["system"], row["question"], row["order"]
        need((name, q, o) in expected, "duplicate or unplanned observation")
        expected.remove((name, q, o))
        request = row["request_sha256"]
        need(
            request not in requests
            and re.fullmatch("[0-9a-f]+", request)
            and len(request) == len(sha(b"")),
            "request identity",
        )
        requests[request] = name
        msg = row["input_sha256"]
        need(messages.setdefault((q, o), msg) == msg, "different model inputs")
        pick = row["selected"]
        need(
            pick in items[q]["ids"] and sha(pick.encode()) == row["output_sha256"],
            "response identity",
        )
        items[q]["picks"].setdefault(name, {})[o] = pick
    need(
        not expected and len(set(messages.values())) == len(items) * len(orders),
        "incomplete observations",
    )
    errors = defaultdict(Counter)
    for row in records(base / "interruptions.csv"):
        name = row["system"]
        need(requests.get(row["request_sha256"]) == name, "unmatched retry")
        errors[name][row["response_code"]] += 1
    setups = list(records(base / "setup.csv"))
    for row in setups:
        need(
            row["request_sha256"] not in requests
            and row["output_sha256"] == sha(b"")
            and row["finish_reason"] == "length",
            "setup",
        )
        need(
            messages.get((row["question"], orders[0])) == row["input_sha256"],
            "setup input",
        )
    stats = {}
    for name, model in grid["models"].items():
        groups = [x["picks"][name] for x in items.values()]
        runs = sum(len(v) for v in groups)
        hits = [
            sum(p == x["answer"] for p in x["picks"][name].values())
            for x in items.values()
        ]
        offered = sum(len(x["picks"][name]) for x in items.values() if x["available"])
        fixed = sum(x["picks"][name][orders[0]] == x["answer"] for x in items.values())
        stats[name] = dict(
            name=model["name"],
            mode=model["mode"],
            matched=sum(hits),
            scheduled=runs,
            available=offered,
            fixed=fixed,
            all_orders=sum(h == len(orders) for h in hits)
            if model["mode"] == "all"
            else None,
            interruptions=dict(errors[name]),
        )
    return dict(
        version=grid["version"],
        default=next(
            q for q, x in items.items() if x["topic"] == grid["default_topic"]
        ),
        letters=letters,
        orders=orders,
        models=stats,
        questions=items,
        eligible=sum(x["available"] for x in items.values()),
        setup_calls=len(setups),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--json",
        action="store_true",
        help="Include each observed ID, position and source locator",
    )
    args = parser.parse_args()
    result = replay()
    print(
        json.dumps(
            result if args.json else result["models"],
            sort_keys=True,
            ensure_ascii=False,
        )
    )
