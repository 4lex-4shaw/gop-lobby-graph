#!/usr/bin/env python3
"""Compare v11 evidence lean with what v10 showed (v10 group-by-firm vote of map lobbyists, v10 row leans) and write
evidence/lean_report_v11.json + evidence/lean_page_facts.json (method text and tables for the Page)."""
import csv, json, collections, datetime
from pathlib import Path
HERE = Path(__file__).parent; EV = HERE / "evidence"; V10 = HERE.parent / "v10" / "out"
NOW = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
rows = (V10 / "rows.txt").read_text().splitlines()
SUBS = [(r.split("|") + ["", "", "", ""])[3] for r in rows]
P = [r.split("|")[2] if len(r.split("|")) == 8 else "U" for r in rows]; K = [r.split("|")[0] for r in rows]
# v10 page rule: rosterOf = ty 49 edges between L and R; vote of those lobbyists' row lean
ros = collections.defaultdict(set)
for t in (V10 / "es.txt").read_text().split() + (V10 / "ixe.txt").read_text().split():
    a = t.split("."); s, d, ty = int(a[0], 36), int(a[1], 36), int(a[2], 36)
    if ty != 49: continue
    li, fi = (s, d) if K[s] == "L" else (d, s)
    if K[li] == "L" and K[fi] == "R": ros[fi].add(li)
def v10lean(fi):
    if fi not in ros: return "U (not grouped)"
    r = sum(1 for l in ros[fi] if P[l] == "R"); d = sum(1 for l in ros[fi] if P[l] == "D"); o = len(ros[fi]) - r - d
    if r >= 2 * (d + o) and r > 0: return "R"
    if d >= 2 * (r + o) and d > 0: return "D"
    if r > d * 1.5 and r > 0: return "R"
    if d > r * 1.5 and d > 0: return "D"
    return "M"
FR = list(csv.DictReader(open(EV / "lean_firms_v11.csv")))
chg = collections.Counter(); ex = collections.defaultdict(list)
for r in FR:
    n = int(r["node"]); o = v10lean(n); r["v10_group_by_firm_lean"] = o
    r["v10_vote"] = f"{sum(1 for l in ros.get(n, ()) if P[l]=='R')}R/{sum(1 for l in ros.get(n, ()) if P[l]=='D')}D/{len(ros.get(n, ()))-sum(1 for l in ros.get(n, ()) if P[l] in 'RD')}other"
    if o[0] != r["lean"]: chg[f"{o[0]}->{r['lean']}"] += 1; ex[f"{o[0]}->{r['lean']}"].append(r["firm"])
WANT = ["Covington & Burling", "Ballard Partners", "Checkmate Government Relations", "Miller Strategies", "Continental Strategy", "BGR Government Affairs", "Mercury Public Affairs", "Brownstein Hyatt", "Akin", "Holland & Knight", "Squire Patton Boggs"]
pick = []
for w in WANT:
    m = [r for r in FR if r["firm"].lower().startswith(w.lower())]
    pick += m[:1]
LB = list(csv.DictReader(open(EV / "lean_lobbyists_v11.csv")))
t300 = [r for r in LB if r["origin"] == "v6_added_top300_default_R"]
lchg = collections.Counter(f"{r['old_lean_v10']}->{r['evidence_lean']}" for r in t300)
oth = collections.Counter(f"{r['old_lean_v10']}->{r['evidence_lean']}" for r in LB if r["origin"] == "v6_added_other_default_U")
OR = list(csv.DictReader(open(EV / "lean_orgs_v11.csv")))
ochg = collections.Counter(f"{r['kind']}:{r['old_lean_v10']}->{r['lean']}" for r in OR if r["old_lean_v10"] != r["lean"])
okind = collections.Counter(f"{r['kind']}:{r['lean']}" for r in OR)
named = [r for r in OR if r["name"] in ("Republican Governors Association", "Democratic Governors Association", "Congressional Leadership Fund", "CLF")]
rep = dict(computed_at=NOW, firms_changed_vs_v10_group_by_firm=dict(chg), firms_changed_examples={k: v[:12] for k, v in ex.items()},
    firms_by_lean=dict(collections.Counter(r["lean"] for r in FR)), key_firms=[{k: r[k] for k in ("firm", "lean", "v10_group_by_firm_lean", "v10_vote", "r_share", "dollar_r_share", "giver_r_share", "R_usd", "D_usd", "lobbyists_R_usd", "lobbyists_D_usd", "pac_R_usd", "pac_D_usd", "employees_R_usd", "employees_D_usd", "roster_lobbyists", "lobbyists_lean_R", "lobbyists_lean_D", "lobbyists_lean_M", "lobbyists_no_lean", "employee_givers", "distinct_givers", "firm_pac_ids")} for r in pick],
    top300_default_R=dict(n=len(t300), changes=dict(lchg), changed=[{k: r[k] for k in ("name", "firm", "old_lean_v10", "evidence_lean", "R_usd", "D_usd", "r_share")} for r in t300 if r["evidence_lean"] != r["old_lean_v10"]]),
    other_added_default_U=dict(n=sum(oth.values()), changes=dict(oth)), koury=[r for r in LB if "Koury" in r["name"]],
    orgs_changed=dict(ochg), orgs_by_kind_lean=dict(okind), named_orgs=named)
json.dump(rep, open(EV / "lean_report_v11.json", "w"), indent=1)
def usd(v): v = float(v); return f"${v/1e6:.2f}M" if v >= 1e6 else f"${v/1e3:.0f}K"
def pc(s): return f"{float(s)*100:.0f}%" if s not in ("", None) else "n/a"
LEANW = {"R": "Republican", "D": "Democrat", "M": "Mixed", "U": "Unknown"}
table = [[r["firm"], LEANW[r["lean"]], usd(r["R_usd"]), usd(r["D_usd"]), pc(r["dollar_r_share"]), pc(r["giver_r_share"]), f"{r['roster_lobbyists']} ({r['lobbyists_lean_R']} / {r['lobbyists_lean_D']} / {r['lobbyists_lean_M']})", r["distinct_givers"]] for r in pick]
for r in named: table.append([r["name"] + " (" + ("super PAC" if r["kind"] == "S" else "committee" if r["kind"] == "C" else "527" if "527" in SUBS[int(r["node"])] else "nonprofit node, " + SUBS[int(r["node"])]) + ")", LEANW[r["lean"]], usd(r["R_usd"]), usd(r["D_usd"]), pc(r["r_share"]), "—", "—", "—"])
method = [
 "Lobbyists: a lobbyist's own FECA giving — LD-203 reports 2009–2026 where the lobbyist is the contributor (lines a lobbyist files for a PAC count for that PAC, not the person), plus FEC itemized individual contributions 2010–2026 whose employer is a map firm and whose name matches a lobbyist on that firm's LD-2 roster. For each year the larger of the two sources is used per party, since the same check is often on both. Recipients are classified by the party a committee files with the FEC (or its linked candidate's party); LD-203 lines use the payee and honoree names (the rule already used for the scored lobbyists). Each contribution counts up to $7,000, the map's scored-money cap. Lean: under $2,000 of partisan giving gives no lean; an R share of 67% or more is Republican, 33% or less Democrat, otherwise Mixed — the same thresholds as the originally scored lobbyists. The 224 lobbyists who had been set to Republican only because they were on the top-300 list, and 36 other added lobbyists left at Unknown, were re-derived this way; the originally scored lobbyists keep their scored lean.",
 "Firms (Group by firm and firm nodes): every lobbyist on any of the firm's LD-2 reports 2009–2026, not just those drawn on the map; each one's own giving counts only for the years they were on the firm's reports. Added to that: the firm PAC (registrant LD-203 reports, PAC lines on lobbyists' LD-203s, and FEC committee-to-candidate gifts of committees whose FEC connected organisation or name is the firm; the largest source per party is used) and employees (FEC itemized gifts by people whose employer is the firm and who are not on its lobbying roster). The firm's R share is the average of its dollar share and its giver share (each partisan giver, including the PAC, counts once with its own R share), so neither a few large donors nor a crowd of small ones decides alone. A firm needs at least $25,000 of partisan giving from at least 5 givers; otherwise it is Unknown. 67% or more is Republican, 33% or less Democrat, anything between is Mixed.",
 "Committees and super PACs: the party the committee files with the FEC (party committees, candidate committees, leadership PACs via their candidate) is used as is. Otherwise: committee-to-candidate contributions 2010–2026 by the candidate's party; independent expenditures 2010–2026 (Schedule E and 24/48-hour reports) by the candidate's party, with opposition in a general election counted for the other party and opposition in a primary left out (an intra-party fight is not evidence for either party); and 2023–26 transfers to party-filed committees. ActBlue and WinRed rows are skipped because the recipient committee reports the same earmarked money.",
 "Nonprofits, 527s, clients and bundlers: IRS Form 8872 spending 2023–26 (to FEC committees, members, or recipients whose filed name is a party organisation such as a state Republican or Democratic party); 990 Schedule C transfers to political organisations; gifts to super PACs whose own evidence above is Republican or Democrat; the FEC record of a same-name committee; the client's or bundler's connected PAC (FEC connected organisation equal to the organisation's name); and Form 3L bundling by member party. Organisations need at least $5,000 of partisan evidence; with less, or none, they stay Unknown. No entity is labelled by its name alone.",
 "Not assessed: members (their party), bills (sponsor party), federal agencies, congressional committees, foreign principals, travel sponsors and caucuses (the map holds only a capped sample of caucus members). Entities with no evidence stay Unknown and sit in the middle band.",
]
changes = (f"Compared with v10: {sum(chg.values())} of {len(FR)} firms changed lean in Group by firm (" + ", ".join(f"{k} {v}" for k, v in sorted(chg.items())) + "); "
           f"of the 224 top-300 lobbyists that had defaulted to Republican, {sum(v for k, v in lchg.items() if k != 'R->R')} changed (" + ", ".join(f"{k} {v}" for k, v in sorted(lchg.items()) if k != "R->R") + "); "
           "organisation leans changed for " + ", ".join(f"{v} {k}" for k, v in sorted(collections.Counter(k.split(':')[0] for k in ochg.elements()).items())) + " nodes (kinds: C committee, S super PAC, N nonprofit or 527, K client, B bundler). U is Unknown, M Mixed.")
json.dump(dict(method=method, table=table, changes=changes), open(EV / "lean_page_facts.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps({k: rep[k] for k in ("firms_changed_vs_v10_group_by_firm", "firms_by_lean", "orgs_changed")}, indent=0)); print(json.dumps(rep["top300_default_R"]["changes"])); print(changes)
for r in rep["key_firms"]: print(r)
for r in named: print(r)
