#!/usr/bin/env python3
"""Coverage per edge type per year (2009-2026) from a packed map dir; $ for money types, tie counts otherwise."""
import sys, json, re, collections
from pathlib import Path
d = Path(sys.argv[1]); dst = Path(sys.argv[2])
src = Path("/workspace/gop-lobby-graph/full/map/v10/page_v6_live_20261207.canvas.tsx").read_text()
TY = [s.split("|") for s in re.findall(r'"([^"|]+\|\d\|[^"]*)"', src.split("const TY: string[][] = [")[1].split("].map(")[0])]
es = (d / "es.txt").read_text().split(); ixe = (d / "ixe.txt").read_text().split()
E = []
for t in es + ixe:
    a = t.split("."); E.append((int(a[2], 36), int(a[3], 36)))
PLEN = {"Q": 3, "H": 6, "Y": 12, "C": 24}
dated = {}
for tok in (d / "dt.txt").read_text().split():
    m = re.match(r"^([0-9a-z]+)(.)(.*)$", tok)
    if m: dated[int(m.group(1), 36)] = (m.group(2), m.group(3))
cov = collections.defaultdict(collections.Counter)
for i, (ty, v) in enumerate(E):
    money = TY[ty][2] == "$"
    lab = TY[ty][0]
    if i not in dated:
        cov[lab]["undated"] += v if money else 1; continue
    k, body = dated[i]
    if k == "~":
        r0, r1 = int(body[:2], 36), int(body[2:4], 36)
        for y in range(2009 + r0 // 12, 2009 + r1 // 12 + 1): cov[lab][y] += (v if money else 1) / (r1 // 12 - r0 // 12 + 1) if money else 1
        continue
    parts = [(int(p[:2], 36), int(p[2:], 36)) for p in body.split(",") if len(p) >= 3]
    L = PLEN.get(k, 1); tot = sum(x for _, x in parts) or 1
    if money:
        for mo, x in parts:
            for j in range(L):
                mm = min(215, mo + j); cov[lab][2009 + mm // 12] += x / L
    else:
        ys = {2009 + min(215, mo + j) // 12 for mo, _ in parts for j in range(L)}
        for y in ys: cov[lab][y] += 1
out = {lab: {str(k): round(v) for k, v in sorted(c.items(), key=lambda x: str(x[0]))} for lab, c in cov.items()}
dst.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
print(len(E), "edges", len(dated), "dated")
