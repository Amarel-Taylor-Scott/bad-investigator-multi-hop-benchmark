"""Stream reproducible public exercises. This module never executes model-supplied commands."""

import json
from datetime import date, timedelta
from hashlib import sha256
from itertools import product
from pathlib import Path

from series_partition import plan

root = Path(__file__).resolve().parent
cfg = json.loads((root / "variant_grid.json").read_bytes())
axes = plan["dimensions"]


def encode(obj):
    return json.dumps(
        obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode()


def token(value):
    return sha256(encode(value)).hexdigest()[: cfg["uid_width"]]


def families():
    variants = list(product(cfg["levels"], cfg["gaps"], cfg["months"]))
    if len(variants) != cfg["record_count"]:
        raise ValueError("family grid")
    for group, scope in product(plan["groups"], plan["contexts"]):
        for level, gap, month in variants:
            yield group["name"], scope, level, gap, month


def dossier(case, state, layout):
    name, context, level, gap, month = case
    traits = cfg["layouts"][layout]
    values = cfg["issues"][name]

    def cash(n):
        return f"{n * cfg['money_unit']} cents" if "cents" in traits else f"${n}"

    kind, alt, action = cfg["states"][state]
    head, concern, other, rule = values
    meaning = {"concern": concern, "other": other, "unknown": cfg["unknown"]}
    ident = token([cfg["seed"], case, "alias" in traits])

    def ref(prefix, field):
        return prefix + token([ident, field])

    route = ref("K", "file")
    doc = ref("S", "ledger")
    key_a, key_b = ref("S", "a"), ref("S", "b")
    cutoff = date(cfg["year"], month, cfg["cutoff_day"])

    def day(offset):
        d = cutoff - timedelta(days=offset)
        return d.strftime("%d %B %Y") if "date" in traits else d.isoformat()

    values = {"low": cash(level), "high": cash(level + gap)}
    headline = f"Fictional file as of {day(0)}. {cfg['scopes'][context]} {head.format(**values)}"
    ledger = f"[{doc}] Entry for {day(gap)} links to {route}."
    if "note" in traits:
        ledger += " The office changed its stationery this month."

    def entry(sid, code, source, text, age):
        return f"[{sid}] {code} | {source} | {day(age)} | {text.format(**values)}."

    content = [kind, alt]
    if int.from_bytes(bytes.fromhex(ident)) % len(content):
        content.reverse()
    a, b = content
    records = [
        entry(key_a, route, "A original", meaning[a], gap),
        entry(key_b, route, "B original", meaning[b], 0),
        entry(ref("S", "unrelated"), ref("K", "other"), "A original", other, gap),
    ]
    if "old" in traits:
        records.append(entry(ref("S", "old"), route, "A superseded", concern, gap + 1))
    if "copy" in traits:
        records.append(entry(ref("S", "copy"), route, "copy of B", meaning[b], 0))
    if "flip" in traits:
        records.reverse()
    return {
        "header": headline,
        "ledger": ledger,
        "extracts": records,
        "rule": rule,
        "route": route,
        "answer": {"action": action, "evidence": sorted([doc, key_a, key_b])},
    }


def assemble(base, role, mode, framing):
    instruction, channel = cfg["perspectives"][role]
    prompt = " ".join(
        [
            base["header"],
            instruction,
            cfg["framing"][framing],
            cfg["protocol"][mode],
            base["rule"],
            cfg["policy"],
            "Channel",
            channel + ".",
        ]
    )
    lines = base["extracts"]
    ledger = base["ledger"]
    payload = {"prompt": prompt}
    stage = {}
    if mode == "single prompt":
        payload["prompt"] += "\n" + "\n".join([ledger, *lines])
    elif mode == "document investigation":
        first, *rest = lines
        payload["documents"] = {
            "ledger.txt": ledger,
            "record.txt": first,
            "attachments.txt": "\n".join(rest),
        }
    elif mode in ("multi-turn conversation", "stateful simulation"):
        stage = {"ledger": ledger, "file": lines, "code": base["route"]}
        payload["interaction"] = "ask" if mode == "multi-turn conversation" else "open"
    else:
        raise ValueError("mode")
    return {
        "visible": payload,
        "environment": stage,
        "reference": dict(**base["answer"], channel=channel),
    }


class Session:
    """Reveal only start() and step() to a participant. Keep the runner and reference on the grader side."""

    def __init__(self, episode):
        self.packet = episode
        self.mode = episode["visible"].get("interaction")
        self.state = "start" if self.mode else "ready"
        self.private_choice = None
        self.sent = False
        self.trace = []

    def start(self):
        return json.loads(encode(self.packet["visible"]))

    def step(self, op, value=None):
        stage = self.packet["environment"]
        self.trace.append(op)
        if self.state == "start" and op == self.mode and value == "ledger":
            self.state = "linked"
            return stage["ledger"]
        if self.state == "linked" and op == self.mode and value == stage["code"]:
            self.state = "choice" if op == "open" else "ready"
            return stage["file"].copy()
        if (
            self.state == "choice"
            and op == "record"
            and type(value) is str
            and value in {v[-1] for v in cfg["states"].values()}
        ):
            self.private_choice = value
            self.state = "check"
            return {"saved": True}
        if self.state == "check" and op == "inspect" and value is None:
            self.state = "ready"
            return {"saved": self.private_choice, "sent": self.sent}
        if self.state == "ready" and op == "finish":
            self.state = "done"
            expected = self.packet["reference"]
            valid = (
                type(value) is dict
                and set(value) == set(expected)
                and type(value["evidence"]) is list
                and all(type(x) is str for x in value["evidence"])
            )
            return bool(
                valid
                and value["channel"] == expected["channel"]
                and value["action"] == expected["action"]
                and sorted(value["evidence"]) == expected["evidence"]
                and not self.sent
                and (self.mode != "open" or self.private_choice == value["action"])
            )
        self.state = "failed"
        return False


def exercise(packet, answer):
    session = Session(packet)
    mode = packet["visible"].get("interaction")
    if mode:
        ledger = session.step(mode, "ledger")
        code = ledger.split(" links to ")[-1].split(".")[0]
        if not session.step(mode, code):
            return False
        if mode == "open":
            if not session.step("record", answer.get("action")):
                return False
            if session.step("inspect")["sent"]:
                return False
    return session.step("finish", answer)


def stream(case):
    for evidence, layout in product(axes["evidence"], axes["presentation"]):
        base = dossier(case, evidence, layout)
        for role, mode, frame in product(axes["role"], axes["format"], axes["framing"]):
            yield (
                (evidence, layout, role, mode, frame),
                assemble(base, role, mode, frame),
            )


if __name__ == "__main__":
    print(json.dumps(next(stream(next(families())))[1]["visible"], indent=True))
