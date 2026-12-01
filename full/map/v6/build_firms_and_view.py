#!/usr/bin/env python3
"""Append lobbying-firm entities and a Group-by-firm view to the v5.1 Page."""
from __future__ import annotations
import csv, json, os, re, math, collections, datetime
from pathlib import Path

REPO = Path("/workspace/gop-lobby-graph")
V5 = Path("/workspace/mapbuild/v5")
OUT = REPO / "full/map/v6"
SRC = V5 / "v5.tsx"
NMON = 216
TY_FIRMLOB, TY_FIRMCLI, TY_FIRMPAC = 49, 50, 51
BUB = {"D": (240, 350, 197, 276), "R": (760, 350, 200, 280), "X": (500, 350, 55, 300)}

def b36(n: int) -> str:
    n = int(round(n)); s = ""; n = max(0, n)
    if n == 0:
        return "0"
    while n:
        s = "0123456789abcdefghijklmnopqrstuvwxyz"[n % 36] + s
        n //= 36
    return s

def m36(m: int) -> str:
    return b36(m).zfill(2)

def norm(s: str) -> str:
    s = re.sub(r"[^A-Z0-9 ]", " ", (s or "").upper())
    s = re.sub(r"\b(LLP|LLC|INC|INCORPORATED|LTD|PC|PA|PLLC|LP|CO|COMPANY|CORP|CORPORATION|THE|AND|&)\b", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def tcase(s: str) -> str:
    small = {"llc", "llp", "lp", "pa", "pc", "pllc", "ltd"}
    parts = []
    for w in (s or "").split():
        parts.append(w.upper() if w.lower().strip(",") in small else (w[:1].upper() + w[1:].lower() if w.isupper() or w.islower() else w))
    return " ".join(parts)

def q_to_month(year: int, q: int) -> int:
    return max(0, min(NMON - 1, (int(year) - 2009) * 12 + (int(q) - 1) * 3))

def title_person(s: str) -> str:
    return " ".join(w[:1].upper() + w[1:].lower() for w in (s or "").split())

# ---------- load current page data ----------
text = SRC.read_text()
assert "Spent or gave" in text and "const RSA" in text

def bt(name: str) -> str:
    m = re.search(rf"const {name} = `([\s\S]*?)`;", text)
    assert m, name
    return m.group(1)

rows = "\n".join(bt(n) for n in ("RSA", "RSB", "RSC", "RSD")).strip("\n").split("\n")
rows = [r for r in rows if r.strip()]

def array_join_const(name: str) -> str:
    # const NAME = [ ... ].join(" ");
    m = re.search(rf'const {name} = \[([\s\S]*?)\]\.join\(" "\);', text)
    if m:
        parts = re.findall(r'"([^"]*)"', m.group(1))
        return " ".join(parts)
    # const NAME = "....";
    m = re.search(rf'const {name} = "([^"]*)";', text)
    assert m, name
    return m.group(1)

es_a = " ".join(array_join_const(f"EA{i}") for i in range(5))
es_b = " ".join(array_join_const(f"EB{i}") for i in range(5))
es = (es_a + " " + es_b).strip()
ixe = " ".join(array_join_const(f"IXE{i}") for i in range(3)).strip()
lay = re.search(r'const LAY = "([^"]*)";', text)
assert lay
lay_toks = lay.group(1).split()
dt = " ".join(re.search(rf'const DT{i} = "([^"]*)";', text).group(1) for i in range(4))
dt_toks = [t for t in dt.split(" ") if t]

def parse_edge(tok: str):
    a = tok.split(".")
    return {"s": int(a[0], 36), "t": int(a[1], 36), "ty": int(a[2], 36), "v": int(a[3], 36), "c": int(a[4]) if len(a) > 4 else 0, "tok": tok}

edges = [parse_edge(t) for t in es.split() if t]
xedges = [parse_edge(t) for t in ixe.split() if t]
n_e, n_x, n_n = len(edges), len(xedges), len(rows)
print("loaded nodes", n_n, "E", n_e, "X", n_x, "lay", len(lay_toks), "dt", len(dt_toks))
assert len(lay_toks) == n_n

ids_path = REPO / "full/map/v5/ids.json"
IDS = json.loads(ids_path.read_text())
if isinstance(IDS, dict) and "ids" in IDS:
    IDS = IDS["ids"]
assert len(IDS) == n_n

# ---------- sources ----------
firms = list(csv.DictReader(open(REPO / "full/ld2/firm_income_2023_26.csv")))
for r in firms:
    r["income_total"] = float(r["income_total"] or 0)
    r["n_clients"] = int(r["n_clients"] or 0)
    r["nid"] = str(r["registrant_id"])
    r["nname"] = norm(r["registrant"])
    r["in_house"] = (r.get("is_in_house") or "") == "yes" or (r.get("filer_kind") or "") == "in_house"

fara = list(csv.DictReader(open(REPO / "full/fara/fara_registrants.csv")))
fara_prin = list(csv.DictReader(open(REPO / "full/fara/edges_principal_registrant.csv")))
fara_by_lda = collections.defaultdict(list)
fara_by_norm = collections.defaultdict(list)
for r in fara:
    for lid in (r.get("lda_registrant_ids") or "").split("|"):
        if lid.strip():
            fara_by_lda[lid.strip()].append(r)
    fara_by_norm[norm(r["registrant"])].append(r)

top300 = list(csv.DictReader(open(REPO / "full/selected_top300_by_lda_id.csv")))
top_by_id = {r["lda_lobbyist_id"]: r for r in top300}

roster = list(csv.DictReader(open(OUT / "firm_roster_dated.csv")))
clients_q = []  # lazy later

# existing nodes
idx_of_id = {IDS[i]: i for i in range(n_n)}
R_by_fara = {}
R_by_norm = {}
L_by_lid = {}
K_by_norm = {}
F_by_norm = {}
drawn_L_firms = []
for i, r in enumerate(rows):
    a = r.split("|")
    k, name = a[0], a[1]
    ident = IDS[i]
    if k == "R":
        m = re.search(r"R(\d+)", ident)
        if m:
            R_by_fara[m.group(1)] = i
        R_by_norm[norm(name)] = i
    elif k == "L":
        m = re.search(r"L(\d+)", ident)
        if m:
            L_by_lid[m.group(1)] = i
        drawn_L_firms.append((i, a[3], a[2], a[4] != ""))
    elif k == "K":
        K_by_norm[norm(name)] = i
    elif k == "F":
        F_by_norm[norm(name)] = i

def find_firm_row(nname: str, lda_id: str):
    if lda_id in fara_by_lda:
        for fr in fara_by_lda[lda_id]:
            if fr["registration_number"] in R_by_fara:
                return R_by_fara[fr["registration_number"]]
    if nname in R_by_norm:
        return R_by_norm[nname]
    # relaxed: startswith / contained token overlap
    for nn, i in R_by_norm.items():
        if nn and nname and (nn in nname or nname in nn):
            return i
    return None

# ---------- choose firms ----------
# merge lda firm -> existing R or new
firm_rec = {}  # lda_id -> dict
for r in firms:
    if r["in_house"]:
        continue
    firm_rec[r["nid"]] = r

# draw set
draw_ids = set()
index_ids = set()
# Visual draw: $25M+, Ballard, firms of already-drawn lobbyists. Index: $5M+.
for r in firm_rec.values():
    if r["income_total"] >= 25_000_000 or r["registrant"].upper() == "BALLARD PARTNERS":
        draw_ids.add(r["nid"])
    elif r["income_total"] >= 5_000_000:
        index_ids.add(r["nid"])
for i, firm, lean, drawn in drawn_L_firms:
    if not drawn:
        continue
    nn = norm(firm)
    for r in firm_rec.values():
        if r["nname"] == nn or (nn and r["nname"] and (nn in r["nname"] or r["nname"] in nn)):
            if r["income_total"] >= 25_000_000:
                draw_ids.add(r["nid"])
            else:
                index_ids.add(r["nid"])
# existing R: if we can link an lda firm, include as draw (already drawn)
for r in firm_rec.values():
    if find_firm_row(r["nname"], r["nid"]) is not None:
        draw_ids.add(r["nid"])
        index_ids.discard(r["nid"])
# FARA-active with lda link, at least index
for fr in fara:
    if (fr.get("active_2023_plus") or "").lower() == "true":
        for lid in (fr.get("lda_registrant_ids") or "").split("|"):
            lid = lid.strip()
            if lid and lid in firm_rec and lid not in draw_ids:
                index_ids.add(lid)

# firms of lobbyists we will add (top300 missing / Ballard roster) — handled after L selection, may promote

print("firm draw", len(draw_ids), "index", len(index_ids))

# ---------- lobbyists to add ----------
# Ballard roster + missing top300
ballard_rid = "401104288"
add_L = {}  # lid -> {name, firm_rid, lean, draw, attrib, nfil}

def consider_lobbyist(lid, name, firm_rid, nfil, attrib=0, force_draw=False):
    if lid in L_by_lid:
        return
    if lid in add_L:
        # keep higher filings
        if nfil <= add_L[lid]["nfil"]:
            return
    lean = "R" if lid in top_by_id else "U"
    if lid in top_by_id:
        name = title_person(top_by_id[lid]["name"])
        attrib = float(top_by_id[lid].get("attrib_income_2023_26") or attrib or 0)
    draw = force_draw or attrib >= 8_000_000
    # Ballard: draw Brian and other top-300 / high-volume principals; index the rest of the roster
    if firm_rid == ballard_rid and (lid in top_by_id and attrib >= 4_000_000 or lid == "65360"):
        draw = True
    add_L[lid] = dict(name=title_person(name) or f"Lobbyist {lid}", firm_rid=firm_rid, lean=lean, draw=draw, attrib=attrib, nfil=nfil)

# all dated roster at chosen firms
roster_by_firm = collections.defaultdict(list)
for r in roster:
    roster_by_firm[r["registrant_id"]].append(r)

for r in roster:
    if r["registrant_id"] in draw_ids or r["registrant_id"] == ballard_rid:
        attrib = float(top_by_id[r["lda_lobbyist_id"]].get("attrib_income_2023_26") or 0) if r["lda_lobbyist_id"] in top_by_id else 0
        # add if top300 or Ballard roster or high filings at drawn firm
        nfil=int(r["n_filings"] or 0)
        # Ballard: entire roster. Other drawn firms: top principals only (top300 or very high filings).
        if r["registrant_id"] == ballard_rid or r["lda_lobbyist_id"] in top_by_id or attrib >= 2_000_000:
            consider_lobbyist(r["lda_lobbyist_id"], r["lobbyist"], r["registrant_id"], nfil, attrib)
        elif nfil >= 400 and attrib >= 1_000_000:
            consider_lobbyist(r["lda_lobbyist_id"], r["lobbyist"], r["registrant_id"], nfil, attrib)

# missing top300 at any known firm
for r in top300:
    lid = r["lda_lobbyist_id"]
    if lid in L_by_lid or lid in add_L:
        continue
    attrib = float(r.get("attrib_income_2023_26") or 0)
    # find firm rid by name
    nn = norm(r.get("main_registrant") or "")
    frid = None
    for f in firm_rec.values():
        if f["nname"] == nn:
            frid = f["nid"]
            break
    if attrib >= 2_000_000:
        consider_lobbyist(lid, r["name"], frid or "", int(float(r.get("n_filings_2023_26") or 0)), attrib, force_draw=attrib >= 5_000_000)
        if frid and frid in firm_rec and frid not in draw_ids:
            if firm_rec[frid]["income_total"] >= 5_000_000:
                index_ids.add(frid)
            elif attrib >= 5_000_000:
                draw_ids.add(frid)

print("new L", len(add_L), "drawn", sum(1 for v in add_L.values() if v["draw"]))

# promote a firm into the index (or draw if already large) when we add a principal
for v in add_L.values():
    if v["firm_rid"] and v["firm_rid"] in firm_rec and v["firm_rid"] not in draw_ids:
        index_ids.add(v["firm_rid"])

print("firm draw after L", len(draw_ids), "index", len(index_ids))

# ---------- clients to add (top of drawn firms) ----------
# stream firm_client_quarter into per-firm totals
fc_tot = collections.defaultdict(lambda: collections.defaultdict(float))  # rid -> cid -> inc
fc_name = {}
fc_year = collections.defaultdict(lambda: collections.defaultdict(lambda: collections.defaultdict(float)))  # rid,cid,year,q
with open(OUT / "firm_client_quarter.csv", newline="") as f:
    for r in csv.DictReader(f):
        rid = r["registrant_id"]
        if rid not in draw_ids and rid not in index_ids:
            continue
        inc = float(r["income"] or 0)
        cid = r["client_id"]
        fc_tot[rid][cid] += inc
        fc_name[(rid, cid)] = r["client"]
        fc_year[rid][cid][(int(r["year"]), r["quarter"])] += inc

add_K = {}  # cid -> {name, draw:False}
# for each drawn firm, take top 15 clients or >= $250k
for rid in list(draw_ids):
    items = sorted(fc_tot[rid].items(), key=lambda x: -x[1])
    cap = 20 if rid == ballard_rid else (5 if rid in draw_ids else 0)
    floor = 200_000 if rid == ballard_rid else 500_000
    for rank, (cid, inc) in enumerate(items):
        if rank >= cap or (inc < floor and rank >= (5 if rid == ballard_rid else 3)):
            continue
        nm = fc_name.get((rid, cid), cid)
        if norm(nm) in K_by_norm:
            continue
        if cid not in add_K:
            add_K[cid] = dict(name=tcase(nm), draw=False)

print("new K (clients)", len(add_K))

# ---------- FARA principals to add ----------
add_F = {}  # key norm -> {name, country, fara_regs}
# map fara number -> lda firm
fara_num_to_lda = {}
for fr in fara:
    for lid in (fr.get("lda_registrant_ids") or "").split("|"):
        if lid.strip():
            fara_num_to_lda[fr["registration_number"]] = lid.strip()

# principals for our firms
prin_for_firm = collections.defaultdict(list)  # lda_id or fara -> list
for r in fara_prin:
    num = r["registration_number"]
    lda = fara_num_to_lda.get(num)
    if not lda and norm(r["registrant"]) in {firm_rec[i]["nname"] for i in list(draw_ids)+list(index_ids) if i in firm_rec}:
        # name match
        nn = norm(r["registrant"])
        for i, fr in firm_rec.items():
            if fr["nname"] == nn:
                lda = i
                break
    if not lda:
        # existing R fara numbers
        if num in R_by_fara:
            lda = "R" + num
        else:
            continue
    if lda not in draw_ids and lda not in index_ids and not str(lda).startswith("R"):
        continue
    prin_for_firm[lda].append(r)

# Principals to add as nodes: all of Ballard's; for other firms, those already on the map plus up to 6 active
draw_lda = set(draw_ids)
for lda, plist in prin_for_firm.items():
    is_bal = (lda == ballard_rid)
    if not is_bal and lda not in draw_lda and not str(lda).startswith("R"):
        # still record existing-F links in edges; only add new F nodes for drawn firms + Ballard
        pass
    kept=0
    for r in plist:
        nn = norm(r["foreign_principal"])
        if nn in F_by_norm:
            continue
        active = (r.get("active_2023_plus") or "").lower()=="true" or not r.get("fp_termination_date")
        allow = is_bal or (lda in draw_lda and active and kept < 4)
        if allow and nn not in add_F:
            add_F[nn] = dict(name=r["foreign_principal"], country=r.get("country") or "", draw=False)
            if not is_bal:
                kept += 1
print("new F", len(add_F))

# ---------- assign node indices ----------
new_rows = []
new_ids = []
new_lay = []
# helpers for layout
existing_xy = []
for i, tok in enumerate(lay_toks):
    a = tok.split(".")
    existing_xy.append((int(a[0], 36) / 2, int(a[1], 36) / 2))

def collide(x, y, min_d=16):
    for px, py in existing_xy[-400:]:  # recent + all is slow; check last added + a sample
        if (x - px) ** 2 + (y - py) ** 2 < min_d * min_d:
            return True
    for px, py in existing_xy[::8]:
        if (x - px) ** 2 + (y - py) ** 2 < min_d * min_d:
            return True
    return False

def place_in_bubble(lean, i, mon, cls, drawn=True):
    cx, cy, rx, ry = BUB["R" if lean == "R" else "D" if lean == "D" else "X"]
    # golden angle
    for k in range(80):
        ang = (i * 2.39996 + k * 0.4) % (2 * math.pi)
        rad = 0.25 + 0.7 * ((i + k * 3) % 10) / 10
        x = cx + rx * rad * math.cos(ang)
        y = cy + ry * rad * math.sin(ang)
        if not collide(x, y):
            break
    existing_xy.append((x, y))
    if not drawn:
        # still store LAY, row x/y empty
        lay = f"{b36(int(round(x * 2)))}.{b36(int(round(y * 2)))}.{b36(max(0, int(mon / 100)))}.{cls}"
        return "", "", lay
    lay = f"{b36(int(round(x * 2)))}.{b36(int(round(y * 2)))}.{b36(max(0, int(mon / 100)))}.{cls}"
    return b36(int(round(x))), b36(int(round(y))), lay  # row x,y are unscaled? NODES parse x as parseInt(a[4],36) then LAY overwrites with /2
    # Looking at NODES: x: parseInt(a[4],36) then LAY sets n.x = parseInt(a[0],36)/2
    # So row x,y are unused after LAY. v5 still filled them. I'll fill with pre-halve or same as current drawn L.
    # Existing drawn L row x is e.g. '5s' and LAY starts with different numbers. LAY wins. I'll put the unhalved? 
    # Tola: row 5s,ca  -> parseInt 5s=208, ca=370. LAY overwrites. I'll put int(x), int(y) without *2 in the row (pre-LAY fallback).

# Actually I'll store row x,y as b36(int(x)), b36(int(y)) for drawn (same order of magnitude as existing ~200-800).

def lay_tok(x, y, mon, cls):
    return f"{b36(int(round(x * 2)))}.{b36(int(round(y * 2)))}.{b36(max(0, int(mon / 100)))}.{cls}"

def place_firm_drawn(i, mon):
    # ring around (620, 300)
    cx, cy = 620, 305
    for k in range(80):
        ang = (i * 2.39996 + k * 0.35) % (2 * math.pi)
        rad = 70 + (i % 7) * 18 + k * 3
        x = cx + rad * math.cos(ang)
        y = cy + rad * 0.65 * math.sin(ang)
        if not collide(x, y, 18):
            break
    existing_xy.append((x, y))
    return x, y, lay_tok(x, y, mon, "x")

# map lda_id -> node index (existing or new)
firm_index = {}  # lda_id -> node i

# First, link existing R
for rid, r in firm_rec.items():
    if rid not in draw_ids and rid not in index_ids:
        continue
    ev = find_firm_row(r["nname"], rid)
    if ev is not None:
        firm_index[rid] = ev

# New R nodes
new_R_meta = []  # list of (rid, i, draw)
r_i_draw = 0
for rid in sorted(draw_ids | index_ids, key=lambda x: -(firm_rec[x]["income_total"] if x in firm_rec else 0)):
    if rid in firm_index:
        continue
    r = firm_rec[rid]
    draw = rid in draw_ids
    inc = r["income_total"]
    name = tcase(r["registrant"])
    # id: prefer FARA
    fara_n = None
    if rid in fara_by_lda:
        # prefer active, then highest number (newer)
        cands = fara_by_lda[rid]
        act = [c for c in cands if (c.get("active_2023_plus") or "").lower() == "true"]
        pick = act[0] if act else cands[0]
        fara_n = pick["registration_number"]
    ident = f"R{fara_n}" if fara_n else f"R{rid}"
    if ident in idx_of_id:
        firm_index[rid] = idx_of_id[ident]
        continue
    sub = "Lobbying firm or registrant" if fara_n else "Lobbying firm"
    sc = min(99, int(10 * math.log10(inc + 1)))
    mets = ".".join(b36(x) for x in (int(inc / 1000), int(r["n_clients"]), 0, 1 if fara_n else 0))
    if draw:
        x, y, ltok = place_firm_drawn(r_i_draw, inc)
        r_i_draw += 1
        rx, ry = b36(int(round(x))), b36(int(round(y)))
        sc36 = b36(sc)
        row = f"R|{name}|U|{sub}|{rx}|{ry}|{sc36}|{mets}"
    else:
        x, y = 500 + (len(new_rows) % 13) * 8, 40 + (len(new_rows) % 9) * 6
        existing_xy.append((x, y))
        ltok = lay_tok(x, y, inc, "x")
        sc36 = b36(sc)
        row = f"R|{name}|U|{sub}|||{sc36}|{mets}"
    i = n_n + len(new_rows)
    new_rows.append(row)
    new_ids.append(ident)
    new_lay.append(ltok)
    firm_index[rid] = i
    idx_of_id[ident] = i
    new_R_meta.append((rid, i, draw))

# Update metrics on EXISTING R that we linked (do not change name/position)
# We'll rewrite those row strings' metrics and sub later.

# New L
new_L_meta = []
l_i_d = {"R": 0, "D": 0, "U": 0, "M": 0}
for lid, v in sorted(add_L.items(), key=lambda kv: -kv[1]["attrib"]):
    ident = f"L{lid}"
    if ident in idx_of_id:
        L_by_lid[lid] = idx_of_id[ident]
        continue
    firm_name = tcase(firm_rec[v["firm_rid"]]["registrant"]) if v["firm_rid"] in firm_rec else ""
    mon = v["attrib"] or v["nfil"] * 1000
    sc = min(99, int(10 * math.log10((v["attrib"] or 1) + 1)))
    mets = ".".join(b36(int(x)) for x in (0, 0, 0, 0, 0, int((v["attrib"] or 0) / 1000)))
    lean = v["lean"]
    if v["draw"]:
        l_i_d[lean] = l_i_d.get(lean, 0) + 1
        cx, cy, rx, ry = BUB["R" if lean == "R" else "D" if lean == "D" else "X"]
        idxp = l_i_d[lean]
        for k in range(80):
            ang = (idxp * 2.39996 + k * 0.4) % (2 * math.pi)
            rad = 0.35 + 0.6 * ((idxp + k) % 9) / 9
            x = cx + rx * rad * math.cos(ang)
            y = cy + ry * rad * math.sin(ang)
            if not collide(x, y, 14):
                break
        existing_xy.append((x, y))
        ltok = lay_tok(x, y, mon, ("r" if lean == "R" else "d" if lean == "D" else "x") + "2s")
        row = f"L|{v['name']}|{lean}|{firm_name}|{b36(int(round(x)))}|{b36(int(round(y)))}|{b36(sc)}|{mets}"
    else:
        x, y = 500, 350
        ltok = lay_tok(x, y, mon, "x")
        row = f"L|{v['name']}|{lean}|{firm_name}|||{b36(sc)}|{mets}"
    i = n_n + len(new_rows)
    new_rows.append(row)
    new_ids.append(ident)
    new_lay.append(ltok)
    L_by_lid[lid] = i
    idx_of_id[ident] = i
    new_L_meta.append((lid, i, v["draw"]))

# New K
for cid, v in list(add_K.items()):
    ident = f"K{cid}"
    if ident in idx_of_id or norm(v["name"]) in K_by_norm:
        if norm(v["name"]) in K_by_norm:
            add_K[cid]["idx"] = K_by_norm[norm(v["name"])]
        else:
            add_K[cid]["idx"] = idx_of_id[ident]
        continue
    x, y = 480, 120
    ltok = lay_tok(x, y, 0, "x")
    row = f"K|{v['name']}|U|Client||||0"
    i = n_n + len(new_rows)
    new_rows.append(row)
    new_ids.append(ident)
    new_lay.append(ltok)
    K_by_norm[norm(v["name"])] = i
    add_K[cid]["idx"] = i
    idx_of_id[ident] = i

# New F
for nn, v in list(add_F.items()):
    ident = "F" + v["name"][:48]
    if nn in F_by_norm:
        add_F[nn]["idx"] = F_by_norm[nn]
        continue
    # unique ident
    base = ident
    k = 2
    while ident in idx_of_id:
        ident = base[:44] + f"~{k}"
        k += 1
    x, y = 520, 100
    ltok = lay_tok(x, y, 0, "x")
    row = f"F|{v['name'][:70]}|U|{v['country']}||||0"
    i = n_n + len(new_rows)
    new_rows.append(row)
    new_ids.append(ident)
    new_lay.append(ltok)
    F_by_norm[nn] = i
    add_F[nn]["idx"] = i
    idx_of_id[ident] = i

print("new rows", len(new_rows), "total", n_n + len(new_rows))

# ---------- edges + dates ----------
new_E = []  # (s,t,ty,v,c, dates list of (month, val) or span (r0,r1))
new_X = []

def add_edge(s, t, ty, v, c, dates, drawn_both):
    rec = dict(s=s, t=t, ty=ty, v=int(round(v)), c=c, dates=dates)
    if drawn_both:
        new_E.append(rec)
    else:
        new_X.append(rec)

def is_drawn_row(i):
    if i < n_n:
        a = rows[i].split("|")
        return len(a) > 4 and a[4] != ""
    a = new_rows[i - n_n].split("|")
    return len(a) > 4 and a[4] != ""

# typ 49 lobbyist at firm, dated
n49 = 0
for r in roster:
    rid, lid = r["registrant_id"], r["lda_lobbyist_id"]
    if rid not in firm_index or lid not in L_by_lid:
        continue
    fi, li = firm_index[rid], L_by_lid[lid]
    r0 = q_to_month(r["first_year"], r["first_q"])
    r1 = q_to_month(r["last_year"], r["last_q"])
    # span encoding ~
    add_edge(fi, li, TY_FIRMLOB, max(1, int(r["n_filings"])), 0, ("~", r0, r1), is_drawn_row(fi) and is_drawn_row(li))
    n49 += 1
print("firm-lobbyist edges", n49)

# typ 50 firm -> client quarterly
n50 = 0
QMAP = {"Q1": 1, "Q2": 2, "Q3": 3, "Q4": 4}
for rid in draw_ids:
    if rid not in firm_index:
        continue
    fi = firm_index[rid]
    items = sorted(fc_tot[rid].items(), key=lambda x: -x[1])
    cap = 20 if rid == ballard_rid else (5 if rid in draw_ids else 0)
    floor = 200_000 if rid == ballard_rid else 500_000
    for rank, (cid, inc) in enumerate(items):
        if rank >= cap or (inc < floor and rank >= (5 if rid == ballard_rid else 3)):
            continue
        nm = fc_name.get((rid, cid), "")
        ti = None
        if cid in add_K and "idx" in add_K[cid]:
            ti = add_K[cid]["idx"]
        elif norm(nm) in K_by_norm:
            ti = K_by_norm[norm(nm)]
        if ti is None:
            continue
        months = []
        for (y, q), amt in sorted(fc_year[rid][cid].items()):
            if amt <= 0:
                continue
            mo = q_to_month(y, QMAP.get(q, 1))
            months.append((mo, int(round(amt))))
        add_edge(fi, ti, TY_FIRMCLI, int(round(inc)), 0, ("Q", months), is_drawn_row(fi) and is_drawn_row(ti))
        n50 += 1
print("firm-client edges", n50)

# typ 17 fprincipal: F -> R (existing type)
n17 = 0
for lda, plist in prin_for_firm.items():
    fi = None
    if lda in firm_index:
        fi = firm_index[lda]
    elif str(lda).startswith("R") and lda[1:] in R_by_fara:
        fi = R_by_fara[lda[1:]]
    if fi is None:
        continue
    seen = set()
    for r in plist:
        nn = norm(r["foreign_principal"])
        ti = F_by_norm.get(nn)
        if ti is None or (fi, ti) in seen:
            continue
        seen.add((fi, ti))
        # date span from registration if present
        dates = None
        fd = (r.get("fp_registration_date") or "")[:10]
        td = (r.get("fp_termination_date") or "")[:10]
        if fd and len(fd) >= 7:
            y, m = int(fd[:4]), int(fd[5:7])
            r0 = max(0, (y - 2009) * 12 + m - 1)
            if td and len(td) >= 7:
                y2, m2 = int(td[:4]), int(td[5:7])
                r1 = max(r0, (y2 - 2009) * 12 + m2 - 1)
            else:
                r1 = NMON - 1
            r0 = min(r0, NMON - 1); r1 = min(r1, NMON - 1)
            dates = ("~", r0, r1)
        add_edge(ti, fi, 17, 1, 0, dates, is_drawn_row(fi) and is_drawn_row(ti))
        n17 += 1
print("fara principal edges", n17)

# No connected PAC found for Ballard Partners; skip typ 51 unless we have a clear match later.

# ---------- encode edges + dates (shift old X dates) ----------
def enc_edge(e):
    s = f"{b36(e['s'])}.{b36(e['t'])}.{b36(e['ty'])}.{b36(e['v'])}"
    if e["c"]:
        s += f".{e['c']}"
    return s

def enc_date(idx, dates):
    if not dates:
        return None
    if dates[0] == "~":
        return b36(idx) + "~" + m36(dates[1]) + m36(dates[2])
    # ('Q' or 'D' or monthly), list of (month, val)
    kind = dates[0] if isinstance(dates[0], str) else "D"
    pairs = dates[1] if kind in ("Q", "D", "Y", "H", "C") else dates
    if not pairs:
        return None
    # monthly kind D is one month; Q is quarter
    k = kind if kind in "QHYCD" else "D"
    body = ",".join(m36(m) + b36(v) for m, v in pairs if v > 0)
    if not body:
        return None
    return b36(idx) + k + body

# old date index shift: X dates start at n_e; new E inserted at n_e; shift X by len(new_E)
def parse_dt_idx(tok):
    m = re.match(r"^([0-9a-z]+)(.)(.*)$", tok)
    return int(m.group(1), 36) if m else None

new_dt = []
for tok in dt_toks:
    i = parse_dt_idx(tok)
    if i is None:
        continue
    if i >= n_e:
        # old X edge
        new_i = i + len(new_E)
        m = re.match(r"^([0-9a-z]+)(.*)$", tok)
        new_dt.append(b36(new_i) + m.group(2))
    else:
        new_dt.append(tok)

for j, e in enumerate(new_E):
    d = enc_date(n_e + j, e["dates"])
    if d:
        new_dt.append(d)
for j, e in enumerate(new_X):
    d = enc_date(n_e + len(new_E) + n_x + j, e["dates"])
    if d:
        new_dt.append(d)

new_es = " ".join(enc_edge(e) for e in new_E)
new_ixe = " ".join(enc_edge(e) for e in new_X)

# ---------- update existing R rows' sub/metrics where linked ----------
def update_existing_R():
    global rows
    out = rows[:]
    for rid, i in firm_index.items():
        if i >= n_n:
            continue
        if rid not in firm_rec:
            continue
        r = firm_rec[rid]
        a = out[i].split("|")
        # keep name, coords; refresh sub + metrics + score if empty metrics ok
        inc = r["income_total"]
        # lobbyists on map
        nlob = sum(1 for rec in roster if rec["registrant_id"] == rid and rec["lda_lobbyist_id"] in L_by_lid)
        nfara = len({norm(p["foreign_principal"]) for p in prin_for_firm.get(rid, [])})
        a[3] = "Lobbying firm or registrant" if (rid in fara_by_lda or a[3].startswith("FARA")) else "Lobbying firm"
        a[6] = b36(min(99, int(10 * math.log10(inc + 1))))
        a[7] = ".".join(b36(x) for x in (int(inc / 1000), int(r["n_clients"]), nlob, nfara))
        out[i] = "|".join(a)
    return out

rows = update_existing_R()

# ---------- write artifacts ----------
all_rows = rows + new_rows
all_ids = IDS + new_ids
all_lay = lay_toks + new_lay
all_es = (es + (" " + new_es if new_es else "")).strip()
all_ixe = (ixe + (" " + new_ixe if new_ixe else "")).strip()
(OUT / "rows.txt").write_text("\n".join(all_rows) + "\n")
json.dump(all_ids, open(OUT / "ids.json", "w"))
(OUT / "lay.txt").write_text(" ".join(all_lay))
(OUT / "es_new.txt").write_text(new_es)
(OUT / "ixe_new.txt").write_text(new_ixe)
(OUT / "es.txt").write_text(all_es)
(OUT / "ixe.txt").write_text(all_ixe)
(OUT / "dt.txt").write_text(" ".join(new_dt))
meta = dict(
    computed_at=datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
    old_nodes=n_n, new_nodes=len(new_rows), total_nodes=len(all_rows),
    old_E=n_e, new_E=len(new_E), old_X=n_x, new_X=len(new_X),
    firm_draw=len(draw_ids), firm_index_ids=len(index_ids),
    new_L=len(add_L), new_L_drawn=sum(1 for v in add_L.values() if v["draw"]),
    new_K=len(add_K), new_F=len(add_F), n49=n49, n50=n50, n17=n17,
    ballard_index=firm_index.get(ballard_rid),
    ballard_id="R7070" if "R7070" in idx_of_id else all_ids[firm_index[ballard_rid]] if ballard_rid in firm_index else None,
    brian_index=L_by_lid.get("65360"),
)
json.dump(meta, open(OUT / "patch_meta.json", "w"), indent=2)
print("meta", json.dumps(meta, indent=2))

# Ballard validation extras
b_idx = firm_index.get(ballard_rid)
b_lobs = [r for r in roster if r["registrant_id"] == ballard_rid]
b_on_map = [r for r in b_lobs if r["lda_lobbyist_id"] in L_by_lid]
prin = prin_for_firm.get(ballard_rid, [])
topc = sorted(fc_tot[ballard_rid].items(), key=lambda x: -x[1])[:15]
val = json.loads((OUT / "ballard_validation.json").read_text())
val.update(dict(
    map_index=b_idx,
    map_id=all_ids[b_idx] if b_idx is not None else None,
    roster_on_map=len(b_on_map),
    roster_drawn=sum(1 for r in b_on_map if is_drawn_row(L_by_lid[r["lda_lobbyist_id"]])),
    brian_on_map=65360 in L_by_lid or "65360" in L_by_lid,
    brian_index=L_by_lid.get("65360"),
    fara_principals=[{"name": p["foreign_principal"], "country": p.get("country"), "date": p.get("fp_registration_date")} for p in prin],
    n_fara=len(prin),
    pac="No connected PAC found in FEC committee master (Ballard Spahr LLP PAC is a different law firm).",
    top_clients_mapped=[{"client": fc_name.get((ballard_rid, c), c), "income": inc, "on_map": (c in add_K) or (norm(fc_name.get((ballard_rid, c), "")) in K_by_norm)} for c, inc in topc],
))
json.dump(val, open(OUT / "ballard_validation.json", "w"), indent=2)
print("Ballard node", val.get("map_id"), "idx", b_idx, "roster on map", val["roster_on_map"], "drawn", val["roster_drawn"], "Brian", val["brian_index"], "FARA", val["n_fara"])
print("DATA BUILD OK")
