#!/usr/bin/env python3
"""v9: append-only. Adds Susie Wiles, Tony Fabrizio, Fabrizio Lee & Associates,
Right Coast Strategies (+ committees not yet on the map) and their ties, from
FEC itemized data pulled 2026-12-02 (raw/*.jsonl) and FARA/other files already on the box.
Never modifies v8 files; writes v9/out/*."""
import json, re, sys, glob, csv, collections, datetime, hashlib
from pathlib import Path
sys.path.insert(0, "/workspace/gop-lobby-graph/full/hist2009/scripts")
import stream_itcont_lobbyists as S

HERE = Path(__file__).parent
V8 = HERE / "base"
OUT = HERE / "out"
b36d = "0123456789abcdefghijklmnopqrstuvwxyz"
def b36(n):
    n = int(n)
    if n == 0: return "0"
    s = ""
    while n: s = b36d[n % 36] + s; n //= 36
    return s
def m36(n): return b36(n).rjust(2, "0")
def month(d):
    y, m = int(d[:4]), int(d[5:7])
    return max(0, min(215, (y - 2009) * 12 + m - 1))

rows = (V8 / "rows.txt").read_text().splitlines()
ids = json.loads((V8 / "ids.json").read_text())
lay = (V8 / "lay.txt").read_text().split()
es = (V8 / "es.txt").read_text().split()
ixe = (V8 / "ixe.txt").read_text().split()
dt = (V8 / "dt.txt").read_text().split()
assert len(rows) == len(ids) == len(lay)
idx = {i: n for n, i in enumerate(ids)}
n_old_edges = len(es) + len(ixe)

# --- committee -> node mapping
bios = {i[1:] for i, r in zip(ids, rows) if r.startswith("M|") and i.startswith("M") and len(i) > 1}
_, cand2bio = S.load_bioguide_fec()
cm = S.load_cmtes(bios, {c: b for c, b in cand2bio.items() if b in bios})
cm_node = {}  # cmte -> node idx (existing)
for cid, (bio, how) in cm.items():
    if bio and ("M" + bio) in idx: cm_node[cid] = idx["M" + bio]
for i, r in zip(ids, rows):
    k = r.split("|")[0]
    if k in ("S", "C") and len(i) > 2 and i[1] == "C" and i[2].isdigit(): cm_node.setdefault(i[1:], idx[i])
    elif k in ("S", "C") and i.startswith("C0"): cm_node.setdefault(i, idx[i])

new_rows, new_ids, new_lay = [], [], []
def add_node(ident, kind, name, lean, sub, cls_ln="r", score=0):
    ident = ident
    if ident in idx: return idx[ident]
    n = len(rows) + len(new_rows)
    new_rows.append(f"{kind}|{name}|{lean}|{sub}|||{b36(score)}|0")
    new_ids.append(ident); idx[ident] = n
    new_lay.append(None)
    return n

def tcase(s):
    s = " ".join(w.capitalize() if not re.match(r"^[A-Z]{2,4}$", w) or len(w) > 3 else w for w in s.split())
    return s
def clean(s): return re.sub(r"\s+", " ", s).strip()

def cmte_node(cm_meta, cid):
    if cid in cm_node: return cm_node[cid]
    nm = clean(cm_meta.get("name") or cid).title()
    nm = re.sub(r"\b(Pac|Llc|Rnc|Nrcc|Nrsc|Dnc|Dccc|Dscc|Jfc|Usa|Us|Gop)\b", lambda m: m.group(1).upper() if m.group(1).lower() != "pac" else "PAC", nm)
    party = {"REP": "R", "DEM": "D", "IND": "I"}.get(cm_meta.get("party") or "", "U")
    typ = (cm_meta.get("committee_type_full") or "committee").lower()
    des = (cm_meta.get("designation_full") or "").lower()
    sub = f"{typ}{' · ' + des if des and des not in typ else ''}"
    n = add_node("C" + cid, "C", nm, party, sub)
    cm_node[cid] = n
    return n

# --- people & firms
WILES = add_node("PSusieWiles", "P", "Susie Wiles", "R", "Political strategist; Ballard Partners (FARA agent 2019); Right Coast Strategies; White House chief of staff 2025–Nov 2026")
FAB = add_node("PTonyFabrizio", "P", "Tony Fabrizio", "R", "Pollster; partner, Fabrizio, Lee & Associates (formerly Fabrizio McLaughlin & Associates)")
FLA = add_node("VFabrizioLee", "V", "Fabrizio, Lee & Associates", "R", "Republican polling and strategy firm (Alexandria, VA; formerly Fabrizio McLaughlin & Associates)")
RCS = add_node("VRightCoast", "V", "Right Coast Strategies", "R", "Florida consulting firm; Susie Wiles' self-reported FEC employer")
BALLARD = idx["R7070"]; WH = 836

E = {}  # (s,t,ty) -> dict(months Counter, v, c, span)
def edge(s, t, ty, c=0):
    return E.setdefault((s, t, ty), dict(m=collections.Counter(), v=0.0, c=c, span=None, items=0))
def add_money(s, t, ty, date, amt, c=0):
    r = edge(s, t, ty, c); r["m"][month(date)] += amt; r["items"] += 1; r["c"] = max(r["c"], c)

def load(tag):
    p = sorted(glob.glob(str(HERE.parent / "v9" / "raw" / f"fec_{tag}_*.jsonl")))[-1]
    seen, out = set(), []
    for l in open(p):
        r = json.loads(l)
        if r["sub_id"] in seen: continue
        seen.add(r["sub_id"]); out.append(r)
    return p, out

CONDUIT = {"C00694323", "C00401224"}  # WinRed, ActBlue: pass-through, not a tie to the recipient
stats = {}
notes = []

# ---------- Fabrizio firm payments (Schedule B)
FLA_RE = re.compile(r"^(FABRIZIO[ ,&]*(LEE|MCLAUGHLIN|AND LEE)|LEE, FABRIZIO|FABRIZIO[ ,]*&[ ,]*MCLAUGHLIN|FABRIZIO, MCLAUGHLIN)", re.I)
p, rows_b = load("schedB_FABRIZIO")
kept = 0
for r in rows_b:
    nm = (r.get("recipient_name") or "").upper().strip()
    if "WARD" in nm or not FLA_RE.match(nm): continue
    if r.get("memo_code") == "X": continue
    if r["committee_id"] in CONDUIT: continue
    amt = r["disbursement_amount"] or 0
    d = r.get("disbursement_date") or ""
    if not d or d < "2009-01-01": continue
    src = cmte_node(r["committee"], r["committee_id"])
    add_money(src, FLA, 53, d, amt, 0); kept += 1
stats["fla_payment_rows"] = kept; stats["fla_src"] = p

# ---------- Wiles payments (Schedule B)
p, rows_wb = load("schedB_WILES")
WN = re.compile(r"^(WILES, (SUSAN|SUSIE)( S\.?)?|WILES CONSULTING( INC\.?)?)$", re.I)
ORBIT = re.compile(r"TRUMP|NEVER SURRENDER|SAVE AMERICA|REPUBLICAN NATIONAL|MAGA|HUNTSMAN|HPAC|JACKSONVILLE HOST", re.I)
kept = 0; wp = collections.Counter()
for r in rows_wb:
    nm = (r.get("recipient_name") or "").upper().strip()
    if not WN.match(nm): continue
    city = (r.get("recipient_city") or "").upper()
    cname = (r["committee"].get("name") or "")
    if not (city.startswith("PONTE VEDR") or ORBIT.search(cname)): continue
    if r["committee_id"] in CONDUIT: continue
    amt = r["disbursement_amount"] or 0; d = r.get("disbursement_date") or ""
    if not d: continue
    src = cmte_node(r["committee"], r["committee_id"])
    add_money(src, WILES, 53, d, amt, 0); kept += 1; wp[cname] += 1
stats["wiles_payment_rows"] = kept; stats["wiles_payers"] = dict(wp)

# ---------- Wiles contributions (Schedule A)
p, rows_wa = load("schedA_WILES_SUSAN")
GOOD_EMP = re.compile(r"BALLARD|RIGHT COAST|SELF|WILES CONSULTING|^$", re.I)
kept = 0; emp_months = collections.defaultdict(list)
for r in rows_wa:
    if not (r.get("contributor_city") or "").upper().startswith("PONTE VEDR"): continue
    nm = (r.get("contributor_name") or "").upper()
    if not re.match(r"^WILES, (SUSAN|SUSIE)", nm): continue
    emp = (r.get("contributor_employer") or "").upper().strip()
    summerall = "SUMMERALL" in nm  # her full name is Susan Summerall Wiles
    if not summerall and not GOOD_EMP.search(emp): continue
    if r.get("memo_code") == "X" or r["committee_id"] in CONDUIT: continue
    amt = r["contribution_receipt_amount"] or 0; d = r.get("contribution_receipt_date") or ""
    if not d: continue
    conf = 1 if (emp == "" and not summerall) else 0
    cid = r["committee_id"]
    if cid in cm_node and rows[cm_node[cid]].startswith("M|") if cid in cm_node and cm_node[cid] < len(rows) else False:
        add_money(WILES, cm_node[cid], 0, d, min(amt, 7000) if amt > 0 else amt, conf)
    else:
        add_money(WILES, cmte_node(r["committee"], cid), 55, d, amt, conf)
    kept += 1
    if "BALLARD" in emp: emp_months["ballard"].append(d)
    if "RIGHT COAST" in emp: emp_months["rcs"].append(d)
stats["wiles_contrib_rows"] = kept
stats["wiles_employer_dates"] = {k: [min(v), max(v), len(v)] for k, v in emp_months.items()}

# ---------- Fabrizio contributions (Schedule A)
p, rows_fa = load("schedA_FABRIZIO_TONY")
kept = 0; fab_emp = []
for r in rows_fa:
    nm = (r.get("contributor_name") or "").upper()
    emp = (r.get("contributor_employer") or "").upper()
    if not re.match(r"^FABRIZIO( JR\.?)?, (TONY|ANTHONY)", nm): continue
    if not re.search(r"MCLAUGHLIN|\bLEE\b", emp): continue  # employer must be his firm (Fabrizio McLaughlin / Fabrizio Lee); excludes Fabrizio Corporation (MA), Fabrizio Millwork etc.
    if r.get("memo_code") == "X" or r["committee_id"] in CONDUIT: continue
    amt = r["contribution_receipt_amount"] or 0; d = r.get("contribution_receipt_date") or ""
    cid = r["committee_id"]
    if cid in cm_node and cm_node[cid] < len(rows) and rows[cm_node[cid]].startswith("M|"):
        add_money(FAB, cm_node[cid], 0, d, min(amt, 7000) if amt > 0 else amt, 0)
    else:
        add_money(FAB, cmte_node(r["committee"], cid), 55, d, amt, 0)
    kept += 1; fab_emp.append(d)
stats["fab_contrib_rows"] = kept
if fab_emp: stats["fab_employer_dates"] = [min(fab_emp), max(fab_emp)]

# ---------- non-money ties
def span_edge(s, t, ty, a, b, c=0):
    r = edge(s, t, ty, c); r["span"] = (month(a), month(b)); r["v"] = 0
# FARA: Ballard Partners (reg. 6415) short form for agent Susan Wiles, filed 2019-01-22, terminated 2021-02-06 (full/fara/edges_registrant_agent.csv)
span_edge(BALLARD, WILES, 18, "2019-01-22", "2021-02-06")
# FEC self-reported employer: Ballard Partners (Ponte Vedra Beach) - only dates evidenced by FEC rows
if "ballard" in emp_months:
    a, b = min(emp_months["ballard"]), max(emp_months["ballard"])
    span_edge(BALLARD, WILES, 54, a, b)
if "rcs" in emp_months:
    a, b = min(emp_months["rcs"]), max(emp_months["rcs"]); span_edge(RCS, WILES, 54, a, b)
if fab_emp:
    span_edge(FLA, FAB, 54, min(fab_emp), max(fab_emp))
# White House chief of staff: start Jan 2025 (public record); end Nov 2026 per box note full/family_ties (medium)
span_edge(WILES, WH, 16, "2025-01-01", "2026-11-30", c=1)

# ---------- emit
def ev(rec):
    pairs = sorted((m, int(round(v))) for m, v in rec["m"].items() if round(v) > 0)
    return pairs
new_x, new_dt = [], []
j = n_old_edges
drops = 0
for (s, t, ty), rec in sorted(E.items(), key=lambda kv: (kv[0][2], kv[0][0], kv[0][1])):
    if rec["span"]:
        tok = f"{b36(s)}.{b36(t)}.{b36(ty)}.0" + (f".{rec['c']}" if rec["c"] else "")
        new_x.append(tok); new_dt.append(b36(j) + "~" + m36(rec["span"][0]) + m36(rec["span"][1]))
    else:
        pairs = ev(rec)
        if not pairs: drops += 1; continue
        tot = sum(v for _, v in pairs)
        tok = f"{b36(s)}.{b36(t)}.{b36(ty)}.{b36(tot)}" + (f".{rec['c']}" if rec["c"] else "")
        new_x.append(tok)
        new_dt.append(b36(j) + "D" + ",".join(m36(m) + b36(v) for m, v in pairs))
    j += 1

# ---------- layout for new nodes
def lay_xy(i):
    a = lay[i].split("."); return parseInt(a[0]) / 2, parseInt(a[1]) / 2
def parseInt(x): return int(x, 36)
nb = collections.defaultdict(list)
tmoney = collections.Counter()
for (s, t, ty), rec in E.items():
    nb[s].append(t); nb[t].append(s)
    tot = sum(rec["m"].values()) if not rec["span"] else 0
    tmoney[s] += max(0, tot); tmoney[t] += max(0, tot)
def j01(key):
    return int(hashlib.md5(key.encode()).hexdigest()[:6], 16) / 0xFFFFFF
for k, ident in enumerate(new_ids):
    n = len(rows) + k
    pts = [lay_xy(o) for o in nb[n] if o < len(rows)]
    r = new_rows[k].split("|")
    lean = r[2]
    if pts:
        cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
    else:
        cx, cy = 700, 350
    cx += (j01(ident + "x") - .5) * 40; cy += (j01(ident + "y") - .5) * 40
    cls = {"R": "r", "D": "d"}.get(lean, "x")
    ln = {"R": 1.8, "D": 0.2}.get(lean)
    tail = cls + (b36(round(ln * 50)) if ln is not None else "")
    new_lay[k] = f"{b36(round(cx*2))}.{b36(round(cy*2))}.{b36(round(tmoney[n]/100))}.{tail}"

(OUT / "rows.txt").write_text("\n".join(rows + new_rows) + "\n")
(OUT / "ids.json").write_text(json.dumps(ids + new_ids))
(OUT / "lay.txt").write_text(" ".join(lay + new_lay))
(OUT / "es.txt").write_text(" ".join(es))
(OUT / "ixe.txt").write_text(" ".join(ixe + new_x))
(OUT / "dt.txt").write_text(" ".join(dt + new_dt))

def deg(n, ty=None):
    return sum(1 for (s, t, y) in E if (s == n or t == n) and (ty is None or y == ty))
stats.update(
    computed_at=datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
    new_nodes=len(new_rows), new_edges=len(new_x), dropped_nonpositive=drops, old_nodes=len(rows), old_edges=n_old_edges,
    new_node_kinds=dict(collections.Counter(r.split("|")[0] for r in new_rows)),
    ties={"Susie Wiles": deg(WILES), "Tony Fabrizio": deg(FAB), "Fabrizio Lee & Associates": deg(FLA), "Right Coast Strategies": deg(RCS)},
    ties_by_type={nm: dict(collections.Counter(y for (s, t, y) in E if n in (s, t))) for nm, n in (("wiles", WILES), ("fab", FAB), ("fla", FLA))},
    money={nm: round(sum(sum(r["m"].values()) for (s, t, y), r in E.items() if n in (s, t) and y in (0, 53, 55))) for nm, n in (("wiles", WILES), ("fab", FAB), ("fla", FLA))},
    ids=dict(WILES=WILES, FAB=FAB, FLA=FLA, RCS=RCS, BALLARD=BALLARD, WH=WH),
)
(HERE / "build_people_stats.json").write_text(json.dumps(stats, indent=1))
print(json.dumps(stats, indent=1))
