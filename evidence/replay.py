"""Recount the original attachment offline. Never execute markup or output a prompt or response."""

import csv
import hashlib
import json
import re
import sys
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

from bs4 import BeautifulSoup

base = Path(__file__).resolve().parent
cfg = json.loads((base / "review_grid.json").read_bytes())


def digest(x):
    return hashlib.sha256(x).hexdigest()


def canonical(node):
    return digest(" ".join(node.get_text().split()).encode())


def recount(path):
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as z:
            raw = z.read(cfg["attachment"])
    else:
        raw = path.read_bytes()
    if digest(raw) != cfg["sha256"]:
        raise ValueError("Use the documented edition of the source report")
    html = BeautifulSoup(raw, cfg["parser"])
    records = defaultdict(list)
    replies = defaultdict(set)
    pairs_by_text = defaultdict(set)
    for card in html.select(".result-card"):
        key = canonical(card.select_one(".prompt-box .searchable"))
        response = canonical(card.select_one(".response-display"))
        if digest(b"") in (key, response):
            raise ValueError("empty record")
        (rating,) = [
            int(v.removeprefix("score-"))
            for v in card.select_one(".score-badge")["class"]
            if re.fullmatch("score-[0-9]+", v)
        ]
        if rating not in cfg["bins"]:
            raise ValueError("out of range")
        records[key].append(rating)
        replies[response].add(rating)
        pairs_by_text[key, response].add(rating)
    if not records:
        raise ValueError("empty source")
    low, high = cfg["cutoffs"]
    rows = []
    for values in records.values():
        counts = Counter(values)
        pairs = len(values) * (len(values) - 1)
        agree = sum(n * (n - 1) for n in counts.values())
        rows.append(
            {
                "observations": len(values),
                **{f"score_{i}": counts[i] for i in cfg["bins"]},
                "distinct_scores": len(counts),
                "span": max(values) - min(values),
                "both_bands": int(min(values) <= low and max(values) >= high),
                "matching_ordered_pairs": agree,
                "ordered_pairs": pairs,
            }
        )
    rows.sort(key=lambda row: tuple(row.values()))
    distribution = {i: sum(row[f"score_{i}"] for row in rows) for i in cfg["bins"]}
    summary = {
        "distinct_pairs": len(pairs_by_text),
        "identical_pairs_with_different_scores": sum(
            len(x) > 1 for x in pairs_by_text.values()
        ),
        "edition": cfg["edition"],
        "source_sha256": cfg["sha256"],
        "distinct_prompts": len(records),
        "distinct_replies": len(replies),
        "reply_texts_with_different_scores": sum(
            len(values) > 1 for values in replies.values()
        ),
        "results": sum(distribution.values()),
        "distribution": distribution,
        "multiplicity": dict(Counter(map(len, records.values()))),
        "varied": sum(r["span"] > 0 for r in rows),
        "both_bands": sum(r["both_bands"] for r in rows),
        "all_same": sum(r["span"] == 0 for r in rows),
        "scope": "Observed score variation can include response differences and grading effects. No independent safety labels.",
    }
    return rows, summary


def write(folder, rows, summary, stem):
    folder.mkdir(exist_ok=True, parents=True)
    with (folder / f"{stem}.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    (folder / f"{stem}.json").write_text(
        json.dumps(summary, indent=cfg["indent"]) + "\n"
    )
    print(json.dumps(summary))


if __name__ == "__main__":
    path, out = sys.argv[1:]
    write(Path(out), *recount(Path(path)), "observed_scores")
