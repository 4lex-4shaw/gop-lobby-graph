#!/usr/bin/env python3
"""page_v11 (map v14), step 1: v12/page_v9 + Trump crypto ventures (kind T vehicles, kind Y investors/partners, tie types 61-68
in a new family "Trump crypto ventures"), TVZ details, and a new page section. The policy timeline is added afterwards by
../timeline_events/build_v13.sh (as for v13)."""
import sys, json, re, glob
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "v8"))
import pack_page
SRC = HERE.parent / "v12" / "page_v9.canvas.tsx"
DST = HERE / "work" / "page_v11_pre.canvas.tsx"
OUT = HERE / "out"
tmp = HERE / "work" / "page_packed.tsx"
pack_page.pack(SRC, OUT, tmp)
t = tmp.read_text()
def rep(old, new, n=1):
    global t
    c = t.count(old)
    assert c == n, (c, old[:120])
    t = t.replace(old, new)
m1 = re.search(r"const LEVZ0 = ", t); m2 = re.search(r"const TVZ = [^;]+;", t)
t = t[:m1.start()] + pack_page.chunked_consts("LEVZ", (OUT / "lev.txt").read_bytes()) + "\n" + pack_page.chunked_consts("TVZ", (OUT / "tv.txt").read_bytes()) + t[m2.end():]
TYN = json.loads((OUT / "ty_new.json").read_text())
rep('"Trump vehicle → host or processing org|4|"].map((s: string) => s.split("|"));',
    '"Trump vehicle → host or processing org|4|", ' + ", ".join(json.dumps(x, ensure_ascii=False) for x in TYN) + '].map((s: string) => s.split("|"));')
rep('"Ethics & travel", "Social"];', '"Ethics & travel", "Social", "Trump crypto ventures"];')
rep('"#8C564B", "#A55194"];', '"#8C564B", "#A55194", "#B8860B"];')
rep('D: "Donor to a Trump vehicle" };', 'D: "Donor to a Trump vehicle", Y: "Investor, partner or insider in a Trump crypto venture" };')
rep('const KORD = "MLKSCNFRAHWUBPVTD";', 'const KORD = "MLKSCNFRAHWUBPVTDY";')
rep('T: 4, D: 4, H: 5,', 'T: 4, D: 4, Y: 9, H: 5,')
rep('[7, [["d", "Travel sponsor"]]], [8, []]];', '[7, [["d", "Travel sponsor"]]], [8, []], [9, [["d", "Investor, partner or insider in a Trump crypto venture"]]]];')
rep('<Button label="Outside money" onClick={() => preset([4])} />', '<Button label="Outside money" onClick={() => preset([4])} />\n          <Button label="Trump crypto" onClick={() => preset([9])} />')
rep('  if (n.k === "D") return [P("Type", n.sub)', '  if (n.k === "Y") return [P("Type", n.sub), P("Party lean", "Unknown (no lean evidence)"), P("Put into Trump crypto ventures (tokens, equity or deals; filed and press)", usd(mv(n, 0) * 1000))];\n  if (n.k === "D") return [P("Type", n.sub)')
rep('const DATING: string[][] = [', 'const DATING: string[][] = [\n  ["Trump crypto ventures: token buys, deals, proceeds and roles (added 2026-12-08)", "Purchase or agreement date in the filing, complaint or report; OGE 278e calendar year; leaderboard cut-off 2025-05-12", "Dated by month; OGE proceeds are spread over their calendar year; roles run from the date they began; no-dollar ties follow the window by their date."],')
S = json.loads((OUT / "build_stats.json").read_text()); P = json.loads((OUT / "page_tables.json").read_text())
REG = json.loads(open(sorted(glob.glob(str(HERE / "registry" / "crypto_entities_*.json")))[-1]).read())
NODE = S["NODE"]; nT, nY = S["new_T"], S["new_Y"]; nTies = len(REG["ties"])
rep('{ value: "13", label: "Trump vehicles added"', '{ value: "' + str(nT) + '", label: "Trump crypto vehicles added", detail: "WLF and USD1, $TRUMP, $MELANIA and the Trump entities behind them; ' + f"{nY} investor, partner, insider and holder nodes; {nTies} sourced ties" + '" },\n          { value: "13", label: "Trump vehicles added"')
rep('          { lead: "Trump vehicles", title:', '          { lead: "Trump crypto", title: "Added 2026-12-08: ' + f"{nT} crypto vehicles, {nY} investor and partner nodes, {nTies} ties" + '", detail: "Sources: SEC filings (Form D, 8-K, 10-K, 10-Q, 6-K, DEF 14A, S-1), Trump\'s OGE 278e for calendar 2024 and 2025, court complaints (N.D. Cal., S.D.N.Y.), WLF\'s Gold Paper and Token Transparency Filing, the official $TRUMP dinner list, and press. Wallets are named only with public attribution." },\n          { lead: "Trump vehicles", title:')
rep('{ label: "Layout and dates", id: "method" }', '{ label: "Trump vehicles", id: "trump" }, { label: "Trump crypto ventures", id: "crypto" }, { label: "Layout and dates", id: "method" }')
def fm(v): return "—" if not v else ("$%.2fB" % (v / 1e9) if v >= 1e9 else "$%.2fM" % (v / 1e6) if v >= 1e6 else "$%sK" % format(round(v / 1e3), ","))
CL = {"filed": "Filed or official", "onchain": "On-chain attributed", "press": "Press-reported", "alleged": "Allegation"}
VEH = {v["id"]: v for v in REG["vehicles"]}
NM = {v["id"]: v["name"] for v in REG["vehicles"]}; NM.update({n["id"]: n["name"] for n in REG["nodes"]})
SHORT = {"WLF": "WLF", "USD1": "USD1", "TRUMP": "$TRUMP", "MELANIA": "$MELANIA", "DTMD": "DT Marks DEFI", "DTSC": "DT Marks SC", "CIC": "CIC Digital", "MKT": "MKT World", "ALT5": "ALT5 Sigma"}
TRUMPSTAKE = {"WLF": "DT Marks DEFI 38.25% of WLF Holdco; 75% of net protocol revenue; 22.5B WLFI", "USD1": "DT Marks SC 38.25% of Stablecoin Holdco", "TRUMP": "CIC Digital and Fight Fight Fight own 80% of supply (3-year unlock)",
              "MELANIA": "MKT World owns the site and marks and takes a fee per coin sold", "DTMD": "DTTM Operations (Trump) 69%, Trump family 30%", "DTSC": "DTTM Operations (Trump) 69%, Trump family 30%",
              "CIC": "100% Donald J. Trump Revocable Trust", "MKT": "Spouse asset on Trump's OGE 278e"}
ov = {r["key"]: r for r in P["rows"]}
vrows = []
for vid in ["WLF", "USD1", "TRUMP", "MELANIA", "DTMD", "DTSC", "CIC", "MKT"]:
    ins = [x for x in REG["ties"] if x["tgt"] == vid and x["ty"] in ("BUY", "DEAL") and x["amount"] and not (vid == "WLF" and x["src"] == "SUN")]
    filed = sum(x["amount"] for x in ins if x["conf"] == "filed"); press = sum(x["amount"] for x in ins if x["conf"] != "filed")
    proc = sum(x["amount"] for x in REG["ties"] if x["src"] == vid and x["ty"] == "PROC")
    n = len({x["src"] if x["tgt"] == vid else x["tgt"] for x in REG["ties"] if vid in (x["src"], x["tgt"])})
    vrows.append([NODE[vid], VEH[vid]["status"], TRUMPSTAKE[vid], fm(filed), fm(press), fm(proc), str(n)])
inv = []
for x in REG["ties"]:
    if x["ty"] in ("BUY", "DEAL") and x["amount"]:
        o = ov.get(x["src"], {})
        lob = []
        if o.get("maga4"): lob.append("MAGA-4: " + ", ".join(o["maga4"]))
        if o.get("map_firms"): lob.append(f"{len(o['map_firms'])} map firms")
        elif o.get("ld2_registrants"): lob.append("LD-2: " + ", ".join(list(o["ld2_registrants"])[:2]).title())
        inv.append([NODE[x["src"]], SHORT.get(x["tgt"], NM.get(x["tgt"], x["tgt"])), "$" + format(round(x["amount"]), ","), x["date"].replace("~", " to "), CL[x["conf"]], "; ".join(lob) or "—"])
inv.sort(key=lambda r: -int(r[2][1:].replace(",", "")))
lb = []
for r, u, w, cur, tw, nid in REG["leaderboard"]:
    k = nid or f"LB{r:02d}"
    att = {"SUN": "Justin Sun (own posts; Arkham/Nansen)", "MEMECORE": "MemeCore (own posts; Nansen)", "EV": "Self-identified, unconfirmed", "HYPER": "Hyperithm, CEO Sangrok Oh (press)", "XIA": "Sheldon Xia, BitMart (self-identified; rank inferred)", "OGLE": "Ogle, Glue founder (told Decrypt)"}.get(nid, "Unattributed")
    lb.append([str(r), NODE[k], u, w, format(round(cur), ","), format(round(tw), ","), att])
rl = []
for x in REG["ties"]:
    if x["ty"] in ("PLAN", "ALLEG", "G13") or (x["ty"] == "DEAL" and not x["amount"]):
        lead = {"PLAN": "Plan only", "ALLEG": "Allegation", "G13": "13G holder", "DEAL": "Partner"}[x["ty"]]
        rl.append({"lead": lead, "title": f"{NM.get(x['src'], REG['existing'].get(x['src'], [0, x['src']])[1])} → {SHORT.get(x['tgt'], NM.get(x['tgt']))}", "detail": x["basis"] + ". " + (x["note"] + " " if x["note"] else "") + REG["sources"][x["source"]]["url"]})
o = P
ovl = []
for r in P["rows"]:
    bits = []
    if r["maga4"]: bits.append(f"MAGA-4 client of {', '.join(r['maga4'])} (${r['maga4_income']:,.0f} LDA income since Nov 2024)")
    if r["map_firms"]: bits.append("map firms: " + ", ".join(r["map_firms"]))
    elif r["ld2_registrants"]: bits.append("LD-2 2023–26: " + ", ".join(f"{a.title()} (${b:,.0f})" for a, b in r["ld2_registrants"].items()) + (" (via TRON DAO and Tron entities)" if r["key"] == "SUN" else ""))
    if r["v12_donor"]: bits.append("v12 Trump-vehicle donor: " + ", ".join(f"{a} ${b:,.0f}" if b else f"{a} (named, no amount)" for a, b in r["v12_donor"].items()))
    if bits: ovl.append({"lead": SHORT.get(r["key"], ""), "title": r["name"], "detail": "; ".join(bits) + "."})
consts = ("const CR_VEH: (string | number)[][] = " + json.dumps(vrows, ensure_ascii=False) + ";\n" + "const CR_INV: (string | number)[][] = " + json.dumps(inv, ensure_ascii=False) + ";\n" +
          "const CR_LB: (string | number)[][] = " + json.dumps(lb, ensure_ascii=False) + ";\n" + "const CR_OTHER = " + json.dumps(rl, ensure_ascii=False) + ";\n" + "const CR_OV = " + json.dumps(ovl, ensure_ascii=False) + ";\n")
rep("const CONF = [", consts + "const CONF = [")
sec = '''      <Section heading="Trump crypto ventures" id="crypto" caption="Added 2026-12-08. Gold diamonds in the Republican bubble; investors, partners and holders are Y nodes. Use the Trump crypto button to show only these ties; set confidence to + Medium to see press-reported and on-chain ties.">
        <Text>{"World Liberty Financial (WLFI token and USD1 stablecoin), the $TRUMP memecoin and the $MELANIA memecoin are drawn as Trump vehicles together with the Trump-owned companies that hold the family's stakes. Amounts are what buyers paid, what deals were worth, or what Trump entities reported receiving on the OGE 278e. They are not additive across rows: Justin Sun's $45M is inside the $550M of public-round sales, and the 278e proceeds come out of investors' payments. The $635M shown for $TRUMP is CIC Digital's 2025 royalty line, which covers Trump NFTs and meme coins together."}</Text>
        <Table columns={["Vehicle", "Status", "Trump stake or control", "Money in, filed", "Money in, press", "Proceeds to Trump entities (OGE)", "Ties"]} align={["start", "start", "start", "end", "end", "end", "end"]} rows={CR_VEH.map((r: (string | number)[]) => [nameCell(NODES[r[0] as number]), ...r.slice(1).map((x: string | number) => String(x))])} />
        <Section heading="Investors and deals with dollar amounts"><Table columns={["Investor or partner", "Venture", "Amount", "Date", "Confidence", "Lobbying overlap"]} align={["start", "start", "end", "start", "start", "start"]} rows={CR_INV.map((r: (string | number)[]) => [nameCell(NODES[r[0] as number]), ...r.slice(1).map((x: string | number) => String(x))])} /></Section>
        <Section heading="$TRUMP dinner leaderboard, top 25 (2025-05-12 cut-off)"><Table columns={["Rank", "Node", "Username", "Wallet", "$TRUMP held", "Time-weighted", "Attribution"]} align={["end", "start", "start", "start", "end", "end", "start"]} rows={CR_LB.map((r: (string | number)[]) => [String(r[0]), nameCell(NODES[r[1] as number]), ...r.slice(2).map((x: string | number) => String(x))])} /></Section>
        <Section heading="Overlap with lobbying clients and v12 donors"><Rows rows={CR_OV} /></Section>
        <Section heading="Partners, 5% holders, plans and allegations"><Rows rows={CR_OTHER} /></Section>
        <BulletList items={[
          "Confidence: filed or official = SEC filings, Trump's OGE 278e, a party's own court filing, or WLF's Gold Paper, disclosures and Token Transparency Filing (high, drawn); on-chain attributed = the official $TRUMP dinner list plus the holder's own statement or public Arkham/Nansen labels (medium); press-reported (medium); allegations in pending civil suits (low, labelled as not proven).",
          "Wallets are named only when the holder or a credible outlet identified them; every other leaderboard wallet stays an unattributed wallet node, and ranks 26–220 are one aggregate node. No face or image matching was used.",
          "Conflicts kept, not resolved: Justin Sun's complaint says he paid $45M (press said $75M); ALT5's tranche 2 is 3,533,585,650 WLFI in the 10-K and 3,584,000,000 in the 10-Q; WLF Holdco stake 75% (end-2024), about 40% (June 2025), 38.25% (OGE, calendar 2025).",
          "Not counted: the 278e wallet lines holding WLF token-sale proceeds (they may overlap line 124.3); MKT World's NFT and collectible license income (not attributed to $MELANIA); Chainalysis's $320M fee estimate for $TRUMP; plans by GD Culture, Addentax, Newsmax and Fight Fight Fight that show no purchase.",
          "Gaps: the full ranked list of 220 dinner qualifiers (script-rendered site, no archived data); Reuters (401), Bloomberg and Politico (403), the Washington Post and Forbes (paywall or 403) were read only through search summaries or other outlets; buyers in WLF's public rounds and Stablecoin Holdco's new members are not named in any filing found.",
        ]} />
      </Section>

      <Section heading="How the map is laid out and dated" id="method">'''
rep('      <Section heading="How the map is laid out and dated" id="method">', sec)
DST.parent.mkdir(parents=True, exist_ok=True)
DST.write_text(t)
for bad in ("eval(", "new Function", "setTimeout(\"", "setInterval(\"", "setTimeout('", "setInterval('"):
    assert bad not in t, bad
print(DST, DST.stat().st_size)
