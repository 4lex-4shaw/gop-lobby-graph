#!/usr/bin/env python3
"""Full LD-2 lobbyist roster 2009-2026 for every LDA registrant behind a map firm node: every lobbyist listed on
any of the firm's LD-2 quarterly reports (hist2009/ld2/raw 2009-2022 + lda/ld2_universe 2023-2026)."""
import gzip, json, glob, csv, collections, datetime
from nodemap import firm_rids
NOW = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
FR = firm_rids(); want = set().union(*FR.values())
R = collections.defaultdict(lambda: [set(), collections.Counter()])  # (rid,lid,year) -> filings
names = {}; seen = set(); st = collections.Counter()
for fn in sorted(glob.glob("/workspace/gop-lobby-graph/full/hist2009/ld2/raw/ld2_*.jsonl.gz")):
    for line in gzip.open(fn, "rt"):
        d = json.loads(line)["raw"]
        u = d["filing_uuid"]
        if u in seen: continue
        seen.add(u); rid = str(d["registrant"]["id"])
        if rid not in want: continue
        st["hist_filings"] += 1
        for a in d.get("lobbying_activities") or []:
            for l in a.get("lobbyists") or []:
                lb = l.get("lobbyist") or {}
                if not lb.get("id"): continue
                k = (rid, str(lb["id"]), d["filing_year"]); R[k][0].add(u)
                names[str(lb["id"])] = f"{lb.get('first_name') or ''} {lb.get('last_name') or ''}".strip().upper()
for fn in sorted(glob.glob("/workspace/gop-lobby-graph/lda/ld2_universe/ld2_*.jsonl.gz")):
    for line in gzip.open(fn, "rt"):
        d = json.loads(line)
        if d["uuid"] in seen: continue
        seen.add(d["uuid"]); rid = str(d["rid"])
        if rid not in want: continue
        st["u_filings"] += 1
        for a in d["acts"]:
            for lid, fi, la, cp in a["lob"]:
                k = (rid, str(lid), d["y"]); R[k][0].add(d["uuid"]); names[str(lid)] = f"{fi or ''} {la or ''}".strip().upper()
with gzip.open("evidence/firm_roster_full_2009_2026.csv.gz", "wt") as f:
    w = csv.writer(f); w.writerow(["registrant_id", "lda_lobbyist_id", "lobbyist", "year", "n_filings", "computed_at"])
    for (rid, lid, y), v in sorted(R.items()): w.writerow([rid, lid, names.get(lid, ""), y, len(v[0]), NOW])
print(json.dumps(dict(rows=len(R), lobbyists=len({k[1] for k in R}), rids=len({k[0] for k in R}), want=len(want), **st)))
