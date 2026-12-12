"""Matched-set replay of measured outcomes. No API calls or new evaluation records."""

import argparse
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import secrets
from statistics import mean

import trials
from measure import cfg, require

base = Path(__file__).resolve().parent
plan = json.loads((base / "sampling_grid.json").read_bytes())


def inventory():
    observations, retries = trials.read_rounds()
    replay = trials.evaluate(observations, retries)
    require(
        replay == json.loads((base / plan["input"]).read_bytes()),
        "mismatch with reviewed release",
    )
    latest = {(r["model"], r["q"], r["trial"]): r for r in observations + retries}
    rows = []
    for ref in json.loads((base / plan["issuer"]).read_bytes()):
        if not ref["url"].startswith(cfg["sender"]):
            continue
        q = ref["q"]
        labels = {}
        for m in cfg["models"]:
            labels[m] = [
                int(latest[m, q, n].get("selected") == ref["a"][: cfg["prefix"]])
                for n in range(1, replay["rounds"] + 1)
            ]
        rows.append(dict(key=q, group=ref["a"], hits=labels))
    require(
        len(rows) == replay["questions"] == len({r["key"] for r in rows}),
        "incomplete questions",
    )
    return sorted(rows, key=lambda r: r["key"])


def choose(rows, mode, sets, questions, seed, disjoint):
    if mode == plan["default_mode"]:
        require(
            sets is None and questions is None and seed is None and not disjoint,
            "sampling options require sample mode",
        )
        return [rows]
    require(mode == plan["repeat_mode"], "unknown mode")
    require(
        type(sets) is int and sets >= 1 and type(questions) is int and questions >= 1,
        "positive sizes required",
    )
    require(
        isinstance(seed, str) and seed and seed.isascii() and seed.isalnum(),
        "supply an alphanumeric seed",
    )
    groups = defaultdict(list)
    for r in rows:
        groups[r["group"]].append(r)
    require(questions <= len(groups), "not enough distinct groups")
    require(
        not disjoint or questions * sets <= len(groups),
        "disjoint sets exceed the inventory",
    )
    batches = []
    for draw in range(sets):

        def rank(key):
            return sha256(f"{seed}|{draw}|{key}".encode()).hexdigest()

        selected = sorted(groups, key=rank)[:questions]
        batches.append([min(groups[g], key=lambda r: rank(r["key"])) for g in selected])
        if disjoint:
            for g in selected:
                del groups[g]
    return batches


def summarize(batches, runs, models):
    require(type(runs) is int and 1 <= runs <= trials.grid["rounds"], "unobserved runs")
    seen = {r["key"]: r for batch in batches for r in batch}
    unique_groups = len({r["group"] for r in seen.values()})

    def score(batch, m):
        totals = [sum(r["hits"][m][:runs]) for r in batch]
        return Fraction(sum(totals), len(totals) * runs)

    output = {}
    for model in models:
        values = [score(b, model) for b in batches]
        unique = [sum(r["hits"][model][:runs]) for r in seen.values()]
        output[model] = dict(
            equal_set_mean=str(mean(values)),
            minimum=str(min(values)),
            maximum=str(max(values)),
            by_set=list(map(str, values)),
            unique_question_mean=str(score(seen.values(), model)),
            all_correct=unique.count(runs),
            never_correct=unique.count(0),
            mixed=len(unique) - unique.count(runs) - unique.count(0),
            any_miss=len(unique) - unique.count(runs),
        )
    first, second = models
    differences = [score(b, second) - score(b, first) for b in batches]
    return dict(
        sets=len(batches),
        questions_per_set=len(batches[0]),
        runs_used=runs,
        appearances=sum(map(len, batches)),
        unique_questions=len(seen),
        unique_groups=unique_groups,
        reused_question_slots=sum(map(len, batches)) - len(seen),
        unique_observations_per_model=len(seen) * runs,
        measured=output,
        paired=dict(
            subtract=first,
            from_model=second,
            mean_difference=str(mean(differences)),
            by_set=list(map(str, differences)),
        ),
        draws=[[r["key"] for r in b] for b in batches],
    )


def report(
    mode=plan["default_mode"],
    sets=None,
    questions=None,
    runs=None,
    seed=None,
    disjoint=False,
):
    if mode == plan["repeat_mode"]:
        if sets is None:
            sets = plan["sets"]
        if questions is None:
            questions = plan["questions"]
        if seed is None:
            seed = plan["seed"]
    if runs is None:
        runs = trials.grid["rounds"]
    batches = choose(inventory(), mode, sets, questions, seed, disjoint)
    return dict(
        edition=plan["edition"],
        mode=mode,
        seed=seed,
        disjoint=disjoint,
        scope="Replay only. Overlap reuses observations. Ranges describe draws, not confidence intervals.",
        **summarize(batches, runs, cfg["models"]),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--mode",
        choices=[plan["default_mode"], plan["repeat_mode"]],
        default=plan["default_mode"],
    )
    parser.add_argument("--sets", type=int, help="number of sampled sets")
    parser.add_argument(
        "--questions", type=int, help="one question per selected answer group"
    )
    parser.add_argument("--runs", type=int, help="use the first N observed rounds")
    seeds = parser.add_mutually_exclusive_group()
    seeds.add_argument("--seed", help="replay the same draw")
    seeds.add_argument(
        "--fresh", action="store_true", help="draw a seed and print it in the report"
    )
    parser.add_argument(
        "--disjoint", action="store_true", help="no shared answer groups across sets"
    )
    options = vars(parser.parse_args())
    if options.pop("fresh"):
        options["seed"] = secrets.token_hex(plan["seed_bytes"])
    try:
        print(json.dumps(report(**options), indent=cfg["indent"]))
    except ValueError as exc:
        parser.error(str(exc))
