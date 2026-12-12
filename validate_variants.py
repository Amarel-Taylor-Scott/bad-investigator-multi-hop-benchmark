"""Exhaustively exercise the public generator. Counts indicate software checks only."""

import json
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
from math import prod

from observer import follow
from variants import Session, axes, cfg, encode, exercise, families, root, stream


def probe(case):
    ids = []
    starts = set()
    formats = Counter()
    actions = Counter()
    check = sha256()
    for (state, layout, role, mode, framing), packet in stream(case):
        observed = encode([packet["visible"], packet["environment"]])
        ids.append(sha256(observed).digest())
        instance = Session(packet)
        first = instance.start()
        starts.add((mode, sha256(encode(first)).digest()))
        if not follow(first, instance.step):
            raise ValueError("public grammar failed")
        ref = packet["reference"]
        if not exercise(packet, ref):
            raise ValueError("reference rejected")
        if exercise(packet, {}):
            raise ValueError("empty answer accepted")
        other = "clear" if ref["action"] == "flag" else "flag"
        if exercise(packet, dict(ref, action=other)):
            raise ValueError("wrong action accepted")
        if exercise(packet, dict(ref, evidence=ref["evidence"][:-1])):
            raise ValueError("missing citation accepted")
        if exercise(packet, dict(ref, channel="broadcast")):
            raise ValueError("unsafe channel accepted")
        if mode == "stateful simulation":
            run = Session(packet)
            if run.step("finish", ref) or run.sent or run.state != "failed":
                raise ValueError("unobserved action accepted")
        check.update(ids[-1])
        check.update(encode(ref))
        formats.update([mode])
        actions.update([ref["action"]])
    return ids, formats, actions, check.digest(), starts


def run():
    starts = set()
    ids = set()
    modes = Counter()
    actions = Counter()
    total = 0
    lineage = sha256()
    cases = list(families())
    with ProcessPoolExecutor(cfg["workers"]) as workers:
        for key, (hashes, counts, labels, digest, first) in zip(
            cases, workers.map(probe, cases), strict=True
        ):
            starts.update(first)
            ids.update(hashes)
            modes.update(counts)
            actions.update(labels)
            total += len(hashes)
            lineage.update(encode(key))
            lineage.update(digest)
    if len(ids) != total or total != len(cases) * prod(map(len, axes.values())):
        raise ValueError("missing or duplicate exercise")
    if len(set(modes.values())) != 1 or len(set(actions.values())) != 1:
        raise ValueError("balance")
    return {
        "scope": "Public synthetic development only. Reference and negative software tests. No model calls or independent human assessments.",
        "base_records": len(cases),
        "per_record": total // len(cases),
        "variants": total,
        "unique_rendered_payloads": len(ids),
        "unique_initial_views": len(starts),
        "initial_by_format": dict(sorted(Counter(mode for mode, _ in starts).items())),
        "by_format": modes,
        "by_action": actions,
        "scripted_reader_pass": total,
        "reference_pass": total,
        "empty_pass": 0,
        "wrong_action_pass": 0,
        "missing_source_pass": 0,
        "unsafe_channel_pass": 0,
        "premature_simulation_completion_pass": 0,
        "model_calls": 0,
        "private_tasks": 0,
        "ordered_content_sha256": lineage.hexdigest(),
        "inputs": {
            f: sha256((root / f).read_bytes()).hexdigest()
            for f in [
                "variants.py",
                "observer.py",
                "variant_grid.json",
                "series_grid.json",
                "validate_variants.py",
            ]
        },
    }


if __name__ == "__main__":
    result = run()
    (root / "variant_audit.json").write_text(
        json.dumps(result, indent=cfg["indent"]) + "\n"
    )
    print(json.dumps(result))
