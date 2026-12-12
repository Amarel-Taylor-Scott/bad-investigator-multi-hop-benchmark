"""Sample public panels without replacement. The same draw must be used for all systems."""

import hashlib
import hmac
from collections import defaultdict
from itertools import product
from statistics import mean

from variants import assemble, axes, cfg, dossier, encode, families, plan, token


def draw(secret, round_id, used):
    """Select one linked contrast set per fresh family in every stratum. Persist used after a release."""
    if not isinstance(secret, bytes) or not secret or not round_id:
        raise ValueError("draw credentials")

    def order(group, choices):
        return sorted(
            choices,
            key=lambda v: hmac.digest(secret, encode([round_id, group, v]), "sha256"),
        )

    groups = defaultdict(list)
    for item in families():
        if token(item) not in used:
            groups[item[0], item[1]].append(item)
    records = {}
    for topic, scope in product(plan["groups"], plan["contexts"]):
        stratum = topic["name"], scope
        if not groups[stratum]:
            raise ValueError("fresh pool exhausted")
        case = order(stratum, groups[stratum])[0]
        family = token(case)
        role, framing = [order((case, k), axes[k])[0] for k in ["role", "framing"]]
        first, *rest = axes["presentation"]
        views = [
            first,
            *order((case, "presentation"), rest)[: cfg["views_per_draw"] - 1],
        ]
        rows = []
        for condition, layout, mode in product(axes["evidence"], views, axes["format"]):
            packet = assemble(dossier(case, condition, layout), role, mode, framing)
            uid = hashlib.sha256(
                encode([round_id, packet["visible"], packet["environment"]])
            ).hexdigest()
            if uid in records:
                raise ValueError("collision")
            rows.append(
                (
                    uid,
                    {
                        "family": family,
                        "stratum": stratum,
                        "mode": mode,
                        "packet": packet,
                    },
                )
            )
        records.update(order(case, rows))
    return dict(order("interleave", list(records.items())))


def schedule(panel):
    """Create opaque IDs for fixed repeat slots. Log one outcome per scheduled slot, including failures."""
    by = {}
    for uid, q in panel.items():
        for trial in range(plan["sizing"]["repeats"]):
            slot = hashlib.sha256(encode([uid, trial])).hexdigest()
            if slot in by:
                raise ValueError("collision")
            by[slot] = (q["stratum"], q["family"], q["mode"], uid)
    return by


def evaluate(panel, attempts):
    scheduled = schedule(panel)
    if not scheduled:
        raise ValueError("empty panel")
    by = defaultdict(list)
    for slot, result in attempts:
        if slot not in scheduled or type(result) is not bool:
            raise ValueError("invalid outcome")
        by[scheduled.pop(slot)].append(result)
    if scheduled:
        raise ValueError("missing outcome")
    buckets = defaultdict(list)
    for (stratum, family, mode, uid), scores in by.items():
        buckets[stratum, family, mode].append(mean(scores))

    def summary(only):
        strata = defaultdict(list)
        for (s, f, m), values in buckets.items():
            if only is None or only == m:
                strata[s].append(mean(values))
        return mean(mean(values) for values in strata.values())

    return {
        "mean": summary(None),
        "by_format": {k: summary(k) for k in axes["format"]},
        "all_attempts_pass": sum(all(q) for q in by.values()),
        "observed": len(by),
        "families": len({f for s, f, m in buckets}),
        "attempts": sum(map(len, by.values())),
    }


def rehearse():
    """Exercise the schedule with public controls. No live responses or scores."""
    from observer import follow
    from variants import Session

    reserve = set()
    totals = {}
    history = {}
    for name in cfg["public_rounds"]:
        panel = draw(cfg["public_demo_key"].encode(), name, reserve)
        new = {v["family"] for v in panel.values()}
        if new & reserve:
            raise ValueError("reused family")
        reserve.update(new)
        results = defaultdict(list)
        seen = set()
        for slot, (*_, uid) in schedule(panel).items():
            run = Session(panel[uid]["packet"])
            results["grammar"].append((slot, follow(run.start(), run.step)))
            results["only_first_attempt"].append((slot, uid not in seen))
            seen.add(uid)
        history[name] = {key: evaluate(panel, rows) for key, rows in results.items()}
        totals.update(panel)
    return {
        "scope": "Public software controls. Repeated deterministic calls test bookkeeping only.",
        "rounds": history,
        "records": len(reserve),
        "packages": len(totals),
        "attempt_slots_per_control": len(totals) * plan["sizing"]["repeats"],
        "model_calls": 0,
        "private_families": 0,
    }


if __name__ == "__main__":
    import json

    print(json.dumps(rehearse(), indent=cfg["indent"]))
