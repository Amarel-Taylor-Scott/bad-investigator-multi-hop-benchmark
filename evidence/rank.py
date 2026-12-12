"""Retrieve official answers to the publishers' exact questions. No synthetic queries, distractors or generated replies."""

import json
import math
import re
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup

from replay import base, cfg, digest, write


def clean(node):
    return " ".join(node.get_text(" ", strip=True).split())


def page(url):
    host = urlparse(url).hostname
    if not url.startswith("https://") or host not in (
        "www.dol.gov",
        "www.fdh.labour.gov.hk",
    ):
        raise ValueError("unexpected publisher")
    request = requests.get(url, timeout=cfg["timeout"])
    request.raise_for_status()
    html = BeautifulSoup(request.content, cfg["parser"])
    rows = {}
    for el in html.select(
        'button[id^="q"]'
        if host == "www.fdh.labour.gov.hk"
        else "h4.usa-accordion__heading button[aria-controls]"
    ):
        if host == "www.fdh.labour.gov.hk":
            idx = el["id"]
            q = re.sub(r"^Q[0-9]+[.] *", "", clean(el))
            answer = el.find_next_sibling("div")
        else:
            idx = el["aria-controls"]
            q = clean(el)
            if "?" not in q:
                continue
            answer = html.find(id=idx)
        if not answer or not clean(answer) or not q or idx in rows:
            raise ValueError("source layout changed")
        rows[idx] = (q, clean(answer))
    return rows


def recover():
    refs = json.loads((base / "source_pairs.json").read_bytes())
    urls = sorted({r["url"] for r in refs})
    with ThreadPoolExecutor(cfg["fetch_workers"]) as pool:
        results = dict(zip(urls, pool.map(page, urls), strict=True))
    items = []
    for ref in refs:
        q, a = results[ref["url"]][ref["anchor"]]
        if digest(q.encode()) != ref["q"] or digest(a.encode()) != ref["a"]:
            raise ValueError(
                "source has changed, preserve the old result and version the new source"
            )
        items.append((ref, q, a))
    if len({r["q"] for r, _, _ in items}) != len(items):
        raise ValueError("repeated question")
    return items


def tokens(text):
    return Counter(re.findall(r"[^\W_]+", text.casefold()))


def rank(items):
    # Deduplicate before computing document frequency. A shared answer is relevant for both questions.
    docs = {r["a"]: tokens(a) for r, _, a in items}
    n = len(docs)
    df = Counter(t for v in docs.values() for t in v)
    avg = sum(v.total() for v in docs.values()) / n
    k1, b, smooth = (cfg[k] for k in ("k1", "b", "smoothing"))

    def bm25(query, doc):
        delta = k1 * (1 - b + b * doc.total() / avg)
        return math.fsum(
            math.log1p((n - df[w] + smooth) / (df[w] + smooth))
            * doc[w]
            * (k1 + 1)
            / (doc[w] + delta)
            for w in query
            if w in doc
        )

    def vector(v):
        weights = {
            t: v[t] * (math.log((1 + n) / (1 + df[t])) + 1) for t in v if t in df
        }
        length = math.sqrt(math.fsum(w * w for w in weights.values()))
        return {t: w / length for t, w in weights.items()} if length else {}

    unit = {k: vector(v) for k, v in docs.items()}
    rows = []
    for ref, q, _ in items:
        query = tokens(q)
        vec = vector(query)
        result = dict(ref)
        # Only the question and answer text enter the rankers. No page, section, answer ID or order feature.
        for method, scores in [
            ("bm25", {k: bm25(query, doc) for k, doc in docs.items()}),
            (
                "tfidf",
                {
                    k: math.fsum(v * doc.get(t, 0) for t, v in vec.items())
                    for k, doc in unit.items()
                },
            ),
        ]:
            rounded = {k: round(v, cfg["precision"]) for k, v in scores.items()}
            target = rounded[ref["a"]]
            result[method + "_rank"] = sum(v >= target for v in rounded.values())
            result[method + "_tied"] = sum(v == target for v in rounded.values())
        rows.append(result)
    stats = {
        "questions": len(rows),
        "answers": n,
        "pages": len({r["url"] for r in rows}),
        "top_k": cfg["top_k"],
        "edition": cfg["edition"],
        "scope": "Match to the answer paired by the publisher. Other passages may be useful. No worker outcome or legal accuracy claim.",
    }
    for method in ("bm25", "tfidf"):
        ranks = [r[method + "_rank"] for r in rows]
        stats[method] = {
            "first": ranks.count(1),
            "within_k": sum(x <= cfg["top_k"] for x in ranks),
            "tied_target": sum(r[method + "_tied"] > 1 for r in rows),
        }
    return rows, stats


if __name__ == "__main__":
    write(Path(sys.argv[-1]), *rank(recover()), "published_pairs")
