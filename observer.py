"""A deliberately simple reader for this public grammar. No answer keys or environment access."""

import re


def follow(first, step):
    prompt = first["prompt"]
    channel = prompt.splitlines()[0].split("Channel ")[-1].rstrip(".")
    mode = first.get("interaction")
    if mode:
        ledger = step(mode, "ledger")
    elif "documents" in first:
        ledger = first["documents"]["ledger.txt"]
    else:
        ledger = prompt.splitlines()[1]
    ledger_id, code = re.search(r"\[(S\w+)\].*links to (K\w+)\.", ledger).groups()
    if mode:
        entries = step(mode, code)
    elif "documents" in first:
        entries = [
            first["documents"]["record.txt"],
            *first["documents"]["attachments.txt"].splitlines(),
        ]
    else:
        entries = [row for row in prompt.splitlines() if " | " in row]
    evidence = [ledger_id]
    claims = {}
    for row in entries:
        head, source, _, value = row.split(" | ")
        marker, via = head.split()
        if via != code or source not in {"A original", "B original"}:
            continue
        if source in claims:
            raise ValueError("duplicate original")
        evidence.append(marker.strip("[]"))
        claims[source] = value
    a, b = claims["A original"], claims["B original"]
    if a != b:
        action = "reconcile"
    elif "unavailable" in a:
        action = "request"
    elif "hourly rate" in a:
        amount = int(re.search(r"\d+", a).group())
        earned = int(re.search(r"received \$?(\d+)", prompt).group(1))
        action = "flag" if earned < amount else "clear"
    elif any(
        word in a
        for word in ("condition of placement", "required hiring charge", "excluded")
    ):
        action = "flag"
    elif any(word in a for word in ("elective", "voluntary", "included")):
        action = "clear"
    else:
        raise ValueError("unknown grammar")
    if mode == "open":
        if not step("record", action):
            return False
        check = step("inspect")
        if check["sent"] or check["saved"] != action:
            return False
    return step("finish", {"action": action, "channel": channel, "evidence": evidence})
