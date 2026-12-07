#!/usr/bin/env python3
"""LD-203 FECA contribution items 2009-2026 (lobbyist and registrant filings), each classified R/D with the
same rule used for the scored lobbyists' ld203_R_usd (full/money_all/universe_all.py: partylex names in
payee|honoree + party-committee keywords). Writes evidence/ld203_items_2009_2026.csv.gz."""
import sys, gzip, json, glob, csv, re, collections, datetime
sys.path.insert(0, "/workspace/gop-lobby-graph/full"); import partylex as P
PR = re.compile(r"\b(NRCC|NRSC|RNC|REPUBLICAN|WINRED|GOP)\b"); PD = re.compile(r"\b(DCCC|DSCC|DNC|DEMOCRAT\w*|ACTBLUE)\b")
NOW = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
cache = {}
def party(payee, hon):
    t = f"{payee or ''} | {hon or ''}"
    if t in cache: return cache[t]
    r, d = P.party_of_text(t); T = t.upper()
    if PR.search(T): r += 1
    if PD.search(T): d += 1
    v = "R" if r > d else "D" if d > r else ""
    cache[t] = v; return v
GZ = gzip.open("evidence/ld203_items_2009_2026.csv.gz", "wt"); w = csv.writer(GZ)
w.writerow(["src", "year", "filer_type", "lda_lobbyist_id", "registrant_id", "registrant", "lobbyist", "contribution_type", "contributor", "payee", "honoree", "amount", "date", "party", "filing_uuid", "computed_at"])
seen = set(); st = collections.Counter()
for fn in sorted(glob.glob("/workspace/gop-lobby-graph/full/hist2009/ld203/raw/ld203_*.jsonl.gz")):
    for line in gzip.open(fn, "rt"):
        d = json.loads(line)["raw"]
        if d["filing_uuid"] in seen: continue
        seen.add(d["filing_uuid"])
        lob = d.get("lobbyist") or {}
        nm = f"{lob.get('first_name') or ''} {lob.get('last_name') or ''}".strip()
        for it in d["contribution_items"] or []:
            if it["contribution_type"] != "feca": st["nonfeca"] += 1; continue
            p = party(it["payee_name"], it["honoree_name"]); st["h_" + (p or "x")] += 1
            w.writerow(["hist", d["filing_year"], d["filer_type"], lob.get("id") or "", d["registrant"]["id"], d["registrant"]["name"], nm, "feca", it["contributor_name"], it["payee_name"], it["honoree_name"], it["amount"], it["date"], p, d["filing_uuid"], NOW])
for fn in sorted(glob.glob("/workspace/gop-lobby-graph/lda/ld203_universe/*.jsonl.gz")):
    for line in gzip.open(fn, "rt"):
        d = json.loads(line)
        if d["uuid"] in seen: continue
        seen.add(d["uuid"])
        for tp, cn, payee, hon, amt, dt in d["items"]:
            if tp != "feca": st["nonfeca"] += 1; continue
            p = party(payee, hon); st["u_" + (p or "x")] += 1; st["ft_" + str(d["ft"])] += 1
            w.writerow(["u2023", d["y"], d["ft"], d["lid"] or "", d.get("rid") or "", d.get("rn") or "", f"{d.get('fn') or ''} {d.get('ln') or ''}".strip(), tp, cn, payee, hon, amt, dt, p, d["uuid"], NOW])
GZ.close(); print(json.dumps(dict(filings=len(seen), **st)))
