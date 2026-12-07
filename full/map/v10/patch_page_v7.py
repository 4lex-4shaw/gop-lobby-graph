#!/usr/bin/env python3
"""page_v7: start from the live Page source (v9/page_v6, pulled 2026-12-07 ET), repack
v10 data (LDA 2009-2022 backfill), apply UI fixes. Writes page_v7.canvas.tsx."""
import sys, json
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "v8"))
import pack_page
SRC = HERE / "page_v6_live_20261207.canvas.tsx"
DST = HERE / "page_v7.canvas.tsx"
tmp = HERE / "out" / "page_packed.tsx"
pack_page.pack(SRC, HERE / "out", tmp)
t = tmp.read_text()
def rep(old, new, n=1):
    global t
    c = t.count(old)
    assert c == n, (c, old[:100])
    t = t.replace(old, new)

# 1. firmFor: dated rosters are year buckets (Y); match the edge's window to any listed year
rep('''    const hit = rs.filter((x: { f: number; e: Ed }) => { const a = span(x.e); return !a || !(a.r1 < d.r0 || a.r0 > d.r1); });
    return (hit.length ? hit[hit.length - 1] : rs[rs.length - 1]).f;''',
'''    const hit = rs.filter((x: { f: number; e: Ed }) => { const a = span(x.e); return !a || rosterHit(a, d); });
    return (hit.length ? hit[hit.length - 1] : rs[rs.length - 1]).f;''')
rep('''  const firmFor = (li: number, e: Ed): number | null => {''',
'''  const rosterHit = (a0: { r0: number; r1: number }, d: { r0: number; r1: number }): boolean => {
    const a = a0 as Dt;
    if (a.k === "~" || !a.m || !a.m.length) return !(a.r1 < d.r0 || a.r0 > d.r1);
    const L = PLEN[a.k] || 1;
    for (let j = 0; j < a.m.length; j++) { if (!(a.m[j] + L - 1 < d.r0 || a.m[j] > d.r1)) return true; }
    return false;
  };
  const firmFor = (li: number, e: Ed): number | null => {''')

# 2. one share tag for graph labels and the shared strip
rep('''  const sharedIds = Array.from(owner.keys()).filter((i: number) => (owner.get(i) || []).length > 1);''',
'''  const shareTag = new Map<number, string>();
  owner.forEach((o: number[], i: number) => { shareTag.set(i, o.length > 1 ? `◆${o.map((s: number) => s + 1).join("+")}` : o.length === 1 ? `· ${o[0] + 1}` : ""); });
  const sharedIds = Array.from(owner.keys()).filter((i: number) => (owner.get(i) || []).length > 1);''')
rep('''{sharedTop.slice(0, 14).map((i: number) => `${NODES[i].name} ◆${(owner.get(i) || []).map((k: number) => k + 1).join("+")}`)''',
'''{sharedTop.slice(0, 14).map((i: number) => `${NODES[i].name} ${shareTag.get(i) || ""}`)''')
rep('''    const o = owner.get(i) || [];
    return o.length > 1 ? `${NODES[i].name} ◆${o.map((s: number) => s + 1).join("+")}` : o.length === 1 ? `${NODES[i].name} · ${o[0] + 1}` : NODES[i].name;''',
'''    const tg = shareTag.get(i) || "";
    return tg ? `${NODES[i].name} ${tg}` : NODES[i].name;''')
rep('''owner: Map<number, number[]>; onSelect:''', '''owner: Map<number, number[]>; shareTag: Map<number, string>; onSelect:''')
rep('''  const { view, setView, edges, shown, sels, lit, hi, below, ev, owner, onSelect,''', '''  const { view, setView, edges, shown, sels, lit, hi, below, ev, owner, shareTag, onSelect,''')
rep('''owner={owner} onSelect={pick}''', '''owner={owner} shareTag={shareTag} onSelect={pick}''')

# 3. no O(firms x edges) work per render in group-by-firm mode
rep('''    const moneyOfFirm = (fi: number): number => {
      let t = NODES[fi].mon || mv(NODES[fi], 0) * 1000;
      ALLE.forEach((e: Ed) => {
        if (TY[e.ty][2] !== "$") return;
        if (mapEnd(e.s, e) === fi && NODES[e.s].k === "L") t += ev(e);
        if (mapEnd(e.t, e) === fi && NODES[e.t].k === "L") t += ev(e);
      });
      return t;
    };
    const leanOf = (fi: number): string => {
      let r = 0, d = 0, o = 0;
      (rosterOf && Array.from(rosterOf.entries()) || []).forEach((pair: [number, { f: number; e: Ed }[]]) => {
        if (!pair[1].some((x: { f: number }) => x.f === fi)) return;
        const p = NODES[pair[0]].p;
        if (p === "R") r += 1; else if (p === "D") d += 1; else o += 1;
      });''',
'''    const firmMon = new Map<number, number>();
    ALLE.forEach((e: Ed) => {
      if (TY[e.ty][2] !== "$") return;
      if (NODES[e.s].k === "L") { const f = mapEnd(e.s, e); if (f !== e.s) firmMon.set(f, (firmMon.get(f) || 0) + ev(e)); }
      if (NODES[e.t].k === "L") { const f = mapEnd(e.t, e); if (f !== e.t) firmMon.set(f, (firmMon.get(f) || 0) + ev(e)); }
    });
    const moneyOfFirm = (fi: number): number => (NODES[fi].mon || mv(NODES[fi], 0) * 1000) + (firmMon.get(fi) || 0);
    const leanOf = (fi: number): string => {
      const c = firmLean.get(fi) || [0, 0, 0];
      const r = c[0], d = c[1], o = c[2];''')
rep('''      const hasL = Array.from(rosterOf.values()).some((rs: { f: number; e: Ed }[]) => rs.some((x: { f: number }) => x.f === i));
      if (!hasL) return;''', '''      if (!firmLean.has(i)) return;''')
rep('''  const inHouse = useMemo(() => {''', '''  const firmLean = useMemo(() => {
    const m = new Map<number, number[]>();
    rosterOf.forEach((rs: { f: number; e: Ed }[], li: number) => {
      const p = NODES[li].p;
      new Set<number>(rs.map((x: { f: number }) => x.f)).forEach((f: number) => { const c = m.get(f) || [0, 0, 0]; if (p === "R") c[0] += 1; else if (p === "D") c[1] += 1; else c[2] += 1; m.set(f, c); });
    });
    return m;
  }, [rosterOf]);
  const inHouse = useMemo(() => {''')
# shared-rows sort: one pass over the selection's ties instead of a filter per comparison
rep('''  const sharedRows = sharedIds.slice().sort((a: number, b: number) => (owner.get(b) || []).length - (owner.get(a) || []).length || moneyOf(selTies.filter((e: Ed) => e.s === b || e.t === b)) - moneyOf(selTies.filter((e: Ed) => e.s === a || e.t === a))).slice(0, 60).map((i: number) => { const st = selTies.filter((e: Ed) => e.s === i || e.t === i);''',
'''  const tiesBy = new Map<number, Ed[]>();
  selTies.forEach((e: Ed) => { [e.s, e.t].forEach((i: number) => { const a = tiesBy.get(i); if (a) a.push(e); else tiesBy.set(i, [e]); }); });
  const shMoney = new Map<number, number>();
  sharedIds.forEach((i: number) => shMoney.set(i, moneyOf(tiesBy.get(i) || [])));
  const sharedRows = sharedIds.slice().sort((a: number, b: number) => (owner.get(b) || []).length - (owner.get(a) || []).length || (shMoney.get(b) || 0) - (shMoney.get(a) || 0)).slice(0, 60).map((i: number) => { const st = tiesBy.get(i) || [];''')

# 4. coverage prose
S = json.loads((HERE / "page_facts.json").read_text())
rep('"https://lda.gov (LD-2 and LD-203, 2023Q1–2026Q3)"', '"https://lda.gov (LD-2 and LD-203, 2009Q1–2026Q3)"')
rep('detail: "LD-2 2023Q1–2026Q3 plus LD-203-only filers" }', 'detail: "Scored on LD-2 2023Q1–2026Q3 plus LD-203-only filers; firm rosters and firm → client income back to 2009" }')
rep('''LD-1/LD-2/LD-203 filings from 2009 onward are still being collected for dated rosters and firm→client income before 2023.''', S["lda_prose"])
rep('''Other layers remain 2023–2026 (LDA 2023Q1–2026Q3; FEC individual files dated 2026-11-15 to 11-18).''', S["dates_prose"])
rep('''  ["Person at firm", "First to last FEC row''', '''  ["Firm → client (LD-2) and lobbyist at firm", "LD-2 report quarter, summed by year", "Firm income from each client is summed by calendar year and spread over its 12 months; for firms on the map, 2009–2022 comes from every LD-2 filed for those years (latest amendment per quarter wins). A lobbyist's tie to a firm is kept for each year the lobbyist is listed on that firm's LD-2s, so firm moves and gaps follow the time window, and group-by-firm assigns money to the firm the lobbyist was at in that year."],
  ["Person at firm", "First to last FEC row''')
DST.write_text(t)
print(DST, DST.stat().st_size)
