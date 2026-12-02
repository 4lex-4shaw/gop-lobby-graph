#!/usr/bin/env python3
"""Build page_v6.canvas.tsx from v8/page_v5.canvas.tsx: repack v9 data and apply UI edits."""
import sys, re
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "v8"))
import pack_page
SRC = HERE.parent / "v8" / "page_v5.canvas.tsx"
DST = HERE / "page_v6.canvas.tsx"
tmp = HERE / "out" / "page_packed.tsx"
pack_page.pack(SRC, HERE / "out", tmp)
t = tmp.read_text()

def rep(old, new, n=1):
    global t
    c = t.count(old)
    assert c == n, (c, old[:90])
    t = t.replace(old, new)

def rep_between(a, b, new):
    global t
    i = t.index(a); assert t.count(a) == 1, a[:60]
    j = t.index(b, i) + len(b)
    t = t[:i] + new + t[j:]

# --- imports
rep('import type { PointerEvent, ReactNode } from "grok/canvas";', 'import type { PointerEvent, ReactNode, KeyboardEvent } from "grok/canvas";')

# --- kinds, colours, legend, types
rep('U: "Caucus", B: "Bundler" };\nconst KORD = "MLKSCNFRAHWUB";',
    'U: "Caucus", B: "Bundler", P: "Consultant or official", V: "Consultant or vendor firm" };\nconst KORD = "MLKSCNFRAHWUBPV";')
rep('const KFAM: Record<string, number> = { C: 0, B: 0, K: 1,', 'const KFAM: Record<string, number> = { C: 0, B: 0, K: 1, V: 1, P: 1,')
rep('n.k === "L" || n.k === "M" ? PARTY_COL', 'n.k === "L" || n.k === "M" || n.k === "P" ? PARTY_COL')
rep('[1, [["t", "Client or company"]]]', '[1, [["t", "Client or company"], ["d", "Consultant or vendor firm"], ["c", "Consultant or official"]]]')
rep('"Firm → PAC|0|$", "Committee assignment|5|"].map(', '"Firm → PAC|0|$", "Committee assignment|5|", "Payment to vendor, consultant or staff (FEC)|0|$", "Person at firm (FEC employer, FARA, firm site)|1|", "Individual → PAC or committee (FEC)|0|$"].map(')
rep('  ["Undated", "PAC officer,',
    '  ["Payments to consultants and vendors; individuals\' gifts to committees (added 2026-12-02)", "FEC Schedule B disbursement date; Schedule A receipt date", "Summed by month. Memo rows and WinRed or ActBlue pass-through rows are left out; a gift to a member\'s own committee is a direct contribution (capped at $7,000 per item), any other committee is an individual → committee tie."],\n'
    '  ["Person at firm", "First to last FEC row naming the employer; FARA registration to termination", "Kept when the span overlaps the window."],\n'
    '  ["Undated", "PAC officer,')

# --- module-level helpers (search normalisation, aliases, notes, firm links)
rep('const KORD = "MLKSCNFRAHWUBPV";', 'const KORD = "MLKSCNFRAHWUBPV";\n'
 + 'const ADDED: Record<string, string[]> = {\n'
 + '  "Susie Wiles": ["Added 2026-12-02 from filings already on the box; matched on name, place and employer only.", "FEC: itemized gifts and payments under Wiles, Susan / Wiles, Susie / Wiles Consulting in Ponte Vedra Beach, FL, kept when the employer is Ballard Partners, Right Coast Strategies, Wiles Consulting or self-employed, or the name carries her middle name Summerall; rows with no employer are medium confidence. WinRed and ActBlue pass-through rows are left out.", "FARA: Ballard Partners (registration 6415) filed a short form for agent Susan Wiles on 2019-01-22, terminated 2021-02-06. The FARA file\'s medium-confidence match to an LDA lobbyist at Mercury (2023–24) is not used.", "White House chief of staff from January 2025; the end in November 2026 comes from this project\'s family-ties notes (medium confidence)."],\n'
 + '  "Tony Fabrizio": ["Added 2026-12-02 from FEC filings. His own gifts are matched on name plus employer Fabrizio McLaughlin or Fabrizio Lee (Alexandria, VA). Other Anthony Fabrizios (Fabrizio Corporation, Burlington MA; Miami Beach FL rows with no employer) are left out.", "The firm\'s clients are tied to the firm, not to him: add Fabrizio, Lee & Associates to the selection to see them."],\n'
 + '  "Fabrizio, Lee & Associates": ["Added 2026-12-02: FEC Schedule B payments to Fabrizio Lee (all spellings, including Lee, Fabrizio) and its earlier name Fabrizio McLaughlin & Associates, 2009 to 2026-12-02. Fabrizio Ward is a different firm and is excluded. Memo and pass-through rows are left out; payments routed through other consultants are not counted."],\n'
 + '  "Right Coast Strategies": ["Added 2026-12-02: appears as Susie Wiles\' self-reported employer on FEC contribution rows, 2018 to 2024."],\n'
 + '};\n'
)

# after NODES/XEDGES exist: search index + firm links
rep('const TFAM = TY.map(', ''
 + 'const ALIAS: Record<string, string> = { "susie wiles": "susan wiles|susan s wiles|susan summerall wiles|wiles consulting", "tony fabrizio": "anthony fabrizio|anthony m fabrizio|anthony fabrizio jr", "fabrizio lee associates": "fabrizio lee|fabrizio mclaughlin|fabrizio mclaughlin associates|fabrizio lee and associates" };\n'
 + 'const normQ = (s: string): string => s.toLowerCase().replace(/&/g, " and ").replace(/[^a-z0-9]+/g, " ").replace(/ and /g, " ").replace(/\\s+/g, " ").trim();\n'
 + 'const NN: string[] = NODES.map((n: Nd) => normQ(n.name));\n'
 + 'const ALN: string[] = NODES.map((n: Nd, i: number) => "|" + (n.k === "P" || n.k === "V" ? (ALIAS[NN[i]] || "") : "") + "|");\n'
 + 'const HAY: string[] = NODES.map((n: Nd, i: number) => NN[i] + " " + normQ(n.sub || "") + " " + ALN[i].replace(/\\|/g, " "));\n'
 + 'const FIRM_OF = new Map<number, number[]>();\n'
 + 'XEDGES.forEach((e: Ed) => { if (e.ty !== 54) return; const a = FIRM_OF.get(e.t) || []; a.push(e.s); FIRM_OF.set(e.t, a); });\n'
 + 'const TFAM = TY.map(')

# --- NetworkSvg
rep('adj?: Map<number, Partial<Nd>> }) {\n  const { view, setView, edges, shown, sels, lit, hi, below, ev, owner, onSelect, by, theme, adj } = props;',
    'adj?: Map<number, Partial<Nd>>; focusMode?: boolean }) {\n  const { view, setView, edges, shown, sels, lit, hi, below, ev, owner, onSelect, by, theme, adj, focusMode } = props;')
rep('  const litNb = Array.from(lit).filter((i: number) => !isSel.has(i) && shownSet.has(i));',
    '  const litNb0 = Array.from(lit).filter((i: number) => !isSel.has(i) && shownSet.has(i));\n  const litNb = focusMode ? litNb0.sort((a: number, b: number) => NODES[b].mon - NODES[a].mon) : litNb0;')
rep('.slice(0, multi ? 80 : 61) : shownSorted.slice(-30);', '.slice(0, focusMode ? 48 : multi ? 80 : 61) : shownSorted.slice(-30);')
rep('  const shared = (i: number): boolean => (owner.get(i) || []).length > 1;\n  const labels',
    '  const shared = (i: number): boolean => (owner.get(i) || []).length > 1;\n  const sharedE = (e: Ed): boolean => multi && (shared(e.s) || shared(e.t));\n  const labels')
rep('    if (n.k === "L") shape = <circle', '    if (n.k === "L" || n.k === "P") shape = <circle')
rep('{(["D", "X", "R"] as string[]).map((c: string) => {', '{(focusMode ? ([] as string[]) : ["D", "X", "R"]).map((c: string) => {')
rep('strokeOpacity={below(e) ? 0.6 : 1} strokeWidth={Math.max(2.2, ew(e) * 1.9)} strokeDasharray',
    'strokeOpacity={below(e) ? 0.6 : multi && !sharedE(e) ? 0.75 : 1} strokeWidth={Math.max(2.2, ew(e) * 1.9) * (sharedE(e) ? 1.5 : 1)} strokeDasharray')
rep('      {labels.map((i: number) => {\n        const n = NODES[i];', '      {labels.map((i: number) => {\n        const n = pt(i);')

# --- props for added kinds
rep('  const lab: Record<string, string> = { N: "Flow total', '  if (n.k === "P" || n.k === "V") return [P("Role", n.sub), P("Party lean", LEAN[n.p]), P("Identity and sources", (ADDED[n.name] || []).join(" "))];\n  const lab: Record<string, string> = { N: "Flow total')

# --- App state and firm-mode selection fixes
rep('  const [sels, setSels] = useState<number[]>([]);\n', '  const [sels, setSels] = useState<number[]>([]);\n  const [focusOn, setFocusOn] = useState<boolean>(true);\n  const isSel = new Set<number>(sels);\n  const focusMode = focusOn && sels.length > 1;\n')
rep('const mapEnd = (i: number, e: Ed): number => (!firmMode || NODES[i].k !== "L") ? i :', 'const mapEnd = (i: number, e: Ed): number => (!firmMode || NODES[i].k !== "L" || isSel.has(i)) ? i :')
rep('  const multi = sels.length > 1;\n  const isSel = new Set<number>(sels);\n  const touch', '  const multi = sels.length > 1;\n  const touch')
rep('if (NODES[i].k === "L" && (rosterOf.has(i) || inHouse.has(i))) shownSet.delete(i);', 'if (NODES[i].k === "L" && !isSel.has(i) && (rosterOf.has(i) || inHouse.has(i))) shownSet.delete(i);')
rep('  const drawEdges = visEdges.concat(selTies.filter((e: Ed) => !visSet.has(e) && (NODES[e.s].px || firmMode) && (NODES[e.t].px || firmMode)));',
    '  const drawEdges = focusMode ? selTies.filter((e: Ed) => (NODES[e.s].px || firmMode) && (NODES[e.t].px || firmMode)) : visEdges.concat(selTies.filter((e: Ed) => !visSet.has(e) && (NODES[e.s].px || firmMode) && (NODES[e.t].px || firmMode)));')

# --- focus layout, after isShared
FOCUS = r'''  const isShared = (i: number): boolean => (owner.get(i) || []).length > 1;
  const nbMoney = new Map<number, number>();
  selTies.forEach((e: Ed) => { if (TY[e.ty][2] !== "$") return; const v = ev(e); [e.s, e.t].forEach((i: number) => { if (!isSel.has(i)) nbMoney.set(i, (nbMoney.get(i) || 0) + v); }); });
  const sharedTop = sharedIds.slice().sort((a: number, b: number) => (owner.get(b) || []).length - (owner.get(a) || []).length || (nbMoney.get(b) || 0) - (nbMoney.get(a) || 0) || NODES[a].name.localeCompare(NODES[b].name));
  const focusAdj: Map<number, Partial<Nd>> | undefined = focusMode ? (() => {
    const m = new Map<number, Partial<Nd>>();
    const S = sels.length;
    const groups = new Map<string, number[]>();
    owner.forEach((o: number[], i: number) => { const key = o.join("+"); const g = groups.get(key) || []; g.push(i); groups.set(key, g); });
    groups.forEach((g: number[]) => g.sort((a: number, b: number) => (nbMoney.get(b) || 0) - (nbMoney.get(a) || 0) || NODES[a].name.localeCompare(NODES[b].name)));
    let maxG = 1, maxShared = 0;
    groups.forEach((g: number[], key: string) => { if (g.length > maxG) maxG = g.length; if (key.indexOf("+") >= 0 && g.length > maxShared) maxShared = g.length; });
    const sp = Math.max(3.4, Math.min(12, 260 / Math.sqrt(maxG)));
    const rad = (n: number): number => sp * Math.sqrt(n + 0.5);
    const R0 = 60 + rad(maxShared);
    const CX = 500, CY = 350;
    const ang = sels.map((_s: number, k: number) => Math.PI + (2 * Math.PI * k) / S);
    const P0 = ang.map((a: number) => [CX + R0 * Math.cos(a), CY + R0 * 0.85 * Math.sin(a)]);
    sels.forEach((s: number, k: number) => m.set(s, { x: P0[k][0], y: P0[k][1] }));
    groups.forEach((g: number[], key: string) => {
      const ks = key.split("+").map((x: string) => Number(x));
      let cx = 0, cy = 0;
      if (ks.length === 1) {
        const k = ks[0];
        const d = rad(g.length) + 36;
        cx = P0[k][0] + Math.cos(ang[k]) * d; cy = P0[k][1] + Math.sin(ang[k]) * d * 0.85;
      } else {
        ks.forEach((k: number) => { cx += P0[k][0] / ks.length; cy += P0[k][1] / ks.length; });
        if (ks.length < S) { cx = CX + (cx - CX) * 1.5; cy = CY + (cy - CY) * 1.5; }
      }
      g.forEach((i: number, j: number) => { const r = rad(j); const a = j * 2.39996; m.set(i, { x: cx + r * Math.cos(a), y: cy + r * Math.sin(a) }); });
    });
    return m;
  })() : undefined;
  const adjAll = focusAdj || firmAdj;
  const ptOf = (i: number): Nd => { const a = adjAll && adjAll.get(i); return a ? ({ ...NODES[i], ...a } as Nd) : NODES[i]; };
'''
rep('  const isShared = (i: number): boolean => (owner.get(i) || []).length > 1;\n', FOCUS)
rep('    const ps = ids.map((i: number) => NODES[i]).filter((n: Nd) => n.px);', '    const ps = ids.map((i: number) => ptOf(i)).filter((n: Nd) => n.px);')
rep('  const fitSel = () => fitTo(sels.concat(Array.from(lit)));\n',
    '  const fitSel = () => fitTo(sels.concat(Array.from(lit)));\n'
    '  const wasFocus = useRef<boolean>(false);\n'
    '  useEffect(() => { if (focusMode) fitTo(sels.concat(Array.from(lit))); else if (wasFocus.current) setView(FULL); wasFocus.current = focusMode; }, [focusMode, sels.join(",")]);\n')
rep('theme={theme} adj={firmAdj} />', 'theme={theme} adj={adjAll} focusMode={focusMode} />')

# --- search
SEARCH = r'''  const qn = normQ(q);
  const qTok = qn.split(" ").filter((t: string) => t.length > 0);
  const rankOf = (n: Nd): number => { const nn = NN[n.i]; return (nn === qn ? 4 : ALN[n.i].indexOf("|" + qn + "|") >= 0 ? 3.8 : nn.startsWith(qn) ? 2 : nn.indexOf(qn) >= 0 ? 1 : 0) + (n.k === "R" ? 0.5 : n.k === "P" || n.k === "V" ? 0.6 : 0); };
  const allMatches = qn.length >= 2 ? NODES.filter((n: Nd) => { const h = HAY[n.i]; return qTok.every((t: string) => h.indexOf(t) >= 0); }).sort((a: Nd, b: Nd) => rankOf(b) - rankOf(a) || b.sc - a.sc) : [];
  const matches = allMatches.slice(0, 40);
  const addNode = (i: number) => { setHl("all"); setSels(sels.indexOf(i) >= 0 ? sels : sels.concat([i])); };
  const onSearchKey = (e: KeyboardEvent<HTMLDivElement>) => { if (e.key !== "Enter" || e.nativeEvent.isComposing) return; if (matches.length > 0) { addNode(matches[0].i); setQ(""); } };
  const selectAll = () => { setHl("all"); setSels(sels.concat(matches.map((n: Nd) => n.i).filter((i: number) => sels.indexOf(i) < 0))); };
'''
rep_between('  const qq = q.trim().toLowerCase();\n', '  const selectAll = () => { setHl("all"); setSels(sels.concat(matches.map((n: Nd) => n.i).filter((i: number) => sels.indexOf(i) < 0))); };\n', SEARCH)

rep('<div style={{ minWidth: 200, flex: "1 1 200px" }}><Input label="Search any entity (drawn or indexed)" value={q} onChange={(v: string) => setQ(v)} placeholder="e.g. Breaux, Cornyn, Fairshake, Qatar" /></div>',
    '<div style={{ minWidth: 200, flex: "1 1 200px" }} onKeyDown={onSearchKey}><Input label="Search people or entities; Enter adds the top match" value={q} onChange={(v: string) => setQ(v)} placeholder="e.g. Ballard Partners, Susie Wiles, Tony Fabrizio" /></div>')
rep('Switch on as many as you like to map their ties together.`}</Text>', 'Click to switch on as many as you like, or press Enter to add the top match and keep searching; the selection stays while you search again.`}</Text>')
rep('<Button label="Clear selection" onClick={() => setSels([])} />', '<Button label="Clear all" onClick={() => setSels([])} />')
rep('            <Toggle label="Show lower-confidence ties of the selection"', '            <Toggle label="Focus selection (one cluster; needs 2+ selected)" value={focusOn} onChange={(v: boolean) => setFocusOn(v)} />\n            <Toggle label="Show lower-confidence ties of the selection"')

PANEL = r'''        {sels.some((s: number) => (FIRM_OF.get(s) || []).some((f: number) => !isSel.has(f))) ? (
          <div style={{ display: "flex", flexWrap: "wrap", gap: 8, alignItems: "center" }}>
            <span style={{ color: theme.text.secondary, fontSize: 13 }}>Add the firm behind a selected person to see its ties too:</span>
            {Array.from(new Set<number>(sels.reduce((acc: number[], s: number) => acc.concat(FIRM_OF.get(s) || []), [] as number[]))).filter((f: number) => !isSel.has(f)).map((f: number) => <Button key={f} label={`+ ${NODES[f].name}`} onClick={() => addNode(f)} />)}
          </div>
        ) : null}
        {multi ? (
          <div style={{ padding: "10px 16px", border: `1px solid ${theme.border.default}`, borderRadius: 12, fontSize: 13, color: theme.text.secondary }}>
            {sharedTop.length > 0 ? <span><span style={{ color: theme.text.primary, fontWeight: 600 }}>{`Shared by 2 or more selections (${sharedTop.length}): `}</span>{sharedTop.slice(0, 14).map((i: number) => `${NODES[i].name} ◆${(owner.get(i) || []).map((k: number) => k + 1).join("+")}`).join("; ")}{sharedTop.length > 14 ? `; and ${sharedTop.length - 14} more in the Combined sphere table below.` : "."}</span> : <span>{`No entity is tied to two or more of these ${sels.length} selections under the current filters and window. Add a firm or widen the window to look for overlap.`}</span>}
          </div>
        ) : null}
'''
anchor = '        {sels.length > 0 ? (\n          <div style={{ display: "flex", flexWrap: "wrap", gap: "10px 32px", alignItems: "flex-end", padding: "14px 18px"'
rep(anchor, PANEL + anchor)

rep('Drag to pan, and pinch or Ctrl/⌘ + scroll to zoom.', 'Drag to pan, and pinch or Ctrl/⌘ + scroll to zoom. Search covers every kind of entity; a click or Enter adds a result, and the selection stays as chips while you search again (Clear all empties it). With two or more selected, Focus selection (on by default) pulls the selection and all its direct ties into one cluster: selections sit in the centre, ties shared by two or more selections sit between them with thicker lines, and each selection’s own ties fan out beside it. Everything else is hidden.')
rep('          { lead: "Dates", title: "Data as of December 1, 2026"',
    '          { lead: "People", title: "Susie Wiles and Tony Fabrizio were added 2026-12-02 from FEC and FARA filings", detail: "They were not nodes before because the map\'s people are LDA lobbyists and members. Ties are payments, gifts, FARA registration and FEC-reported employers only; name matches were checked by place and employer. Fabrizio Ward, Fabrizio Corporation (MA) and other Anthony Fabrizios are excluded. Wiles\' FARA row\'s possible match to an LDA lobbyist at Mercury is unresolved and not used. Gifts to Matt Gaetz\' committee appear as a committee node because he is not a member node." },\n'
    '          { lead: "Dates", title: "Data as of December 1, 2026"')
DST.write_text(t)
print("wrote", DST, len(t.encode()))
