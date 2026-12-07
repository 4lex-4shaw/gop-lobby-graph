#!/usr/bin/env python3
"""page_v8 (map v11): v10/page_v7 + v11 data (evidence-based party lean), lean evidence in the details panel,
group-by-firm uses the precomputed firm lean, defaults: window from 2024-10, Lobbyist display = Group by firm."""
import sys, json, csv, base64, gzip
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "v8"))
import pack_page
SRC = HERE.parent / "v10" / "page_v7.canvas.tsx"
DST = HERE / "page_v8.canvas.tsx"
tmp = HERE / "out" / "page_packed.tsx"
pack_page.pack(SRC, HERE / "out", tmp)
t = tmp.read_text()
def rep(old, new, n=1):
    global t
    c = t.count(old)
    assert c == n, (c, old[:120])
    t = t.replace(old, new)
# lean evidence pack
lev = (HERE / "out" / "lev.txt").read_bytes()
rep("const LAYZ = LAYZ0;", "const LAYZ = LAYZ0;\n" + pack_page.chunked_consts("LEVZ", lev))
rep("const LAY = gunzipStr(LAYZ);", '''const LAY = gunzipStr(LAYZ);
const LEVM = new Map<number, string>();
gunzipStr(LEVZ).split("\\n").forEach((s: string) => { const k = s.indexOf("|"); if (k > 0) LEVM.set(parseInt(s.slice(0, k), 36), s.slice(k + 1)); });''')
# details panel: party lean + evidence for every kind that has it
rep("function props(n: Nd): { label: string; value: ReactNode }[] {", '''function props(n: Nd): { label: string; value: ReactNode }[] {
  const base = props0(n);
  const out = base.slice();
  if ("RKNBUCS".includes(n.k) && !base.some((x: { label: string }) => /lean/i.test(x.label))) out.splice(1, 0, { label: "Party lean", value: LEAN[n.p] || "Unknown" });
  const ev = LEVM.get(n.i);
  if (ev) out.push({ label: "Lean evidence", value: ev });
  return out;
}
function props0(n: Nd): { label: string; value: ReactNode }[] {''')
# group-by-firm: precomputed firm lean (full roster + PAC + employees), not a vote of map lobbyists
rep('''    const leanOf = (fi: number): string => {
      const c = firmLean.get(fi) || [0, 0, 0];
      const r = c[0], d = c[1], o = c[2];
      if (r >= 2 * (d + o) && r > 0) return "R";
      if (d >= 2 * (r + o) && d > 0) return "D";
      if (r > d * 1.5 && r > 0) return "R";
      if (d > r * 1.5 && d > 0) return "D";
      return r + d + o ? "M" : (NODES[fi].p || "U");
    };''', '''    const leanOf = (fi: number): string => NODES[fi].p === "R" || NODES[fi].p === "D" || NODES[fi].p === "M" ? NODES[fi].p : "U";''')
rep('''      if (!firmLean.has(i)) return;
      const p = leanOf(i);''', '''      const p = leanOf(i);''')
# defaults (Alex, 2026-12-07): window starts Oct 2024; group by firm
rep('const [wp, setWp] = useState<string>("all");', 'const [wp, setWp] = useState<string>("custom");')
rep('const [wFrom, setWFrom] = useState<string>("2009-01");', 'const [wFrom, setWFrom] = useState<string>("2024-10");')
rep('const [firmMode, setFirmMode] = useState<boolean>(false);', 'const [firmMode, setFirmMode] = useState<boolean>(true);')
# method text
rep("Firms sit in the partisan bubbles by the combined lean of their lobbyists, and node size uses combined money. ",
    "Firms sit in the partisan bubbles by their evidence-based lean (full LD-2 roster, firm PAC and employees; see How party lean is derived), and node size uses combined money. ")
rep('"Party: members and lobbyists use their recorded party or contribution lean; PACs, super PACs and bills use their recorded lean. Everything else is placed by its ties:',
    '"Party: members use their party; lobbyists, firms, committees, super PACs, nonprofits and 527s, clients and bundlers use the evidence-based lean described in How party lean is derived; bills use the sponsor\'s party. Entities with no lean evidence (agencies, congressional committees, foreign principals, caucuses, travel sponsors) are placed by their ties:')
S = json.loads((HERE / "evidence" / "lean_page_facts.json").read_text())
rows_js = json.dumps(S["table"], ensure_ascii=False)
rep('''      <Section heading="Outside-money coverage, 2010–2026" id="coverage">''', '''      <Section heading="How party lean is derived" id="lean">
        <Text>{"Every lean on the map now comes from filings, not from which list an entity was found on. Earlier versions set every lobbyist added from the top-300 Republican-connected list to Republican by default, and took a firm's lean in Group by firm from a vote of only the lobbyists who happened to be drawn on the map (so Covington & Burling showed Republican on 2 of 3 drawn lobbyists). Both rules are gone."}</Text>
        <BulletList items={LEAN_METHOD} />
        <Table columns={["Entity", "Lean", "R $", "D $", "Dollar R share", "Giver R share", "Roster lobbyists (R / D / mixed by own giving)", "Partisan givers"]} align={["start", "start", "end", "end", "end", "end", "start", "end"]} rows={LEAN_TABLE} />
        <Text>{LEAN_CHANGES}</Text>
      </Section>

      <Section heading="Outside-money coverage, 2010–2026" id="coverage">''')
rep("const CONF = [", "const LEAN_METHOD: string[] = " + json.dumps(S["method"], ensure_ascii=False) + ";\nconst LEAN_TABLE: string[][] = " + rows_js + ";\nconst LEAN_CHANGES = " + json.dumps(S["changes"], ensure_ascii=False) + ";\nconst CONF = [")
# firm mode: collapsed selection ties are new objects, so dedupe them against the visible edges by endpoint+type (fixes duplicate React keys)
rep("visEdges.concat(selTies.filter((e: Ed) => !visSet.has(e) && (NODES[e.s].px || firmMode) && (NODES[e.t].px || firmMode)));",
    "visEdges.concat(selTies.filter((e: Ed) => !visSet.has(e) && !visKey.has(e.s + \".\" + e.t + \".\" + e.ty) && (NODES[e.s].px || firmMode) && (NODES[e.t].px || firmMode)));")
rep("  const visSet = new Set<Ed>(visEdges);", "  const visSet = new Set<Ed>(visEdges);\n  const visKey = new Set<string>(visEdges.map((e: Ed) => e.s + \".\" + e.t + \".\" + e.ty));")
# firm mode: in-house employers (K nodes that only appear once their lobbyists collapse onto them) have no layout position (0,0) - place them in their lean bubble like firms
rep('const firms = shown.filter((i: number) => NODES[i].k === "R");', 'const firms = shown.filter((i: number) => NODES[i].k === "R" || (NODES[i].x === 0 && NODES[i].y === 0));')
DST.write_text(t)
for bad in ("eval(", "new Function", "setTimeout(\"", "setInterval(\""):
    assert bad not in t, bad
print(DST, DST.stat().st_size)
