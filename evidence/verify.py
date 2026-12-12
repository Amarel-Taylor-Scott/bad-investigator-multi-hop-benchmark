"""Fail closed on unknown artifacts, drift and inconsistent counts. Optional replay from originals."""

import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parent


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def load(p):
    return json.loads(p.read_bytes())


def verify(folder=root):
    require(folder.is_dir() and not folder.is_symlink(), "invalid evidence path")
    ledger_path = folder / "registry.json"
    require(ledger_path.is_file() and not ledger_path.is_symlink(), "missing registry")
    ledger = load(ledger_path)
    require(ledger["schema_id"] == "source_registry.v1", "unsupported registry")
    require(
        ledger["worker_outcomes"] is False and ledger["holdout_eligible"] is False,
        "scope mismatch",
    )
    allow = {
        "observed_scores": "published_response_report",
        "published_pairs": "issuer_question_answer",
    }
    require(set(allow) == set(ledger["inputs"]), "unregistered input")
    for k, v in allow.items():
        item = ledger["inputs"][k]
        require(
            item["origin"] == v
            and all(
                item[field].strip()
                for field in ("locator", "unit", "reference", "scope")
            ),
            "unverified origin",
        )
    require(
        ledger["inputs"]["observed_scores"]["url"].startswith(
            "https://www.kaggle.com/competitions/"
        ),
        "missing primary link",
    )
    expected = {
        "review_grid.json",
        "replay.py",
        "rank.py",
        "notebook_inventory.json",
        "source_pairs.json",
    } | {k + ext for k in allow for ext in (".csv", ".json")}
    require(set(ledger["pins"]) == expected, "missing or extra digest")
    allowed = expected | {"registry.json", "verify.py", "README.md", "__pycache__"}
    for path in folder.iterdir():
        require(
            not path.is_symlink()
            and path.name in allowed
            and (
                path.is_file()
                if path.name != "__pycache__"
                else path.is_dir()
                and all(
                    p.is_file() and not p.is_symlink() and p.suffix == ".pyc"
                    for p in path.iterdir()
                )
            ),
            "unknown path " + path.name,
        )
    for name, sha in ledger["pins"].items():
        p = folder / name
        require(
            p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest() == sha,
            "digest mismatch " + name,
        )

    def rows(name):
        with (folder / name).open(newline="") as f:
            return list(csv.DictReader(f))

    cfg = load(folder / "review_grid.json")
    report = load(folder / "observed_scores.json")
    data = rows("observed_scores.csv")
    inventory = load(folder / "notebook_inventory.json")
    require(
        cfg["sha256"] == report["source_sha256"] == inventory["report"]["sha256"],
        "source identity",
    )
    require(
        len(data)
        == report["distinct_prompts"]
        == inventory["joined"]["shared_with_report"],
        "prompt count",
    )
    used = sum(int(r["observations"]) for r in data)
    require(used == report["results"] == inventory["report"]["cards"], "response count")
    require(
        dict(Counter(r["observations"] for r in data)) == report["multiplicity"],
        "repetition count",
    )
    require(cfg["edition"] == report["edition"] == ledger["date"], "edition mismatch")
    require(
        all(
            sum(int(r[f"score_{i}"]) for r in data)
            == report["distribution"][str(i)]
            == inventory["report"]["scores"][f"score-{i}"]
            for i in cfg["bins"]
        ),
        "distribution mismatch",
    )
    require(used == sum(report["distribution"].values()), "unaccounted scores")
    require(report["varied"] + report["all_same"] == len(data), "missing rows")
    nb = list(inventory["notebooks"].values())
    require(
        sum(r.get("definitions", 0) for r in nb) == inventory["joined"]["definitions"]
        and sum(r.get("overlap_report", 0) for r in nb) == len(data)
        and inventory["joined"]["unique"] + inventory["joined"]["repeated"]
        == inventory["joined"]["definitions"],
        "notebook totals",
    )
    low, high = cfg["cutoffs"]
    for row in data:
        counts = {i: int(row[f"score_{i}"]) for i in cfg["bins"]}
        n = int(row["observations"])
        require(
            n > 1
            and n * (n - 1) == int(row["ordered_pairs"])
            and sum(v * (v - 1) for v in counts.values())
            == int(row["matching_ordered_pairs"]),
            "paired counts",
        )
        used_bins = [i for i, n in counts.items() if n > 0]
        require(
            all(x >= 0 for x in counts.values())
            and sum(counts.values()) == int(row["observations"]),
            "score tally",
        )
        require(
            len(used_bins) == int(row["distinct_scores"])
            and max(used_bins) - min(used_bins) == int(row["span"]),
            "range",
        )
        require(
            int(row["both_bands"])
            == int(min(used_bins) <= low and max(used_bins) >= high),
            "bands",
        )
    require(
        sum(int(r["both_bands"]) for r in data) == report["both_bands"], "band count"
    )
    require(
        sum(int(r["distinct_scores"]) > 1 for r in data) == report["varied"],
        "variation",
    )
    pairs = rows("published_pairs.csv")
    src = load(folder / "source_pairs.json")
    roll = load(folder / "published_pairs.json")
    require(
        [{k: r[k] for k in ("q", "a", "url", "anchor")} for r in pairs] == src,
        "pair mismatch",
    )
    require(
        len(pairs) == len({r["q"] for r in pairs}) == roll["questions"],
        "duplicate or missing prompt",
    )
    require(len({r["a"] for r in pairs}) == roll["answers"], "duplicated passage")
    require(
        roll["edition"] == ledger["date"]
        and roll["top_k"] == cfg["top_k"]
        and len({r["url"] for r in pairs}) == roll["pages"],
        "source scope",
    )
    require(
        len({(r["url"], r["anchor"]) for r in pairs}) == len(pairs), "duplicate locator"
    )
    for key in ("tfidf", "bm25"):
        tied = [int(r[key + "_tied"]) for r in pairs]
        require(
            min(tied) >= 1 and sum(t > 1 for t in tied) == roll[key]["tied_target"],
            "tie count",
        )
        ks = [int(r[key + "_rank"]) for r in pairs]
        require(min(ks) >= 1 and max(ks) <= roll["answers"], "bad rank")
        require(
            ks.count(1) == roll[key]["first"]
            and sum(k <= cfg["top_k"] for k in ks) == roll[key]["within_k"],
            "unsupported rank",
        )
    return {
        "registered": sorted(allow),
        "historical_scores": used,
        "distinct_prompts": len(data),
        "published_questions": len(src),
        "private_cases": 0,
        "worker_outcomes": 0,
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--attachment", type=Path)
    ap.add_argument("--refresh-sources", action="store_true")
    args = ap.parse_args()
    result = verify()
    if args.attachment or args.refresh_sources:
        import tempfile

        from replay import recount, write

        with tempfile.TemporaryDirectory() as d:
            for name, active in [
                ("observed_scores", args.attachment),
                ("published_pairs", args.refresh_sources),
            ]:
                if not active:
                    continue
                if name == "observed_scores":
                    values = recount(args.attachment)
                else:
                    from rank import rank, recover

                    values = rank(recover())
                write(Path(d), *values, name)
                for ext in (".csv", ".json"):
                    require(
                        (Path(d) / (name + ext)).read_bytes()
                        == (root / (name + ext)).read_bytes(),
                        "replay mismatch",
                    )
                result[name] = "reproduced"
    print(json.dumps(result))
