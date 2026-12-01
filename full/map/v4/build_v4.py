import json,re
s=open('base_v3.tsx').read()
P=lambda f: open(f).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a[:90],s.count(a)); s=s.replace(a,b)
L=json.load(open('map_v4_layout.json')); dt=open('dated_enc.txt').read().split(' ')
n=len(dt); ch=[' '.join(dt[k*n//4:(k+1)*n//4]) for k in range(4)]
bub=L['bub']; B='{ '+', '.join(f'{c}: [{round(v[0])}, {round(v[1])}, {round(v[2])}, {round(v[3])}]' for c,v in bub.items())+' }'
# imports
rep('Segmented, Select, Toggle, Input, Button, TableOfContents, useGrokTheme, useState, useRef, useEffect } from "grok/canvas";','Segmented, Select, Toggle, Input, Button, TableOfContents, BulletList, useGrokTheme, useState, useRef, useEffect, useMemo } from "grok/canvas";')
# data: drop IXP (positions now come from LAY), add LAY, DT0-3, BUB
ixp=re.search(r'^const IXP = "[^"]*";\n',s,re.M).group(0)
rep(ixp, f'const LAY = "{L["lay"]}";\n'+''.join(f'const DT{k} = "{c}";\n' for k,c in enumerate(ch))+f'const BUB: Record<string, number[]> = {B};\n')
rep('sc: number; m: number[]; d: boolean; px: boolean };','sc: number; m: number[]; d: boolean; px: boolean; mon: number; cls: string; ln: number | null };')
rep('type Ed = { s: number; t: number; ty: number; v: number; c: number };','type Ed = { s: number; t: number; ty: number; v: number; c: number; i: number };')
rep('d: a[4] !== "", px: a[4] !== "" }; });','d: a[4] !== "", px: a[4] !== "", mon: 0, cls: "x", ln: null }; });')
old=re.search(r'^IXP\.split.*\n',s,re.M).group(0)
rep(old,'LAY.split(" ").forEach((t: string, i: number) => { const a = t.split("."); const n = NODES[i]; if (!n || a.length < 4) return; n.x = parseInt(a[0], 36) / 2; n.y = parseInt(a[1], 36) / 2; n.mon = parseInt(a[2], 36) * 100; n.cls = a[3][0]; n.ln = a[3].length > 1 ? parseInt(a[3].slice(1), 36) / 50 - 1 : null; n.px = true; });\n')
rep('c: a[4] ? Number(a[4]) : 0 }; })','c: a[4] ? Number(a[4]) : 0, i: 0 }; })')
rep('const ALLE: Ed[] = EDGES.concat(XEDGES);','''const ALLE: Ed[] = EDGES.concat(XEDGES);
ALLE.forEach((e: Ed, i: number) => { e.i = i; });
type Dt = { k: string; m: number[]; v: number[]; r0: number; r1: number };
const MA = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!#$%&()*+-;<";
const PLEN: Record<string, number> = { Q: 3, H: 6, Y: 12, C: 24 };
const DATED = new Map<number, Dt>();
[DT0, DT1, DT2, DT3].join(" ").split(" ").forEach((t: string) => {
  const mm = /^([0-9a-z]+)(.)(.*)$/.exec(t);
  if (!mm) return;
  const i = parseInt(mm[1], 36);
  if (mm[2] === "~") { DATED.set(i, { k: "~", m: [], v: [], r0: MA.indexOf(mm[3][0]), r1: MA.indexOf(mm[3][1]) }); return; }
  const m: number[] = [];
  const v: number[] = [];
  mm[3].split(",").forEach((p: string) => { m.push(MA.indexOf(p[0])); v.push(parseInt(p.slice(1), 36)); });
  DATED.set(i, { k: mm[2], m, v, r0: m[0], r1: Math.min(71, m[m.length - 1] + (PLEN[mm[2]] || 1) - 1) });
});
const MONTHS: string[] = Array.from({ length: 72 }, (_x: unknown, i: number) => `${2021 + Math.floor(i / 12)}-${String((i % 12) + 1).padStart(2, "0")}`);
const winVal = (e: Ed, w0: number, w1: number): number => {
  const d = DATED.get(e.i);
  if (!d || (w0 <= 0 && w1 >= 71)) return e.v;
  if (d.k === "~") return d.r1 >= w0 && d.r0 <= w1 ? e.v : 0;
  const L = PLEN[d.k] || 1;
  let s = 0;
  for (let j = 0; j < d.m.length; j++) { const a = Math.max(w0, d.m[j]); const b = Math.min(w1, d.m[j] + L - 1); if (b >= a) s += (d.v[j] * (b - a + 1)) / L; }
  return s;
};
const dateNote = (e: Ed): string => { const d = DATED.get(e.i); if (!d) return "Undated"; const span = d.r0 === d.r1 ? MONTHS[d.r0] : `${MONTHS[d.r0]} to ${MONTHS[d.r1]}`; return d.k === "~" ? `Span ${span}` : d.k === "A" ? `${span} (approx.)` : d.k === "D" ? span : `${span} (spread)`; };
const MONMAX = Math.max(...NODES.map((n: Nd) => n.mon));''')
# radius by money
rep('function radius(n: Nd, by: string): number {\n','function radius(n: Nd, by: string): number {\n  if (by === "money") return 1.8 + 8.2 * Math.pow(Math.max(0, Math.min(1, (Math.log10(1 + n.mon) - 3) / (Math.log10(1 + MONMAX) - 3))), 1.3);\n')
rep(P('parts/top.tsx').rstrip('\n'), P('parts/top.tsx').rstrip('\n')+'\n'+P('p4/top_extra.tsx').rstrip('\n'))
# svg
a=s.index('function NetworkSvg('); b=s.index('\nfunction props(')
s=s[:a]+P('p4/svg.tsx')+s[b:]
# state
rep('  const [by, setBy] = useState<string>("dc");\n','  const [by, setBy] = useState<string>("money");\n  const [wp, setWp] = useState<string>("all");\n  const [wFrom, setWFrom] = useState<string>("2021-01");\n  const [wTo, setWTo] = useState<string>("2026-12");\n  const [lowSel, setLowSel] = useState<boolean>(true);\n')
rep(P('parts/logic.tsx'),P('p4/logic.tsx'))
rep('  const nIdx = NODES.filter((n: Nd) => !n.d).length;\n','  const nIdx = NODES.filter((n: Nd) => !n.d).length;\n  const clsCount = { d: NODES.filter((n: Nd) => n.cls === "d").length, r: NODES.filter((n: Nd) => n.cls === "r").length, x: NODES.filter((n: Nd) => n.cls === "x").length };\n')
# UI
rep('<Select label="Size L, M, K by" value={by} onChange={(v: string) => setBy(v)} options={[{ value: "dc", label: "Cross-layer score" }, { value: "money", label: "Money score (lobbyists)" }]} />','<Select label="Size nodes by" value={by} onChange={(v: string) => setBy(v)} options={[{ value: "money", label: "Money involved" }, { value: "dc", label: "Cross-layer score" }]} />')
um=P('parts/ui_matches.tsx')
um2=um.replace('            {cl < 2 && selAll.some((e: Ed) => e.c > cl) ? <Button label="Include medium and low ties" onClick={() => setConf("2")} /> : null}\n','            <Toggle label="Show lower-confidence ties of the selection" value={lowSel} onChange={(v: boolean) => setLowSel(v)} />\n')
assert um2!=um
rep(um, P('p4/ui_window.tsx')+um2+P('p4/ui_money.tsx'))
rep('edges={drawEdges} shown={shown} sels={sels} lit={lit} hi={hiE} owner={owner}','edges={drawEdges} shown={shown} sels={sels} lit={lit} hi={hiE} below={below} ev={ev} owner={owner}')
rep('Ties and entities share one colour per layer family, and people are filled by party; solid lines are high confidence, long dashes medium, short dashes low.','Democrats sit in the left bubble and Republicans in the right, with independents, mixed-lean and non-partisan entities in the middle band (see How the map is laid out and dated); node size is money involved. Ties and entities share one colour per layer family, and people are filled by party; solid lines are high confidence, long dashes medium, short dashes low. When entities are selected their ties are drawn bold above everything else; ties below the confidence filter are drawn faded with even dashes.')
rep('{selN.d ? null : <Callout lead="Indexed only">{selN.px ? "This entity is not part of the default map. While it is selected it is drawn beside its neighbours with its capped ties; the totals below come from the full dataset." : "This entity is not drawn and has no ties in the map data. The totals below come from the full dataset."}</Callout>}',
    '{selN.d ? null : <Callout lead="Indexed only">{XEDGES.some((e: Ed) => e.s === selN.i || e.t === selN.i) ? "This entity is not part of the default map. While it is selected it is drawn in its place in the layout with its capped ties; the totals below come from the full dataset and are all-time." : "This entity has no ties in the map data. It is shown in its place in the layout while selected; the totals below come from the full dataset and are all-time."}</Callout>}')
rep('heading={`${f}: ${fe.length} drawn ties`}','heading={`${f}: ${fe.length} ties, ${winLabel}`}')
rep('<Table columns={["Connected to", "Kind", "Party or lean", "Tie", "Value", "Confidence"]} align={["start", "start", "start", "start", "end", "start"]}','<Table columns={["Connected to", "Kind", "Party or lean", "Tie", "Value", "Confidence", "Dates"]} align={["start", "start", "start", "start", "end", "start", "start"]}')
rep('TY[e.ty][0], fmtV(e), CONF[e.c]]; })} />','TY[e.ty][0], fmtE(e), CONF[e.c], dateNote(e)]; })} />')
rep('<Table columns={["Connected to", "Kind", "Layer", "Tie", "Value", "Confidence", "Also tied to"]} align={["start", "start", "start", "start", "end", "start", "start"]}','<Table columns={["Connected to", "Kind", "Layer", "Tie", "Value", "Confidence", "Dates", "Also tied to"]} align={["start", "start", "start", "start", "end", "start", "start", "start"]}')
rep('TY[e.ty][0], fmtV(e), CONF[e.c], also]; })} />','TY[e.ty][0], fmtE(e), CONF[e.c], dateNote(e), also]; })} />')
rep('<Text>Drawn ties are capped per entity (see Drawn vs indexed); the property totals above are complete.</Text>','<Text>{`Drawn ties are capped per entity (see Drawn vs indexed). Tie values are for ${winLabel}; the property totals above are complete and all-time.`}</Text>')
rep('caption={`Indexed entities can be searched and opened in the sphere panel with full totals. ${nPlaced} of the ${nIdx} indexed entities have ties in the map data (capped at 6 per tie type) and are drawn beside their neighbours while selected; the other ${nIdx - nPlaced} have none.`}',
    'caption={`Indexed entities can be searched and opened in the sphere panel with full totals. Every entity has a place in the partisan layout; indexed ones are drawn only while selected. ${nPlaced} of the ${nIdx} indexed entities have ties in the map data (capped at 6 per tie type); the other ${nIdx - nPlaced} have none.`}')
rep('      <Section heading="Drawn vs indexed" id="drawn"', P('p4/method.tsx')+'      <Section heading="Drawn vs indexed" id="drawn"')
rep('{ label: "Influence map", id: "map" }, { label: "Drawn vs indexed", id: "drawn" }','{ label: "Influence map", id: "map" }, { label: "Layout and dates", id: "method" }, { label: "Drawn vs indexed", id: "drawn" }')
rep('"https://github.com/4lex-4shaw/gop-lobby-graph",','"https://github.com/4lex-4shaw/gop-lobby-graph",')
open('v4.tsx','w').write(s)
print(len(s), len(s.encode()), s.count('fmtV('))
