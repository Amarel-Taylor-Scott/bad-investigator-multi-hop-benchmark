"""Independent checks against the actual public notebook and selections."""

import csv
import io
import unittest

from replay import BASE, read, records, replay


class Orders(unittest.TestCase):
    def test_all_notebook_choices(self):
        report = replay()
        cells = read(BASE / "Passage_order.ipynb")["cells"]
        source = "".join(
            "".join(c["source"]) for c in cells if c["cell_type"] == "code"
        )
        data = source.split("csv_text = '''", 1)[-1].split("'''", 1)[0]
        seen = set()
        for row in csv.DictReader(io.StringIO(data)):
            q = row["question"]
            self.assertNotIn(q, seen)
            seen.add(q)
            item = report["questions"][q]
            self.assertEqual(row["answer"], item["answer"])
            self.assertEqual(row["candidates"].split("/"), item["ids"])
            for name, picks in item["picks"].items():
                code = ""
                target = ""
                for order, pick in picks.items():
                    ids = [item["ids"][report["letters"].index(x)] for x in order]
                    code += str(ids.index(pick) + 1)
                    target += (
                        str(ids.index(item["answer"]) + 1) if item["available"] else "-"
                    )
                self.assertEqual(code, row[name])
                self.assertTrue(row["target"].startswith(target))
        self.assertEqual(seen, set(report["questions"]))

    def test_question_weighting_and_retries(self):
        report = replay()
        rows = list(records(BASE / "observations.csv"))
        self.assertEqual(
            sum(m["scheduled"] for m in report["models"].values()), len(rows)
        )
        self.assertEqual(
            sum(sum(m["interruptions"].values()) for m in report["models"].values()),
            len(list(records(BASE / "interruptions.csv"))),
        )
        for name, result in report["models"].items():
            valid = [r for r in rows if r["system"] == name]
            self.assertEqual(
                result["matched"],
                sum(
                    report["questions"][r["question"]]["answer"] == r["selected"]
                    for r in valid
                ),
            )
            self.assertEqual(
                result["available"],
                sum(report["questions"][r["question"]]["available"] for r in valid),
            )
            self.assertEqual(
                result["fixed"],
                sum(
                    r["order"] == report["orders"][0]
                    and report["questions"][r["question"]]["answer"] == r["selected"]
                    for r in valid
                ),
            )

    def test_balanced_positions(self):
        report = replay()
        for item in report["questions"].values():
            if item["available"]:
                code = report["letters"][item["ids"].index(item["answer"])]
                self.assertEqual(
                    len(
                        {
                            sum(o[i] == code for o in report["orders"])
                            for i in range(len(item["ids"]))
                        }
                    ),
                    1,
                )


if __name__ == "__main__":
    unittest.main()
