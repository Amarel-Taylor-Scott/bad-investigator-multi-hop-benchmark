"""All rows below are generated identifiers. No private case text is used."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from revision import cfg
from series_partition import check, grid, plan


class TestPartition(unittest.TestCase):
    def setUp(self):
        self.rows = []
        for area in plan["groups"]:
            for side in plan["partitions"]:
                for idx in range(area[side]):
                    uid = str(len(self.rows))
                    self.rows.append(
                        dict(
                            id=uid,
                            group=area["name"],
                            split=side,
                            context=plan["contexts"][idx % len(plan["contexts"])],
                            **{
                                k: False
                                for k in grid["flags"] + [plan["prior_use_flag"]]
                            },
                            **{k: [uid] for k in grid["relations"]},
                        )
                    )

    def test_plan(self):
        self.assertEqual(
            check(self.rows)["records"],
            sum(area[side] for area in plan["groups"] for side in plan["partitions"]),
        )
        self.assertEqual(
            [x["name"] for x in plan["groups"]], [x["name"] for x in cfg["cases"]]
        )
        with self.assertRaises(ValueError):
            check(self.rows[:-1])

    def test_prior_use(self):
        row = next(r for r in self.rows if r["split"] == plan["audit_name"])
        for key in grid["flags"] + [plan["prior_use_flag"]]:
            row[key] = True
            with self.assertRaises(ValueError):
                check(self.rows)
            row[key] = False
        del row[plan["prior_use_flag"]]
        with self.assertRaises(ValueError):
            check(self.rows)

    def test_interim_audit_overlap(self):
        audit = next(r for r in self.rows if r["split"] == plan["audit_name"])
        interim = next(
            r
            for r in self.rows
            if r["split"] not in (plan["audit_name"], grid["public_name"])
        )
        for relation in grid["relations"]:
            audit[relation].extend(interim[relation])
            with self.assertRaises(ValueError):
                check(self.rows)
            audit[relation].pop()
