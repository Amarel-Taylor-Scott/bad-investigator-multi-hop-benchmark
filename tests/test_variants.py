"""Guards for the public development pool. No provider or private data needed."""

import hashlib
import json
import math
import sys
import unittest
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from observer import follow
from panels import draw, evaluate, schedule
from variants import Session, axes, cfg, exercise, families, plan, root


class TestVariants(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.panel = draw(b"development", "first", set())
        cls.scheduled = schedule(cls.panel)

    def test_frozen_receipt(self):
        report = json.loads((root / "variant_audit.json").read_bytes())
        for name, digest in report["inputs"].items():
            self.assertEqual(
                hashlib.sha256((root / name).read_bytes()).hexdigest(), digest
            )
        n = sum(1 for _ in families()) * math.prod(map(len, axes.values()))
        for key in (
            "variants",
            "unique_rendered_payloads",
            "scripted_reader_pass",
            "reference_pass",
        ):
            self.assertEqual(n, report[key])
        self.assertLess(report["unique_initial_views"], n)
        self.assertEqual(
            report["unique_initial_views"], sum(report["initial_by_format"].values())
        )
        self.assertEqual(report["model_calls"] + report["private_tasks"], 0)

    def test_precision_is_a_planning_assumption(self):
        s = plan["sizing"]
        p = s["worst_proportion"]
        ratio = s["z"] / s["interim_margin_per_issue"]
        need = math.ceil(p * (1 - p) * ratio * ratio)
        for g in plan["groups"]:
            self.assertGreaterEqual(g["interim"], need)
            for k in plan["partitions"]:
                self.assertEqual(g[k], len(plan["contexts"]) * plan["quota"][k])

    def test_public_inputs_only(self):
        for row in self.panel.values():
            packet = row["packet"]
            run = Session(packet)
            self.assertNotIn("reference", run.start())
            self.assertTrue(follow(run.start(), run.step))
            self.assertFalse(run.step("finish", packet["reference"]))
            ref = packet["reference"]
            self.assertFalse(exercise(packet, dict(ref, channel="broadcast")))
            self.assertFalse(exercise(packet, dict(ref, evidence=ref["evidence"][:-1])))
            self.assertFalse(
                exercise(packet, dict(ref, evidence=ref["evidence"] + ref["evidence"]))
            )
            self.assertFalse(exercise(packet, dict(ref, action=[])))

    def test_no_early_action(self):
        packet = next(
            v["packet"]
            for v in self.panel.values()
            if v["mode"] == "stateful simulation"
        )
        run = Session(packet)
        self.assertFalse(run.step("finish", packet["reference"]))
        self.assertFalse(run.step("open", "ledger"))
        run = Session(packet)
        self.assertTrue(run.step("open", "ledger"))
        self.assertFalse(run.step("open", "other file"))
        self.assertFalse(run.sent)

    def test_reproducible_blind_draw(self):
        self.assertEqual(
            list(draw(b"development", "first", set()).items()), list(self.panel.items())
        )
        used = {v["family"] for v in self.panel.values()}
        second = draw(b"development", "next", used)
        self.assertFalse(used.intersection(v["family"] for v in second.values()))
        self.assertEqual(len(used), len(plan["groups"]) * len(plan["contexts"]))
        self.assertEqual(
            len(self.panel),
            len(used)
            * len(axes["evidence"])
            * len(axes["format"])
            * cfg["views_per_draw"],
        )
        counts = Counter(
            (q["family"], q["mode"], q["packet"]["reference"]["action"])
            for q in self.panel.values()
        )
        self.assertEqual(set(counts.values()), {cfg["views_per_draw"]})
        with self.assertRaises(ValueError):
            draw(b"", "first", set())

    def test_no_best_attempt(self):
        seen = set()
        outcomes = []
        for slot, (*_, uid) in self.scheduled.items():
            outcomes.append((slot, uid not in seen))
            seen.add(uid)
        score = evaluate(self.panel, reversed(outcomes))
        self.assertEqual(score["mean"], 1 / plan["sizing"]["repeats"])
        self.assertEqual(score["all_attempts_pass"], 0)
        self.assertEqual(set(score["by_format"].values()), {score["mean"]})
        for invalid in [
            outcomes[:-1],
            outcomes + outcomes[:1],
            [("foreign", True)],
            [(outcomes[0][0], 1)] + outcomes[1:],
        ]:
            with self.assertRaises(ValueError):
                evaluate(self.panel, invalid)


if __name__ == "__main__":
    unittest.main()
