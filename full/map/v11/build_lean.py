#!/usr/bin/env python3
"""v11 party lean from evidence (append-only; reads v10/out, writes v11/evidence/lean_*.csv + lean_summary.json).

People (lobbyists): own FECA giving = LD-203 lobbyist filings 2009-2026 (payee|honoree classified with the
  scored-lobbyist rule in money_all/universe_all.py) and FEC itemized individual rows 2010-2026 whose
  employer is a map firm and whose name matches a lobbyist on that firm's LD-2 roster. Per party the larger
  of the two sources is used (the same check is often on both). Lean: < $2,000 partisan -> none;
  R share >= 0.67 R, <= 0.33 D, else Mixed  (same thresholds as money_all/build_money_all.py lean()).
Firms (kind R): full LD-2 roster 2009-2026; roster lobbyists' own giving in the years they were on the
  firm's reports; firm PAC (LD-203 registrant filings + FEC pas2 of committees whose connected
  organisation / name is the firm); employees (FEC itemized, employer = firm, not a roster lobbyist).
  Needs >= $25,000 partisan and >= 5 distinct partisan givers; else Unknown (thin). R share >= .67 R, <= .33 D, else Mixed.
Organisations: FEC-filed party (party affiliation or linked candidate) first; else money evidence:
  committee->candidate contributions (pas2 2010-26), IEs for/against candidates by party (Sched E +
  24/48h 2010-26, oppose counts for the other party), transfers to party-filed committees (2023-26),
  IRS 8872 Sched B (2023-26), 990 Sched C, giving to super PACs whose own evidence leans R or D,
  connected PAC (FEC connected organisation = org name), bundling (Form 3L) and caucus membership by
  member party. Needs >= $5,000 partisan (or >= 5 caucus members); else Unknown (thin).
"""
import csv, gzip, json, re, sys, glob, zipfile, collections, datetime, math
from pathlib import Path
HERE = Path(__file__).parent; EV = HERE / "evidence"; V10 = HERE.parent / "v10" / "out"
FULL = Path("/workspace/gop-lobby-graph/full")
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(FULL))
import fecmeta
from firmkeys import load_firms, norm
from nodemap import firm_rids
from nicks import NICK
csv.field_size_limit(10**9)
NOW = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
M = fecmeta.load(); CMP = M["party"]; CANDP = M["candp"]; CM = M["cm"]
PERSON_CAP = 7000.0   # per contribution, the scored-money cap (v10 build CAP); also neutralises LD-203 typos such as a $5,000,250 line
PAC_CAP = 15000.0     # per contribution by a PAC (above the $5,000 per-candidate-election limit; covers party-committee gifts)
CONDUIT = {"C00401224", "C00694323"}  # ActBlue, WinRed: earmarks are also reported by the recipient committee
ids = json.loads((V10 / "ids.json").read_text()); rows = (V10 / "rows.txt").read_text().splitlines()
N = len(rows)
def fields(r):
    a = r.split("|")
    if len(a) > 8: a = [a[0], a[1] + " | " + a[2]] + a[3:]   # the one v10 row with '|' inside a name (Lucas | Compton)
    return a
F = [fields(r) for r in rows]
idx = {i: n for n, i in enumerate(ids)}
def lean3(r, d, mn):
    t = r + d
    if t < mn: return "U", (r / t if t else None)
    s = r / t
    return ("R" if s >= 0.67 else "D" if s <= 0.33 else "M"), s
st = collections.Counter()

# ---------------- people ----------------
def pkey_roster(name):
    t = [x for x in re.split(r"[\s\.]+", name.upper()) if x and x not in ("JR", "SR", "II", "III", "IV", "MR", "MS", "MRS", "DR")]
    return (t[-1], t[0]) if len(t) >= 2 else None
def pkey_fec(name):
    if "," not in name: return None
    la, fi = name.upper().split(",", 1)
    la = [x for x in re.split(r"[\s\.]+", la) if x and x not in ("JR", "SR", "II", "III", "IV")]
    fi = [x for x in re.split(r"[\s\.]+", fi) if x and x not in ("MR", "MS", "MRS", "DR", "JR", "SR", "II", "III", "IV", "HON", "ESQ")]
    return (la[-1], fi[0]) if la and fi else None
def first_ok(a, b):
    if a == b: return True
    if b in NICK.get(a, ()) or a in NICK.get(b, ()): return True
    return len(a) >= 3 and len(b) >= 3 and (a.startswith(b) or b.startswith(a))

FR = firm_rids()                     # node -> set(LDA rid)
rid2node = collections.defaultdict(set)
for n, rs in FR.items():
    for r in rs: rid2node[r].add(n)
roster = collections.defaultdict(lambda: collections.defaultdict(set))  # node -> lid -> years
lname = {}
for r in csv.DictReader(gzip.open(EV / "firm_roster_full_2009_2026.csv.gz", "rt")):
    for n in rid2node.get(r["registrant_id"], ()):
        roster[n][r["lda_lobbyist_id"]].add(int(r["year"]))
    lname[r["lda_lobbyist_id"]] = r["lobbyist"]
# LD-203
own203 = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))   # lid -> year -> party -> $
org203 = collections.defaultdict(collections.Counter)                                     # rid -> party -> $
org203n = collections.defaultdict(int)
seen203 = set()
lobpac = collections.defaultdict(collections.Counter)
PACW = re.compile(r"\b(PAC|COMMITTEE|FUND|POLITICAL|ASSOCIATION|INC|LLC|LLP|CORP|COMPANY|COUNCIL|GOVERNMENT|FEDERAL)\b")
for r in csv.DictReader(gzip.open(EV / "ld203_items_2009_2026.csv.gz", "rt")):
    try: a = float(r["amount"] or 0)
    except ValueError: continue
    if a <= 0: continue
    cn = (r["contributor"] or "").upper().strip(); ln = (r["lobbyist"] or "").upper().split()
    selfc = r["filer_type"] == "lobbyist" and (cn in ("", "SELF") or (bool(ln) and ln[-1] in cn and not PACW.search(cn)))
    dk = (r["filer_type"] if selfc else "pac:" + norm(cn), r["lda_lobbyist_id"] or r["registrant_id"] if selfc else "", re.sub(r"[^A-Z0-9]", "", (r["payee"] or "").upper()), (r["honoree"] or "").upper().strip(), round(a, 2), (r["date"] or "")[:10])
    if dk in seen203: st["ld203_dup_items"] += 1; continue   # amended LD-203 reports repeat the same items
    seen203.add(dk)
    p = r["party"] or "x"
    try: y = int((r["date"] or "")[:4]) if r["date"] else int(r["year"])
    except ValueError: y = int(r["year"])
    a = min(a, PERSON_CAP if selfc else PAC_CAP); st["ld203_capped_items"] += 0
    if r["filer_type"] == "lobbyist" and r["lda_lobbyist_id"] and not selfc:
        lobpac[norm(cn)][p] += a; st["ld203_lobbyist_reported_pac_items"] += 1   # a PAC the lobbyist reports for, not personal giving
    elif r["filer_type"] == "lobbyist" and r["lda_lobbyist_id"]:
        own203[r["lda_lobbyist_id"]][y][p] += a
        if r["lda_lobbyist_id"] not in lname: lname[r["lda_lobbyist_id"]] = (r["lobbyist"] or "").upper()
    elif r["filer_type"] == "organization" and str(r["registrant_id"]) in rid2node:
        org203[str(r["registrant_id"])][p] += a; org203n[str(r["registrant_id"])] += 1
st["ld203_people"] = len(own203)
# FEC employer-matched rows
OKTP = {"15", "15E", "15C", "10", "11", "15J", "10J", "11J", "30", "31", "32", "30T", "31T", "32T", "30J", "31J", "32J"}
rkey = {}  # node -> (last,first) -> lid
for n, L in roster.items():
    d = collections.defaultdict(list)
    for lid in L:
        k = pkey_roster(lname.get(lid, ""))
        if k: d[k[0]].append((k[1], lid))
    rkey[n] = d
fec_person = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))  # lid -> year -> party -> $
fec_emp = collections.defaultdict(collections.Counter)    # node -> party -> $
fec_emp_people = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))  # node -> contributor -> party
fec_lob_at = collections.defaultdict(lambda: collections.defaultdict(lambda: collections.defaultdict(collections.Counter)))  # node -> lid -> year -> party
seen_sub = set()
for fn in sorted(glob.glob(str(EV / "fec_employer_*.csv.gz"))):
    for r in csv.DictReader(gzip.open(fn, "rt")):
        if r["memo_cd"] == "X" or r["tp"] not in OKTP or r["cmte_id"] in CONDUIT or r["entity_tp"] not in ("IND", ""): continue
        key = (r["sub_id"], r["firm_node"])
        if key in seen_sub: continue
        seen_sub.add(key)
        try: a = float(r["amount"])
        except ValueError: continue
        if a <= 0: continue
        a = min(a, PERSON_CAP)
        p = CMP.get(r["cmte_id"], "x"); n = int(r["firm_node"])
        dt = r["date"]; y = int(dt[4:8]) if len(dt) == 8 else 0
        k = pkey_fec(r["contributor"]); lid = None
        if k:
            for fi, l in rkey.get(n, {}).get(k[0], []):
                if first_ok(fi, k[1]): lid = l; break
        if lid:
            fec_person[lid][y][p] += a; fec_lob_at[n][lid][y][p] += a; st["fec_rows_lobbyist"] += 1
        else:
            fec_emp[n][p] += a; fec_emp_people[n][k or r["contributor"]][p] += a; st["fec_rows_employee"] += 1
def person_totals(lid, years=None):
    R = D = 0.0
    a = own203.get(lid, {}); b = fec_person.get(lid, {})
    ys = set(a) | set(b)
    if years is not None: ys = {y for y in ys if y in years}
    for y in ys:
        R += max(a.get(y, {}).get("R", 0), b.get(y, {}).get("R", 0)); D += max(a.get(y, {}).get("D", 0), b.get(y, {}).get("D", 0))
    return R, D
PL = {}
all_lids = set(own203) | set(fec_person) | {i[1:] for i in ids if i.startswith("L")}
for lid in all_lids:
    R, D = person_totals(lid); l, s = lean3(R, D, 2000); PL[lid] = (l, R, D, s)

# ---------------- firm PACs (FEC) ----------------
def pas2_iter():
    for yy in fecmeta.CY:
        z = zipfile.ZipFile(fecmeta.B / f"pas2{yy}.zip")
        for line in z.open("itpas2.txt"):
            q = line.decode("latin-1").rstrip("\n").split("|")
            if len(q) < 22: continue
            yield yy, q
SUP = {"24K", "24Z", "24E", "24C", "24F"}; OPP = {"24A", "24N"}; CONTRIB = {"24K", "24Z", "24C"}; IETP = {"24E", "24A", "24F", "24N"}
pas_c = collections.defaultdict(collections.Counter); pas_ie = collections.defaultdict(collections.Counter); pas_n = collections.Counter()
for yy, q in pas2_iter():
    cm, tp, amt, cand, memo, pgi = q[0], q[5], q[14], q[16], q[19], q[3]
    if memo == "X" or tp not in SUP | OPP: continue
    p = CANDP.get(cand)
    if not p: continue
    try: a = float(amt)
    except ValueError: continue
    if a <= 0: continue
    if tp in CONTRIB: a = min(a, PAC_CAP)
    if tp in OPP and pgi[:1] == "P": continue   # opposing a candidate in a primary is an intra-party fight: not evidence for either party
    pp = p if tp in SUP else ("D" if p == "R" else "R")
    (pas_c if tp in CONTRIB else pas_ie)[cm][pp] += a; pas_n[cm] += 1
st["pas2_committees"] = len(pas_c) + len(pas_ie)
# IE file (2010-26, deduped)
ie = collections.defaultdict(collections.Counter)
for r in csv.DictReader(gzip.open(FULL / "outside_money/ie_expenditures_dedup_2010_2026.csv.gz", "rt")):
    p = (r["cand_party"] or "")[:1].upper()
    p = {"R": "R", "D": "D"}.get(p) or {"R": "R", "D": "D"}.get(r["member_party"][:1] if r["member_party"] else "") or CANDP.get(r["cand_id"])
    if not p: continue
    try: a = float(r["amount"])
    except ValueError: continue
    if a <= 0: continue
    so = (r["support_oppose"] or "").upper()[:1]
    prim = (r["election_type"] or "")[:1].upper() == "P"
    pp = p if so == "S" else None if prim else ("D" if p == "R" else "R") if so == "O" else None
    if pp: ie[r["spender_id"]][pp] += a
# transfers out to party-filed committees (2023-26)
tr = collections.defaultdict(collections.Counter)
for r in csv.DictReader(open(FULL / "outside_money/edges_committee_transfers_2024_2026.csv")):
    if r["direction"] != "outbound": continue
    p = CMP.get(r["to_id"])
    try: a = float(r["usd"])
    except ValueError: continue
    if p and a > 0: tr[r["from_id"]][p] += a
def cmte_money(cid):
    c = collections.Counter(); src = set()
    if cid in pas_c: c.update(pas_c[cid]); src.add("C")
    a, b = pas_ie.get(cid, collections.Counter()), ie.get(cid, collections.Counter())
    for p in ("R", "D"):
        v = max(a.get(p, 0), b.get(p, 0))
        if v: c[p] += v; src.add("I")
    if cid in tr: c.update(tr[cid]); src.add("T")
    return c, src
# committee name index (any cycle name) for connected-org / name links
cm_by_org = collections.defaultdict(set); cm_by_name = collections.defaultdict(set)
for cid, m in CM.items():
    if m.get("org"): cm_by_org[norm(m["org"])].add(cid)
    for nm_ in M["names"].get(cid, [m["name"]]): cm_by_name[norm(nm_)].add(cid)
for k, v in M["conn"].items(): cm_by_org[norm(k)].update(v)
def firm_pacs(key):
    out = set(cm_by_org.get(key, ()))
    if key and (" " in key or len(key) >= 6):
        for nm, cs in cm_by_name.items():
            if nm.startswith(key + " ") and re.search(r"\b(PAC|POLITICAL ACTION|CIVIC ACTION|GOOD GOVERNMENT|EFFECTIVE GOVERNMENT|FEDERAL)\b", nm): out |= cs
    return out

# ---------------- firms ----------------
FIRMS = load_firms(); FL = {}; frows = []
for f in FIRMS:
    n = f["node"]; L = roster.get(n, {})
    lobR = lobD = 0.0; givers = 0; heads = collections.Counter()
    for lid, yrs in L.items():
        R = D = 0.0
        a = own203.get(lid, {}); b = fec_lob_at.get(n, {}).get(lid, {})
        for y in (set(a) | set(b)):
            if y not in yrs and y not in b: continue        # LD-203 only for years on this firm's reports; FEC rows already name the firm
            R += max(a.get(y, {}).get("R", 0), b.get(y, {}).get("R", 0)); D += max(a.get(y, {}).get("D", 0), b.get(y, {}).get("D", 0))
        lobR += R; lobD += D
        if R + D > 0: givers += 1
        heads[PL.get(lid, ("U",))[0]] += 1
    pac203 = collections.Counter(); lobpacf = collections.Counter()
    for rid in FR.get(n, ()): pac203.update(org203.get(rid, {}))
    for k_, v_ in lobpac.items():
        if f["key"] and (k_ == f["key"] or k_.startswith(f["key"] + " ")) and (" " in f["key"] or len(f["key"]) >= 6):
            for p_ in ("R", "D"): pac203[p_] = max(pac203.get(p_, 0), v_.get(p_, 0)) if False else pac203.get(p_, 0)
            lobpacf.update(v_)
    pacs = firm_pacs(f["key"]); pacf = collections.Counter()
    for c in pacs: pacf.update(pas_c.get(c, {}))
    pacR = max(pac203.get("R", 0), pacf.get("R", 0), lobpacf.get("R", 0)); pacD = max(pac203.get("D", 0), pacf.get("D", 0), lobpacf.get("D", 0))  # same PAC checks appear on registrant LD-203, lobbyist LD-203 and FEC: largest source per party
    if pacR + pacD > 0: givers += 1
    emp = fec_emp.get(n, collections.Counter()); empR, empD = emp.get("R", 0), emp.get("D", 0)
    egivers = sum(1 for v in fec_emp_people.get(n, {}).values() if v.get("R", 0) + v.get("D", 0) > 0)
    R = lobR + pacR + empR; D = lobD + pacD + empD; G = givers + egivers
    # giver-weighted share: each partisan giver (lobbyist, employee, firm PAC) counts once with its own R share
    gs = []
    for lid in L:
        a = own203.get(lid, {}); b = fec_lob_at.get(n, {}).get(lid, {}); r_ = d_ = 0.0
        for y in (set(a) | set(b)):
            if y not in L[lid] and y not in b: continue
            r_ += max(a.get(y, {}).get("R", 0), b.get(y, {}).get("R", 0)); d_ += max(a.get(y, {}).get("D", 0), b.get(y, {}).get("D", 0))
        if r_ + d_ > 0: gs.append(r_ / (r_ + d_))
    for v in fec_emp_people.get(n, {}).values():
        if v.get("R", 0) + v.get("D", 0) > 0: gs.append(v.get("R", 0) / (v.get("R", 0) + v.get("D", 0)))
    if pacR + pacD > 0: gs.append(pacR / (pacR + pacD))
    gshare = sum(gs) / len(gs) if gs else None
    dshare = R / (R + D) if R + D else None
    s = (dshare + gshare) / 2 if gs and R + D else None
    if R + D >= 25000 and G >= 5: l = "R" if s >= 0.67 else "D" if s <= 0.33 else "M"
    else: l = "U"
    FL[n] = l
    frows.append(dict(node=n, id=f["id"], firm=f["name"], lean=l, r_share=round(s, 3) if s is not None else "", dollar_r_share=round(dshare, 3) if dshare is not None else "", giver_r_share=round(gshare, 3) if gshare is not None else "", partisan_usd=round(R + D),
        R_usd=round(R), D_usd=round(D), lobbyists_R_usd=round(lobR), lobbyists_D_usd=round(lobD), pac_R_usd=round(pacR), pac_D_usd=round(pacD),
        employees_R_usd=round(empR), employees_D_usd=round(empD), roster_lobbyists=len(L), roster_lobbyists_giving=givers - (1 if pacR + pacD > 0 else 0),
        employee_givers=egivers, distinct_givers=G, lobbyists_lean_R=heads["R"], lobbyists_lean_D=heads["D"], lobbyists_lean_M=heads["M"], lobbyists_no_lean=heads["U"],
        lda_registrant_ids="|".join(sorted(FR.get(n, ()))), firm_pac_ids="|".join(sorted(pacs)), old_lean_v10=F[n][2], computed_at=NOW))

# ---------------- organisations ----------------
OL = {}; orows = []
def put(n, l, R, D, src, note=""):
    OL[n] = l
    orows.append(dict(node=n, id=ids[n], kind=F[n][0], name=F[n][1], lean=l, R_usd=round(R), D_usd=round(D), r_share=round(R / (R + D), 3) if R + D else "", sources="".join(sorted(src)), note=note, old_lean_v10=F[n][2], computed_at=NOW))
def decide(n, c, src, mn=5000, note=""):
    R, D = c.get("R", 0), c.get("D", 0)
    if R + D == 0: put(n, "U", 0, 0, src, note or "no partisan evidence"); return
    l, s = lean3(R, D, mn); put(n, l, R, D, src, note if l != "U" else (note + " thin evidence (< $%d)" % mn).strip())
def node_cmte(n):
    i = ids[n]
    m = re.match(r"^[CS](C\d{8})$", i)
    return m.group(1) if m else (i if re.match(r"^C\d{8}$", i) else None)
# first pass: C/S committees (needed for second-order super-PAC giving)
cmte_lean = {}
for n in range(N):
    k = F[n][0]
    if k not in ("C", "S"): continue
    cid = node_cmte(n)
    if cid and cid in CMP:
        put(n, CMP[cid], 0, 0, {"F"}, "FEC-filed party (" + M["how"][cid].replace("_", " ") + ")"); cmte_lean[cid] = CMP[cid]; continue
    c, src = cmte_money(cid) if cid else (collections.Counter(), set())
    decide(n, c, src)
    if cid: cmte_lean[cid] = OL[n]
def sp_lean(cid):
    if cid in cmte_lean: return cmte_lean[cid]
    if cid in CMP: return CMP[cid]
    c, _ = cmte_money(cid); R, D = c.get("R", 0), c.get("D", 0)
    l, _s = lean3(R, D, 5000); cmte_lean[cid] = l; return l
sys.path.insert(0, str(HERE)); import importlib
P203 = importlib.import_module("ld203_party") if False else None
import partylex as PLX
PRX = re.compile(r"\b(NRCC|NRSC|RNC|REPUBLICAN|WINRED|GOP)\b"); PDX = re.compile(r"\b(DCCC|DSCC|DNC|DEMOCRAT\w*|ACTBLUE)\b")
_pc = {}
def party_text(t):
    if t in _pc: return _pc[t]
    r, d = PLX.party_of_text(t); T = t.upper()
    if PRX.search(T): r += 1
    if PDX.search(T): d += 1
    v = "R" if r > d else "D" if d > r else ""; _pc[t] = v; return v
LEG = {p["bio"]: p["party"] for p in PLX.PEOPLE}
s8872 = collections.defaultdict(collections.Counter)
for r in csv.DictReader(gzip.open(FULL / "nonprofits/irs527_expenditures_2023_26.csv.gz", "rt")):
    try: a = float(r["amount"] or 0)
    except ValueError: continue
    if a <= 0: continue
    p = CMP.get(r["fec_committee_id"]) or (sp_lean(r["fec_committee_id"]) if r["fec_committee_id"] else "") or LEG.get(r["member_bioguide"], "") or party_text(r["recipient_name"] or "")
    if p in ("R", "D"): s8872[r["org_527_ein"]][p] += a
sC = collections.defaultdict(collections.Counter)
for r in csv.DictReader(open(FULL / "nonprofits/edges_org_to_527_or_committee_schedC.csv")):
    try: a = float(r["paid_internal_funds"] or 0) + float(r["contributions_received_delivered"] or 0)
    except ValueError: continue
    p = CMP.get(r["fec_committee_id"]) or party_text(r["recipient_527"] or "")
    if a > 0 and p in ("R", "D"): sC[r["org_ein"]][p] += a
np2sp = collections.defaultdict(collections.Counter)
for r in csv.DictReader(open(FULL / "nonprofits/edges_nonprofit_to_superpac_fec.csv")):
    p = sp_lean(r["fec_committee_id"]); a = float(r["usd"] or 0)
    if p in ("R", "D") and a > 0: np2sp[r["org_ein"]][p] += a
cl2sp = collections.defaultdict(collections.Counter)
for r in csv.DictReader(open(FULL / "outside_money/edges_client_org_to_superpac_agg.csv")):
    p = sp_lean(r["fec_committee_id"]); a = float(r["usd"] or 0)
    if p in ("R", "D") and a > 0: cl2sp[r["client_key"]][p] += a
ein_of_client = {}
for r in csv.DictReader(open(FULL / "nonprofits/orgs_990.csv")):
    if r["lda_client_key"]: ein_of_client[r["lda_client_key"]] = r["ein"]
BUND = []
for r in csv.DictReader(open(FULL / "money_all/edges_bundling_all.csv")):
    p = (r["member_party"] or "")[:1]
    if r["scored"] == "True" and p in ("R", "D"): BUND.append((norm(r["bundler"]), p, float(r["bundled_usd"] or 0)))
# graph ties (unused for lean since v11: map ties are capped samples)
def toks(path):
    return [t for t in path.read_text().split() if t]
EDG = []
for t in toks(V10 / "es.txt") + toks(V10 / "ixe.txt"):
    a = t.split("."); EDG.append((int(a[0], 36), int(a[1], 36), int(a[2], 36), int(a[3], 36)))
out_e = collections.defaultdict(list)
for s, t, ty, v in EDG: out_e[s].append((t, ty, v)); out_e[t].append((s, ty, -v - 1 if False else v))
MONEY = {0, 3, 4, 6, 20, 21, 22, 23, 24, 25, 27, 28, 46, 47, 48, 51, 55}
for n in range(N):
    k = F[n][0]
    if k in ("C", "S", "L", "M", "W", "P", "V", "R", "F", "A", "H"): continue
    i = ids[n]; c = collections.Counter(); src = set(); note = ""
    if k == "N":
        ein = i[1:] if re.match(r"^N\d{9}$", i) else None
        nm = norm(F[n][1])
        linked = sorted(cm_by_name.get(nm, ()))
        filed = {CMP[c_] for c_ in linked if c_ in CMP}
        if len(filed) == 1:
            put(n, filed.pop(), 0, 0, {"F"}, "FEC-filed party of same-name committee " + ",".join(linked)); continue
        for c_ in linked:
            cc, s_ = cmte_money(c_); c.update(cc); src |= s_
        if linked: note = "same-name FEC committee " + ",".join(linked)
        if ein:
            if ein in s8872: c.update(s8872[ein]); src.add("8")
            if ein in sC: c.update(sC[ein]); src.add("9")
            if ein in np2sp: c.update(np2sp[ein]); src.add("S")
        decide(n, c, src, note=note); continue
    if k == "K":
        key = i[1:]
        pacs = set(cm_by_org.get(norm(F[n][1]), ())) | set(cm_by_org.get(norm(key), ()))
        for c_ in pacs:
            cc, s_ = cmte_money(c_); c.update(cc); src |= ({"P"} if cc else set())
        if key in cl2sp: c.update(cl2sp[key]); src.add("S")
        e = ein_of_client.get(key)
        if e and e in sC: c.update(sC[e]); src.add("9")
        decide(n, c, src, note=("connected PAC " + ",".join(sorted(pacs))[:120]) if pacs else ""); continue
    if k == "U":
        put(n, "U", 0, 0, set(), "caucus: not assessed (the map holds only a capped sample of member ties, so a member-party count would be biased)")
        continue
    if k == "B":
        bn = norm(F[n][1])
        for r in BUND:
            if r[0] == bn or r[0].startswith(bn + " "): c[r[1]] += r[2]; src.add("B")
        pacs = set(cm_by_org.get(bn, ())) | set(cm_by_name.get(bn + " POLITICAL ACTION COMMITTEE", ())) | set(cm_by_name.get(bn + " PAC", ()))
        for c_ in pacs:
            cc, s_ = cmte_money(c_); c.update(cc); src |= ({"P"} if cc else set())
        decide(n, c, src, note=("connected PAC " + ",".join(sorted(pacs))) if pacs else ""); continue
    put(n, "U", 0, 0, set(), "not assessed")
# people outputs (map lobbyists)
top = {r["lda_lobbyist_id"] for r in csv.DictReader(open(FULL / "selected_top300_by_lda_id.csv"))}
v5 = set(json.loads((FULL / "map/v5/ids.json").read_text()) if not isinstance(json.loads((FULL / "map/v5/ids.json").read_text()), dict) else json.loads((FULL / "map/v5/ids.json").read_text())["ids"])
prow = []
for n in range(N):
    if F[n][0] != "L": continue
    lid = ids[n][1:]; l, R, D, s = PL.get(lid, ("U", 0, 0, None))
    a203 = sum(sum(v.get(p, 0) for p in ("R", "D")) for v in own203.get(lid, {}).values()); afec = sum(sum(v.get(p, 0) for p in ("R", "D")) for v in fec_person.get(lid, {}).values())
    prow.append(dict(node=n, lda_lobbyist_id=lid, name=F[n][1], firm=F[n][3], origin="v6_added_top300_default_R" if ids[n] not in v5 and lid in top else "v6_added_other_default_U" if ids[n] not in v5 else "original_scored",
        old_lean_v10=F[n][2], evidence_lean=l, R_usd=round(R), D_usd=round(D), r_share=round(s, 3) if s is not None else "", ld203_partisan_usd=round(a203), fec_partisan_usd=round(afec), computed_at=NOW))
def wcsv(name, rs):
    with open(EV / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rs[0])); w.writeheader(); w.writerows(rs)
wcsv("lean_firms_v11.csv", frows); wcsv("lean_orgs_v11.csv", orows); wcsv("lean_lobbyists_v11.csv", prow)
json.dump(dict(computed_at=NOW, **st), open(EV / "lean_build_stats.json", "w"), indent=1)
print(json.dumps(dict(st), indent=0))
