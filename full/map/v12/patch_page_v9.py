#!/usr/bin/env python3
"""page_v9 (map v12): v11/page_v8 + Trump-controlled vehicles (kind T), their donors (kind D), donor ties (TY 56-60),
TVZ details pack and a new page section. All v11 features and defaults kept."""
import sys, json, re, glob
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "v8"))
import pack_page
SRC = HERE.parent / "v11" / "page_v8.canvas.tsx"
DST = HERE / "page_v9.canvas.tsx"
OUT = HERE / "out"
tmp = OUT / "page_packed.tsx"
pack_page.pack(SRC, OUT, tmp)
t = tmp.read_text()
def rep(old, new, n=1):
    global t
    c = t.count(old)
    assert c == n, (c, old[:120])
    t = t.replace(old, new)
# LEV pack (replace v11 chunks) + new TV pack
m1 = re.search(r"const LEVZ0 = ", t); m2 = re.search(r"const LEVZ = [^;]+;", t)
t = t[:m1.start()] + pack_page.chunked_consts("LEVZ", (OUT / "lev.txt").read_bytes()) + "\n" + pack_page.chunked_consts("TVZ", (OUT / "tv.txt").read_bytes()) + t[m2.end():]
rep('gunzipStr(LEVZ).split("\\n").forEach((s: string) => { const k = s.indexOf("|"); if (k > 0) LEVM.set(parseInt(s.slice(0, k), 36), s.slice(k + 1)); });',
    'gunzipStr(LEVZ).split("\\n").forEach((s: string) => { const k = s.indexOf("|"); if (k > 0) LEVM.set(parseInt(s.slice(0, k), 36), s.slice(k + 1)); });\n'
    'const TVM = new Map<number, [string, string][]>();\n'
    'gunzipStr(TVZ).split("\\n").forEach((s: string) => { const k = s.indexOf("|"); if (k <= 0) return; const k2 = s.indexOf("|", k + 1); const i = parseInt(s.slice(0, k), 36); const a = TVM.get(i) || []; a.push([s.slice(k + 1, k2), s.slice(k2 + 1)]); TVM.set(i, a); });')
# edge types
TYN = json.loads((OUT / "ty_new.json").read_text())
rep('"Individual → PAC or committee (FEC)|0|$"].map((s: string) => s.split("|"));',
    '"Individual → PAC or committee (FEC)|0|$", ' + ", ".join(json.dumps(x, ensure_ascii=False) for x in TYN) + '].map((s: string) => s.split("|"));')
# kinds
rep('B: "Bundler", P: "Consultant or official", V: "Consultant or vendor firm" };', 'B: "Bundler", P: "Consultant or official", V: "Consultant or vendor firm", T: "Trump-controlled or Trump-directed vehicle", D: "Donor to a Trump vehicle" };')
rep('const KORD = "MLKSCNFRAHWUBPV";', 'const KORD = "MLKSCNFRAHWUBPVTD";')
rep('const KFAM: Record<string, number> = { C: 0, B: 0, K: 1, V: 1, P: 1, F: 3, R: 3, S: 4, N: 4, H: 5, W: 5, U: 5, A: 6 };',
    'const KFAM: Record<string, number> = { C: 0, B: 0, K: 1, V: 1, P: 1, F: 3, R: 3, S: 4, N: 4, T: 4, D: 4, H: 5, W: 5, U: 5, A: 6 };\nconst TRUMP_COL = "#C99A06";')
rep('const ncol = (n: Nd): string => n.k === "L"', 'const ncol = (n: Nd): string => n.k === "T" ? TRUMP_COL : n.k === "L"')
rep('[4, [["d", "Super PAC or IE spender"], ["d", "Nonprofit or 527"]]]', '[4, [["d", "Super PAC or IE spender"], ["d", "Nonprofit or 527"], ["d", "Donor to a Trump vehicle"]]]')
# legend: Trump vehicle swatch in its own colour
rep('{LEG.map((g: [number, [string, string][]]) =>', '<span style={{ display: "inline-flex", alignItems: "center", gap: 6 }}>{swatch(TRUMP_COL, "Trump-controlled or Trump-directed vehicle", "d")}</span>\n          {LEG.map((g: [number, [string, string][]]) =>')
# details panel
rep('''  const ev = LEVM.get(n.i);
  if (ev) out.push({ label: "Lean evidence", value: ev });
  return out;''', '''  const ev = LEVM.get(n.i);
  if (ev) out.push({ label: n.k === "T" ? "Lean (by control)" : "Lean evidence", value: ev });
  (TVM.get(n.i) || []).forEach((x: [string, string]) => out.push({ label: x[0], value: x[1] }));
  return out;''')
rep('''  if (n.k === "P" || n.k === "V") return''', '''  if (n.k === "T") return [P("Type", n.sub), P("Party lean", "Republican (by control)"), P("Money received on the map (all time, excl. pledges)", usd(mv(n, 0) * 1000))];
  if (n.k === "D") return [P("Type", n.sub), P("Party lean", "Unknown (no lean evidence)"), P("Given to Trump vehicles (excl. pledges)", usd(mv(n, 0) * 1000))];
  if (n.k === "P" || n.k === "V") return''')
# dating table row
rep('const DATING: string[][] = [', 'const DATING: string[][] = [\n  ["Gifts, settlements and pledges to Trump vehicles (added 2026-12-07)", "FEC Form 13 receipt date; LD-203 date; 990-PF tax year; press or release date", "Summed by month. 990-PF gifts are spread over their tax year; press-reported ranges (ballroom pledges, transition donors) are spans kept when they overlap the window; undated items (e.g. Lutnick\'s library gift) are always shown."],')
# summary metric
rep('{ value: `${nDrawn} / ${NODES.length}`, label: "Entities drawn / indexed"', '{ value: "13", label: "Trump vehicles added", detail: "12 Trump-controlled, -directed, -chaired or -linked, plus 1 allied; 1,572 donor nodes" },\n          { value: `${nDrawn} / ${NODES.length}`, label: "Entities drawn / indexed"')
# page section
P = json.loads((OUT / "page_tables.json").read_text())
REG = json.loads(open(sorted(glob.glob(str(HERE / "registry" / "entities_*.json")))[-1]).read())
S = json.loads((OUT / "build_stats.json").read_text())
ENT = {e["id"]: e for e in REG["entities"]}
REPORTED = {"INA25": "Fully itemized: $247.70M received, $6.23M refunded (FEC file 1910509 + 1910510)",
            "INA17": "Fully itemized on Form 13 (FEC reported about $106.8M)",
            "LIB": "Unredacted Florida copy named 7 donors, $57.75M; 2026 gifts only via LD-203 and press; settlements documented separately",
            "BOP": "No public accounting; $14.2B+ announced pledges; about $120M reported received (press)",
            "BALL": "Trust for the National Mall 2025 990: $320,729,083 contributions, Schedule B RESTRICTED; ≥$77M from donors who asked for anonymity",
            "F250": "No public gift amounts; amounts only where companies filed LD-203",
            "KC": "About $130M reportedly raised Feb–Dec 2025 (CLC complaint); $3.44M visible on LD-203",
            "TKCF": "About $17.5M reportedly raised; $250K visible on LD-203",
            "TRN25": "990: $14,592,127 total contributions, donor details RESTRICTED; 45 names released without amounts",
            "FTF": "Only White House releases",
            "LIBF": "No donor filings; no IRS return found",
            "DJTF": "990-PF Schedule B public; tax years 2010–2013 parsed; 2014–2019 not retrieved (ProPublica PDF 403)",
            "SAG": "501(c)(4), donors not disclosed; $275M raised in 2024; $27.7M known from other filings"}
ST = {"controlled": "Trump-controlled", "directed": "Trump-directed", "chaired": "Trump-chaired", "linked": "Trump-linked", "allied": "Allied, not controlled"}
def fm(v): return "—" if not v else ("$%.2fB" % (v / 1e9) if v >= 1e9 else "$%.2fM" % (v / 1e6) if v >= 1e6 else "$%sK" % format(round(v / 1e3), ","))
order = ["INA25", "INA17", "LIB", "LIBF", "BOP", "BALL", "F250", "KC", "TKCF", "TRN25", "FTF", "DJTF", "SAG"]
ent_rows = []; ent_detail = []
for e in order:
    x = P["ent"][e]
    ent_rows.append([S["ENODE"][e], ST[ENT[e]["status"]], fm(x["filed"]), fm(x["press"]), fm(x["settle"]), fm(x["pledged"]), str(x["named_undisclosed"]) if x["named_undisclosed"] else "—", f'{x["donors"]:,} ({x["onmap"]} on map)', REPORTED[e]])
    ent_detail.append({"lead": ST[ENT[e]["status"]], "title": ENT[e]["name"], "detail": "Control: " + ENT[e]["control"] + " Disclosure: " + ENT[e]["disclosure"] + " Sources: " + " ; ".join(ENT[e].get("control_src", []) + ENT[e].get("sources", []))})
EN = {"INA25": "2025 inaugural", "INA17": "2017 inaugural", "LIB": "Library", "BOP": "Board of Peace", "BALL": "Ballroom", "F250": "Freedom 250", "KC": "Kennedy Center", "TKCF": "Trump Kennedy Ctr Fdn", "TRN25": "Transition", "FTF": "Fostering the Future", "DJTF": "Trump Foundation", "SAG": "SAG (allied)", "LIBF": "Library Fund"}
def drow(r): return [r["node"], ", ".join(EN[e] for e in r["ents"]), fm(r["gave"]), fm(r["settle"]), fm(r["pledged"]), ", ".join(r["m4"]) or "—", str(len(r["firms"])) if r["firms"] else "—", ["High (filed)", "Medium (press or name match)", "Low"][r["conf"]]]
top = [drow(r) for r in P["top"][:40]]
m4 = [drow(r) for r in P["top_maga4"][:40]]
pl = [drow(r) for r in P["top_pledge"][:15]]
listed = [{"lead": x["status"], "title": x["name"], "detail": x["note"] + (" " + x["src"] if x.get("src") else "")} for x in REG["listed_only"]]
tags = [{"lead": "Tagged", "title": nm, "detail": tg} for _, nm, tg in S["tagged"]]
consts = ("const TV_ENT: (string | number)[][] = " + json.dumps(ent_rows, ensure_ascii=False) + ";\n" +
          "const TV_DET = " + json.dumps(ent_detail, ensure_ascii=False) + ";\n" +
          "const TV_TOP: (string | number)[][] = " + json.dumps(top, ensure_ascii=False) + ";\n" +
          "const TV_M4: (string | number)[][] = " + json.dumps(m4, ensure_ascii=False) + ";\n" +
          "const TV_PL: (string | number)[][] = " + json.dumps(pl, ensure_ascii=False) + ";\n" +
          "const TV_LIST = " + json.dumps(listed + tags, ensure_ascii=False) + ";\n")
rep("const CONF = [", consts + "const CONF = [")
lob_n, lob_v, m4_n, m4_v = P["n_lobby_clients"], P["gave_by_lobby_clients"], P["n_maga4"], P["gave_by_maga4"]
sec = '''      <Section heading="Trump-controlled nonprofits and vehicles" id="trump" caption="Added 2026-12-07. Each vehicle is a node (gold diamond in the Republican bubble; lean by control). Donors are tied to it with dated amounts that follow the time window; donors that are already on the map (clients, firms, foreign principals, committees) are linked by normalised name, so lobbying-client overlaps show when you select a vehicle. Search: Board of Peace, Trump Presidential Library, Trump Vance Inaugural, ballroom, Freedom 250, Kennedy Center.">
        <Text>{"Filed = amounts in filings (FEC Form 13, LD-203, 990-PF Schedule B, court records, company or White House statements). Press-reported = amounts only in news reports or leaked documents, drawn as medium-confidence ties (shown on selection, or with confidence set to + Medium). Pledges are announcements, not receipts. Named, no amount = donor named with the amount withheld, drawn as a tie with no dollars. Totals are not additive across columns: the library's $53M listed under Trump on the Florida filing may be the same money as the ABC, Meta and Paramount settlements."}</Text>
        <Table columns={["Vehicle", "Status", "Filed $", "Press-reported $", "Settlements $", "Pledged $", "Named, no amount", "Donors", "What is and isn't disclosed"]} align={["start", "start", "end", "end", "end", "end", "end", "end", "start"]} rows={TV_ENT.map((r: (string | number)[]) => [nameCell(NODES[r[0] as number]), ...r.slice(1).map((x: string | number) => String(x))])} />
        <Text>{`Overlap with lobbying clients: ${''' + json.dumps(f"{lob_n} donors") + '''} to these vehicles are also lobbying clients of firms on the map (LD-2, all years), giving ${''' + json.dumps(fm(lob_v)) + '''} in gifts and settlements; ${''' + json.dumps(f"{m4_n}") + '''} of them, ${''' + json.dumps(fm(m4_v)) + '''}, are clients of Ballard, Checkmate, Miller or Continental since November 2024. Full lists: v12/evidence/overlap_*.csv in the repo.`}</Text>
          <Section heading="Top donors (gifts and settlements, all time)"><Table columns={["Donor", "Vehicles", "Gave", "Settlement", "Pledged", "MAGA-4 firm clients of", "Map firms (LD-2)", "Confidence"]} align={["start", "start", "end", "end", "end", "start", "end", "start"]} rows={TV_TOP.map((r: (string | number)[]) => [nameCell(NODES[r[0] as number]), ...r.slice(1).map((x: string | number) => String(x))])} /></Section>
          <Section heading="Donors who are clients of Ballard, Checkmate, Miller or Continental"><Table columns={["Donor", "Vehicles", "Gave", "Settlement", "Pledged", "MAGA-4 firms", "Map firms (LD-2)", "Confidence"]} align={["start", "start", "end", "end", "end", "start", "end", "start"]} rows={TV_M4.map((r: (string | number)[]) => [nameCell(NODES[r[0] as number]), ...r.slice(1).map((x: string | number) => String(x))])} /></Section>
          <Section heading="Largest pledges (announced or press-reported, not receipts)"><Table columns={["Pledger", "Vehicles", "Gave", "Settlement", "Pledged", "MAGA-4 firms", "Map firms (LD-2)", "Confidence"]} align={["start", "start", "end", "end", "end", "start", "end", "start"]} rows={TV_PL.map((r: (string | number)[]) => [nameCell(NODES[r[0] as number]), ...r.slice(1).map((x: string | number) => String(x))])} /></Section>
        <Section heading="Control evidence and disclosure, by vehicle"><Rows rows={TV_DET} /></Section>
        <Section heading="Listed but not drawn, and existing nodes tagged"><Rows rows={TV_LIST} /></Section>
        <BulletList items={[
          "Undisclosed: Board of Peace (no accounting; pledges only), ballroom (Trust 990 Schedule B restricted; amounts only from a leaked spreadsheet), Kennedy Center and Trump Kennedy Center Foundation (Schedule B redacted; only LD-203 items), transition (names without amounts), library 2026 gifts (only LD-203 and press), Securing American Greatness (c4; only other filers' disclosures), Freedom 250 (no amounts).",
          "Not retrieved: Trump Foundation 990-PFs for 2014–2019 (ProPublica PDFs returned 403); Florida FDACS Check-A-Charity did not respond; the New York charities registry has no scriptable access; California, DC and Virginia registries were not queried; no DOJ FARA filing naming the Board of Peace was found; IRS 8871/8872 do not apply (no 527 among these vehicles). Reuters (401), the Washington Post (paywall) and Politico (blocked) were read only through public reproductions; Oracle's and ExxonMobil's reported Freedom 250 amounts could not be verified and are left out.",
          "Matching: organisations by normalised name (legal suffixes, fka/dba and parentheticals removed) plus a short alias list for parent and subsidiary names (medium confidence); people only on a unique exact first and last name against lobbyists, and against members only with a Washington or home-state address (medium). Foreign governments link to their embassy's FARA principal node. 2017 and Trump Foundation ties are outside the default window (from 2024-10); set All time to see them.",
        ]} />
      </Section>

      <Section heading="How the map is laid out and dated" id="method">'''
rep('      <Section heading="How the map is laid out and dated" id="method">', sec)
rep('          { lead: "Dates", title: "Data as of December 1, 2026"', '          { lead: "Trump vehicles", title: "Added 2026-12-07: 13 vehicles and 1,572 donor nodes", detail: "Sources: FEC Form 13 (2017 and 2025 inaugurals), LD-203 honorary and library items 2016–2026, IRS 990/990-PF via ProPublica and IRS e-file XML, Florida filings via Public Citizen, Board of Peace releases, White House releases, court records and press. Donor names withheld by filers are marked, not guessed." },\n          { lead: "Dates", title: "Data as of December 1, 2026"')
DST.write_text(t)
for bad in ("eval(", "new Function", "setTimeout(\"", "setInterval(\"", "setTimeout('", "setInterval('"):
    assert bad not in t, bad
print(DST, DST.stat().st_size)
