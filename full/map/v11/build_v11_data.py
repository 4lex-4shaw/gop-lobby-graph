#!/usr/bin/env python3
"""v11 data: v10/out + evidence-based party lean (evidence/lean_*.csv from build_lean.py).
Append-only: reads v10/out, writes v11/out. Edges/dates are copied unchanged.
- p field of rows: lobbyists added in v6 (top-300 default R / default U) -> own-giving lean; firms (R),
  committees (C), super PACs (S), nonprofits/527s (N), clients (K), bundlers (B), caucuses (U) -> evidence lean.
- Escapes '|' inside names (v10 had 'Lucas | Compton', which split into an extra field and put ' Compton' in the lean slot).
- Nodes whose bubble changes (R / D / middle) get a new deterministic spot in the new bubble; lay class+lean updated.
- lev.txt: one evidence line per re-derived node, shown in the details panel."""
import csv, json, math, shutil, collections, datetime
from pathlib import Path
HERE = Path(__file__).parent; V10 = HERE.parent / "v10" / "out"; OUT = HERE / "out"; EV = HERE / "evidence"
OUT.mkdir(exist_ok=True)
NOW = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
ids = json.loads((V10 / "ids.json").read_text()); rows = (V10 / "rows.txt").read_text().splitlines(); lay = (V10 / "lay.txt").read_text().split()
assert len(ids) == len(rows) == len(lay)
B36 = "0123456789abcdefghijklmnopqrstuvwxyz"
def b36(n):
    n = int(n)
    if n <= 0: return "0"
    s = ""
    while n: s = B36[n % 36] + s; n //= 36
    return s
F = []; fixed = []
for n, r in enumerate(rows):
    a = r.split("|")
    if len(a) > 8:
        extra = len(a) - 8
        a = [a[0], " / ".join(x.strip() for x in a[1:2 + extra])] + a[2 + extra:]
        fixed.append(dict(node=n, id=ids[n], before=r, after="|".join(a)))
    F.append(a)
def usdk(v):
    v = float(v)
    return f"${v / 1e6:.2f}M" if v >= 1e6 else f"${v / 1e3:.1f}K" if v >= 1e3 else f"${v:.0f}"
def pct(s): return f"{float(s) * 100:.0f}%" if s not in ("", None) else "n/a"
SRC = {"C": "committee→candidate gifts (FEC 2010–26)", "I": "IEs by candidate party (FEC 2010–26)", "T": "transfers to party-filed committees (FEC 2023–26)", "8": "IRS 8872 spending (2023–26)",
       "9": "990 Schedule C", "S": "gifts to super PACs that lean R or D on their own IEs", "P": "connected PAC", "B": "Form 3L bundling by member party", "F": "FEC-filed party", "M": "members"}
new_p = {}; lev = {}; why = {}
# lobbyists (Bug 2): only the v6-added ones (default R / default U); original scored lobbyists keep the scored rule
L = list(csv.DictReader(open(EV / "lean_lobbyists_v11.csv")))
for r in L:
    n = int(r["node"])
    lev[n] = f"Own giving R {usdk(r['R_usd'])} / D {usdk(r['D_usd'])} (R share {pct(r['r_share'])}); LD-203 partisan {usdk(r['ld203_partisan_usd'])}, FEC partisan {usdk(r['fec_partisan_usd'])}" + (" — under $2,000 partisan, so no lean" if r["evidence_lean"] == "U" else "")
    if r["origin"] != "original_scored": new_p[n] = r["evidence_lean"]; why[n] = r["origin"]
for r in csv.DictReader(open(EV / "lean_firms_v11.csv")):
    n = int(r["node"]); new_p[n] = r["lean"]; why[n] = "firm"
    lev[n] = (f"R {usdk(r['R_usd'])} / D {usdk(r['D_usd'])}: dollar R share {pct(r['dollar_r_share'])}, giver R share {pct(r['giver_r_share'])}, blended {pct(r['r_share'])}. "
              f"{r['roster_lobbyists']} lobbyist{'' if r['roster_lobbyists'] == '1' else 's'} on its LD-2s 2009–26 ({r['lobbyists_lean_R']} R, {r['lobbyists_lean_D']} D, {r['lobbyists_lean_M']} mixed, {r['lobbyists_no_lean']} no lean by own giving): R {usdk(r['lobbyists_R_usd'])} / D {usdk(r['lobbyists_D_usd'])}; "
              f"firm PAC R {usdk(r['pac_R_usd'])} / D {usdk(r['pac_D_usd'])}; employees ({r['employee_givers']} giver{'' if r['employee_givers'] == '1' else 's'}, FEC employer) R {usdk(r['employees_R_usd'])} / D {usdk(r['employees_D_usd'])}; {r['distinct_givers']} partisan givers."
              + (" Below the $25,000 / 5-giver minimum, so Unknown." if r["lean"] == "U" and int(r["partisan_usd"] or 0) > 0 else " No partisan giving found, so Unknown." if r["lean"] == "U" else ""))
for r in csv.DictReader(open(EV / "lean_orgs_v11.csv")):
    n = int(r["node"]); new_p[n] = r["lean"]; why[n] = "org"
    src = ", ".join(SRC.get(c, c) for c in r["sources"])
    if r["sources"] == "F": lev[n] = r["note"]
    elif r["kind"] == "U": lev[n] = r["note"]
    elif float(r["R_usd"]) + float(r["D_usd"]) > 0: lev[n] = f"R {usdk(r['R_usd'])} / D {usdk(r['D_usd'])} (R share {pct(r['r_share'])}) from {src}" + (f"; {r['note']}" if r["note"] else "")
    elif r["kind"] != "K": lev[n] = "No partisan evidence found" + (f" ({r['note']})" if r["note"] and r["note"] != "no partisan evidence" else "")
# layout
BUB = {"D": (240, 350, 197, 276), "R": (760, 350, 200, 280), "X": (500, 350, 55, 300)}
pos = []
for t in lay:
    a = t.split("."); pos.append([int(a[0], 36) / 2, int(a[1], 36) / 2, a[2], a[3]])
grid = collections.defaultdict(list)
def gk(x, y): return (int(x // 8), int(y // 8))
for n, p in enumerate(pos): grid[gk(p[0], p[1])].append(n)
def free(x, y, md):
    cx, cy = gk(x, y)
    for i in range(cx - 1, cx + 2):
        for j in range(cy - 1, cy + 2):
            for m in grid.get((i, j), ()):
                if (pos[m][0] - x) ** 2 + (pos[m][1] - y) ** 2 < md * md: return False
    return True
cnt = collections.Counter(); moved = collections.Counter(); changed = collections.Counter(); share = {}
for fn in ("lean_firms_v11.csv", "lean_orgs_v11.csv", "lean_lobbyists_v11.csv"):
    for r in csv.DictReader(open(EV / fn)):
        if r.get("r_share") not in ("", None): share[int(r["node"])] = float(r["r_share"])
def bucket(p): return "R" if p == "R" else "D" if p == "D" else "X"
for n in sorted(new_p):
    old = F[n][2]; nw = new_p[n]
    if old != nw: changed[(F[n][0], old, nw)] += 1
    F[n][2] = nw
    cls = {"R": "r", "D": "d"}.get(nw, "x")
    ln = share.get(n)
    tok_cls = cls + (b36(round(ln * 100)) if ln is not None else "")
    oldcls = pos[n][3][0]
    if oldcls != cls:
        cx, cy, rx, ry = BUB[bucket(nw)]; k = cnt[cls]; placed = False
        for tries in range(400):
            i = k + tries * 7
            ang = (i * 2.39996) % (2 * math.pi); rad = 0.2 + 0.75 * math.sqrt(((i * 0.618034) % 1))
            x = cx + rx * rad * math.cos(ang); y = cy + ry * rad * math.sin(ang)
            if free(x, y, 4.5): placed = True; break
        cnt[cls] += 1; grid[gk(x, y)].append(n); pos[n][0], pos[n][1] = x, y; moved[(F[n][0], oldcls, cls)] += 1
        if len(F[n]) > 5 and F[n][4]: F[n][4], F[n][5] = b36(round(x)), b36(round(y))
    pos[n][3] = tok_cls
lay2 = [f"{b36(round(p[0] * 2))}.{b36(round(p[1] * 2))}.{p[2]}.{p[3]}" for p in pos]
rows2 = ["|".join(a) for a in F]
assert all(len(r.split("|")) == 8 for r in rows2)
(OUT / "rows.txt").write_text("\n".join(rows2) + "\n"); (OUT / "lay.txt").write_text(" ".join(lay2))
for f in ("es.txt", "ixe.txt", "dt.txt"): shutil.copy(V10 / f, OUT / f)
(OUT / "ids.json").write_text(json.dumps(ids))
(OUT / "lev.txt").write_text("\n".join(f"{b36(n)}|{lev[n].replace('|', '/')}" for n in sorted(lev)) + "\n")
json.dump(dict(computed_at=NOW, row_fixes=fixed, changed={f"{k[0]}:{k[1]}->{k[2]}": v for k, v in sorted(changed.items())}, moved={f"{k[0]}:{k[1]}->{k[2]}": v for k, v in sorted(moved.items())}, lev_lines=len(lev)),
          open(OUT / "build_v11_stats.json", "w"), indent=1)
print(json.dumps(dict(fixed=len(fixed), lev=len(lev), moved=sum(moved.values()), changed=sum(changed.values())), indent=0))
