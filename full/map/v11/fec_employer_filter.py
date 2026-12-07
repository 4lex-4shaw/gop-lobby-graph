#!/usr/bin/env python3
"""stdin: FEC itcont lines (pre-filtered by grep). Keep rows whose EMPLOYER normalises to a map firm key
(exact, or a unique >=2-token / >=12-char prefix of exactly one firm key). Writes gz CSV (append-only per cycle)."""
import sys, csv, gzip, collections, json, datetime
from firmkeys import load_firms, norm
cyc = sys.argv[1]; out = sys.argv[2]
F = load_firms()
ok = {}
for f in F:
    k = f["key"]
    if not k: continue
    if " " not in k and len(k) < 6: continue   # short single-token keys (ASG, PACE, OGR...) are too ambiguous for employer text
    ok.setdefault(k, []).append(f)
keys = sorted(ok)
pref = collections.defaultdict(set)
for k in keys:
    t = k.split()
    for j in range(2, len(t)):
        p = " ".join(t[:j])
        if len(p) >= 12: pref[p].add(k)
st = collections.Counter()
GZ = gzip.open(out, "wt"); w = csv.writer(GZ)
w.writerow(["cycle", "firm_node", "firm_id", "firm", "match", "employer", "contributor", "cmte_id", "tp", "entity_tp", "date", "amount", "other_id", "memo_cd", "sub_id", "image_num"])
for line in sys.stdin.buffer:
    q = line.decode("latin-1").rstrip("\n").split("|")
    if len(q) < 21: st["short"] += 1; continue
    e = norm(q[11])
    if not e: continue
    m = None
    if e in ok: m = (ok[e], "exact")
    elif e in pref and len(pref[e]) == 1: m = (ok[next(iter(pref[e]))], "prefix")
    if not m: st["nomatch"] += 1; continue
    for f in m[0]:
        w.writerow([cyc, f["node"], f["id"], f["name"], m[1], q[11], q[7], q[0], q[5], q[6], q[13], q[14], q[15], q[18], q[20], q[4]])
    st[m[1]] += 1
GZ.close(); print(json.dumps(dict(cycle=cyc, at=datetime.datetime.now().astimezone().isoformat(timespec="seconds"), **st)), flush=True)
