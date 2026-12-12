"""Replay two candidate orders on unchanged public agency questions. Exports identifiers only."""

from pathlib import Path
import os, json, sys, hashlib, time
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor
from urllib.request import Request, urlopen
from collections import Counter

folder = Path(__file__).resolve().parent
sys.path.insert(0, str(folder.parent / "evidence"))
from verify import verify, require

cfg = json.loads((folder / "grid.json").read_bytes())
sha = lambda data: hashlib.sha256(data).hexdigest()


def sources():
    verify()
    refs = json.loads((folder.parent / "evidence/source_pairs.json").read_bytes())
    require(
        cfg["sender"] == "https://www.dol.gov/general/migrantworker/", "source drift"
    )
    refs = [r for r in refs if r["url"].startswith(cfg["sender"])]
    return {r["q"]: r["a"] for r in refs}


def jobs():
    from rank import recover

    pairs = sources()
    subset = [(r, q, a) for r, q, a in recover() if r["q"] in pairs]
    docs = {r["a"][: cfg["prefix"]]: a for r, q, a in subset}
    require(len(docs) == len(set(pairs.values())), "ambiguous identifier")
    for model in cfg["models"]:
        for r, q, a in subset:
            for order in cfg["orders"]:
                ids = sorted(docs, reverse=order == "descending")
                text = cfg["format"] + "\n".join(f"{k} {docs[k]}" for k in ids)
                data = dict(
                    messages=[
                        dict(role="system", content=text),
                        dict(role="user", content=q),
                    ],
                    temperature=cfg["temperature"],
                    max_tokens=cfg["max_tokens"],
                )
                body = json.dumps(data, sort_keys=True).encode()
                row = dict(
                    model=model,
                    order=order,
                    q=r["q"],
                    request_sha256=sha(model.encode() + body),
                )
                yield row, body, docs


def call(job):
    row, body, docs = job
    account = os.environ["CF_ACCOUNT_ID"]
    model = row["model"]
    require(
        account.isalnum()
        and cfg["api"] == "https://api.cloudflare.com/client/v4/accounts"
        and model.startswith("@cf/")
        and ".." not in model,
        "unregistered provider",
    )
    req = Request(
        cfg["api"] + "/" + account + "/ai/run/" + model,
        data=body,
        headers={
            "Authorization": "Bearer " + os.environ["CF_INFERENCE_TOKEN"],
            "Content-Type": "application/json",
        },
    )
    row["time"] = datetime.now(timezone.utc).isoformat()
    try:
        with urlopen(req, timeout=cfg["timeout"]) as response:
            r = json.load(response)["result"]
        text = r.get("response") or (r.get("choices") or [{}])[0].get(
            "message", {}
        ).get("content")
        if not isinstance(text, str):
            raise ValueError("absent")
        row["response_sha256"] = sha(text.encode())
        row["selected"] = text.strip() if text.strip() in docs else None
    except Exception as exc:
        row["error"] = str(getattr(exc, "code", type(exc).__name__))
    return row


def evaluate(records):
    pairs = sources()
    require(cfg["orders"] == ["ascending", "descending"], "unknown order")
    allowed = {a[: cfg["prefix"]] for a in pairs.values()}
    require(len(allowed) == len(set(pairs.values())), "hash collision")
    by = {(r["model"], r["order"], r["q"]): r for r in records}
    require(
        set(by)
        == {(m, o, q) for m in cfg["models"] for o in cfg["orders"] for q in pairs}
        and len(records) == len(by),
        "incomplete or duplicate results",
    )
    require(
        len({r["request_sha256"] for r in records}) == len(records),
        "duplicate requests",
    )
    result = {}
    for m in cfg["models"]:
        counts = Counter()
        for q, key in pairs.items():
            selected = []
            for o in cfg["orders"]:
                r = by[m, o, q]
                s = r.get("selected")
                require(s is None or s in allowed, "unexpected output")
                if "error" in r:
                    counts["errors"] += 1
                elif s is None:
                    counts["invalid"] += 1
                elif s == key[: cfg["prefix"]]:
                    counts[o] += 1
                else:
                    counts["other_passage"] += 1
                selected.append(s)
            counts["both"] += int(all(s == key[: cfg["prefix"]] for s in selected))
            counts["changed_valid_choice"] += int(
                None not in selected and len(set(selected)) > 1
            )
        result[m] = {
            k: counts[k]
            for k in cfg["orders"]
            + ["both", "changed_valid_choice", "other_passage", "invalid", "errors"]
        }
    return dict(
        questions=len(pairs),
        passages=len(allowed),
        requests=len(records),
        measured=result,
    )


def combine(original, retries):
    evaluate(original)
    pending = {
        r["request_sha256"]: r
        for r in original
        if r.get("error") == cfg["retry_status"]
    }
    require(
        len(retries) == len(pending) == len({r["request_sha256"] for r in retries}),
        "retry count",
    )
    by = {}
    for r in retries:
        digest = r["request_sha256"]
        first = pending[digest]
        require(
            all(r[k] == first[k] for k in ("model", "q", "order"))
            and r["time"] > first["time"],
            "not a retry",
        )
        by[digest] = r
    return [by.get(r["request_sha256"], r) for r in original]


def report(rows, again):
    final = combine(rows, again)
    for r in rows + again:
        allowed = {"model", "q", "order", "time", "request_sha256"} | (
            {"error"} if "error" in r else {"selected", "response_sha256"}
        )
        require(set(r) == allowed, "unexpected record")
        if r.get("selected"):
            require(
                sha(r["selected"].encode()) == r["response_sha256"], "response digest"
            )
    return dict(
        first=evaluate(rows),
        retries=len(again),
        attempts=len(rows) + len(again),
        after_retry=evaluate(final),
    )


def read(p):
    return [json.loads(x) for x in p.read_text().splitlines()]


if __name__ == "__main__":
    path = folder / "observations.jsonl"
    retry = folder / "retries.jsonl"
    if "--live" in sys.argv:
        plan = list(jobs())
        with path.open("x") as log, ThreadPoolExecutor(cfg["workers"]) as pool:
            for row in pool.map(call, plan):
                print(json.dumps(row), file=log, flush=True)
    rows = read(path)
    if "--check-inputs" in sys.argv or "--retry" in sys.argv:
        plan = list(jobs())
        for (req, _, _), row in zip(plan, rows, strict=True):
            require(all(row[k] == v for k, v in req.items()), "request drift")
        if "--retry" in sys.argv:
            last = max(datetime.fromisoformat(x["time"]).timestamp() for x in rows)
            time.sleep(max(0, last + cfg["retry_after_seconds"] - time.time()))
            with retry.open("x") as log:
                for job, r in zip(plan, rows, strict=True):
                    if r.get("error") == cfg["retry_status"]:
                        print(json.dumps(call(job)), file=log, flush=True)
                        time.sleep(cfg["retry_spacing_seconds"])
    print(
        json.dumps(
            report(rows, read(retry)) if retry.exists() else evaluate(rows),
            indent=cfg["indent"],
        )
    )
