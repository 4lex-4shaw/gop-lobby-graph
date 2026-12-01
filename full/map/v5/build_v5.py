#!/usr/bin/env python3
"""Build page_v5.tsx from the live v4 Page source + v5 map artifacts."""
from pathlib import Path
import json, re, textwrap

V4 = Path('/workspace/gop-lobby-graph/full/map/v4/page_v4.canvas.tsx')
OUTP = Path('/workspace/mapbuild/v5')
s = V4.read_text()

rows = Path(OUTP/'rows.txt').read_text().strip('\n').split('\n')
es = Path(OUTP/'es.txt').read_text().strip()
ixe = Path(OUTP/'ixe.txt').read_text().strip()
lay = Path(OUTP/'lay.txt').read_text().strip()
dt_chunks = json.loads(Path(OUTP/'dt_chunks.json').read_text())
meta = json.loads(Path(OUTP/'patch_meta.json').read_text())

def pack_rows(lines, n=4):
    # split into n nearly equal backtick strings
    k = (len(lines)+n-1)//n
    parts=[]
    for i in range(n):
        chunk = lines[i*k:(i+1)*k]
        parts.append('`\n'+'\n'.join(chunk)+'\n`')
    return parts

def pack_tokens(s, narr, line_len=8000):
    toks=s.split()
    # first split into narr arrays, then each array into quoted lines
    k=(len(toks)+narr-1)//narr
    arrays=[]
    for i in range(narr):
        part=toks[i*k:(i+1)*k]
        lines=[]; cur=[]
        cl=0
        for t in part:
            if cl+len(t)+1>line_len and cur:
                lines.append('"'+' '.join(cur)+'"')
                cur=[t]; cl=len(t)
            else:
                cur.append(t); cl+=len(t)+1
        if cur: lines.append('"'+' '.join(cur)+'"')
        arrays.append('[\n'+',\n'.join(lines)+'\n]')
    return arrays

# --- replace row blocks RSA..RSD ---
rparts = pack_rows(rows, 4)
# find const RSA = ` ... `; through RSD
def replace_backtick_const(src, name, new):
    m=re.search(rf'const {name} = `[\s\S]*?`;', src)
    assert m, name
    return src[:m.start()]+f'const {name} = {new};'+src[m.end():]

s=replace_backtick_const(s,'RSA', rparts[0])
s=replace_backtick_const(s,'RSB', rparts[1])
s=replace_backtick_const(s,'RSC', rparts[2])
s=replace_backtick_const(s,'RSD', rparts[3])

# --- edges EA0-4, EB0-4 ---
ea = pack_tokens(es, 10)
names=[f'EA{i}' for i in range(5)]+[f'EB{i}' for i in range(5)]
for name, body in zip(names, ea):
    m=re.search(rf'const {name} = \[[\s\S]*?\]\.join\(" "\);', s)
    assert m, name
    s=s[:m.start()]+f'const {name} = {body}.join(" ");'+s[m.end():]

# --- IXE0-2 maybe need more; keep 3 ---
ix = pack_tokens(ixe, 3, line_len=12000)
# IXE0 is a string not array in v4! const IXE0 = "..."
# I'll switch IXE to joined arrays if strings get long, but try strings split like v4
# Actually pack_tokens made arrays. Change IXE defs to arrays and join.

# Replace IXE0, IXE1, IXE2 string consts and the join line
for i, body in enumerate(ix):
    m=re.search(rf'const IXE{i} = "[^"]*";', s)
    assert m, f'IXE{i}'
    s=s[:m.start()]+f'const IXE{i} = {body}.join(" ");'+s[m.end():]

# --- LAY ---
m=re.search(r'const LAY = "[^"]*";', s)
assert m
s=s[:m.start()]+f'const LAY = "{lay}";'+s[m.end():]

# --- DT0-3 : may need more chunks; keep 4, they're now longer ---
# If a chunk has quotes, escape. Our encoding shouldn't have quotes.
for i,c in enumerate(dt_chunks):
    assert '"' not in c
    m=re.search(rf'const DT{i} = "[^"]*";', s)
    assert m, f'DT{i}'
    s=s[:m.start()]+f'const DT{i} = "{c}";'+s[m.end():]

# --- TY append ---
old_ty_end = ' "Instagram tag|8|"].map((s: string) => s.split("|"));'
new_ty_end = ' "Instagram tag|8|", "PAC or affiliate transfer|4|transfer", "IE supporting (via affiliate)|4|$", "IE opposing (via affiliate)|4|$"].map((s: string) => s.split("|"));'
assert s.count(old_ty_end)==1
s=s.replace(old_ty_end, new_ty_end)

# --- dated parser: 2-char months, 216 months ---
old_parse = '''  if (mm[2] === "~") { DATED.set(i, { k: "~", m: [], v: [], r0: MA.indexOf(mm[3][0]), r1: MA.indexOf(mm[3][1]) }); return; }
  const m: number[] = [];
  const v: number[] = [];
  mm[3].split(",").forEach((p: string) => { m.push(MA.indexOf(p[0])); v.push(parseInt(p.slice(1), 36)); });
  DATED.set(i, { k: mm[2], m, v, r0: m[0], r1: Math.min(71, m[m.length - 1] + (PLEN[mm[2]] || 1) - 1) });
});
const MONTHS: string[] = Array.from({ length: 72 }, (_x: unknown, i: number) => `${2021 + Math.floor(i / 12)}-${String((i % 12) + 1).padStart(2, "0")}`);
const winVal = (e: Ed, w0: number, w1: number): number => {
  const d = DATED.get(e.i);
  if (!d || (w0 <= 0 && w1 >= 71)) return e.v;'''
new_parse = '''  if (mm[2] === "~") { DATED.set(i, { k: "~", m: [], v: [], r0: parseInt(mm[3].slice(0, 2), 36), r1: parseInt(mm[3].slice(2, 4), 36) }); return; }
  const m: number[] = [];
  const v: number[] = [];
  mm[3].split(",").forEach((p: string) => { m.push(parseInt(p.slice(0, 2), 36)); v.push(parseInt(p.slice(2), 36)); });
  DATED.set(i, { k: mm[2], m, v, r0: m[0], r1: Math.min(215, m[m.length - 1] + (PLEN[mm[2]] || 1) - 1) });
});
const NMON = 216;
const MONTHS: string[] = Array.from({ length: NMON }, (_x: unknown, i: number) => `${2009 + Math.floor(i / 12)}-${String((i % 12) + 1).padStart(2, "0")}`);
const winVal = (e: Ed, w0: number, w1: number): number => {
  const d = DATED.get(e.i);
  if (!d || (w0 <= 0 && w1 >= NMON - 1)) return e.v;'''
assert s.count(old_parse)==1, 'parse block'
s=s.replace(old_parse, new_parse)

# --- PRESETS ---
old_pr = 'const PRESETS: Record<string, number[]> = { all: [0, 71], c24: [24, 47], c26: [48, 71], y23: [24, 35], y24: [36, 47], y25: [48, 59], y26: [60, 71] };'
# months: year y month m -> (y-2009)*12+(m-1)
def cyc(even):  # even year cycle: Jan (even-1) .. Dec even
    a=(even-1-2009)*12; b=(even-2009)*12+11; return [a,b]
def yr(y):
    a=(y-2009)*12; return [a,a+11]
presets = {
    'all':[0,215],
    'obama':[0,96],          # 2009-01 .. 2017-01
    'trump1':[96,144],       # 2017-01 .. 2021-01
    'biden':[144,192],       # 2021-01 .. 2025-01
    'trump2':[192,215],      # 2025-01 .. 2026-12
}
for y in range(2010,2027,2):
    presets[f'c{y%100:02d}']=cyc(y)
for y in range(2009,2027):
    presets[f'y{y%100:02d}']=yr(y)
new_pr = 'const PRESETS: Record<string, number[]> = { '+', '.join(f'{k}: [{v[0]}, {v[1]}]' for k,v in presets.items())+' };'
assert s.count(old_pr)==1
s=s.replace(old_pr, new_pr)

# window select options
old_opt = 'options={[{ value: "all", label: "All time" }, { value: "c24", label: "2024 cycle (2023–24)" }, { value: "c26", label: "2026 cycle (2025–26)" }, { value: "y23", label: "2023" }, { value: "y24", label: "2024" }, { value: "y25", label: "2025" }, { value: "y26", label: "2026" }, { value: "custom", label: "Custom months" }]}'
cycle_opts = ', '.join([f'{{ value: "all", label: "All time" }}',
    '{ value: "obama", label: "Obama (2009–17)" }',
    '{ value: "trump1", label: "Trump (2017–21)" }',
    '{ value: "biden", label: "Biden (2021–25)" }',
    '{ value: "trump2", label: "Trump (2025– )" }']
    + [f'{{ value: "c{y%100:02d}", label: "{y} cycle" }}' for y in range(2010,2027,2)]
    + [f'{{ value: "y{y%100:02d}", label: "{y}" }}' for y in range(2009,2027)]
    + ['{ value: "custom", label: "Custom months" }'])
new_opt = 'options={['+cycle_opts+']}'
assert s.count(old_opt)==1
s=s.replace(old_opt, new_opt)

# default window
s=s.replace('useState<string>("2021-01")','useState<string>("2009-01")',1)
# allTime check
s=s.replace('const allTime = w0 <= 0 && w1 >= 71;','const allTime = w0 <= 0 && w1 >= NMON - 1;')

# moneyOf: skip via when a direct IE from another selected node covers the same member
old_money = '''  const isMoney = (e: Ed): boolean => TY[e.ty][2] === "$";
  const counted = (e: Ed): boolean => isMoney(e) && (allTime || DATED.has(e.i));
  const moneyOf = (es: Ed[]): number => es.reduce((t: number, e: Ed) => t + (counted(e) ? ev(e) : 0), 0);'''
new_money = '''  const isVia = (e: Ed): boolean => e.ty === 47 || e.ty === 48;
  const isMoney = (e: Ed): boolean => TY[e.ty][2] === "$";
  const counted = (e: Ed): boolean => isMoney(e) && (allTime || DATED.has(e.i));
  const moneyOf = (es: Ed[]): number => {
    const selSet = new Set<number>(sels);
    const direct = new Set<string>();
    es.forEach((e: Ed) => { if (!isVia(e) && (e.ty === 21 || e.ty === 22) && counted(e)) { const mem = NODES[e.s].k === "M" ? e.s : e.t; const oth = mem === e.s ? e.t : e.s; if (selSet.has(oth)) direct.add(mem + ":" + e.ty); } });
    return es.reduce((t: number, e: Ed) => {
      if (!counted(e)) return t;
      if (isVia(e)) { const mem = NODES[e.s].k === "M" ? e.s : e.t; const want = e.ty === 47 ? 21 : 22; if (direct.has(mem + ":" + want)) return t; }
      return t + ev(e);
    }, 0);
  };
  const yearBars: { y: string; v: number }[] = (() => {
    const tot: Record<string, number> = {};
    selTies.forEach((e: Ed) => {
      if (!counted(e) || isVia(e) && moneyOf([e]) === 0) return;
      const d = DATED.get(e.i);
      if (!d || d.k === "~") { const lab = allTime ? "span / other" : winLabel; tot[lab] = (tot[lab] || 0) + ev(e); return; }
      const L = PLEN[d.k] || 1;
      for (let j = 0; j < d.m.length; j++) {
        for (let mo = d.m[j]; mo <= d.m[j] + L - 1 && mo <= w1; mo++) {
          if (mo < w0) continue;
          const y = MONTHS[mo].slice(0, 4);
          tot[y] = (tot[y] || 0) + (d.v[j] / L);
        }
      }
    });
    return Object.keys(tot).sort().map((y: string) => ({ y, v: tot[y] }));
  })();'''
assert s.count(old_money)==1
s=s.replace(old_money, new_money)

# fmtE for transfer
s=s.replace("return u === \"$\" ? usd(v)","return u === \"$\" || u === \"transfer\" ? usd(v)")

# money banner: mention via affiliates + year chart
old_banner_note = '{`${multi ? "Each figure per selection includes ties between selected entities, so the figures can add up to more than the total. " : ""}${selTies.length} ties drawn'
new_banner_note = '{`${multi ? "Each figure per selection includes ties between selected entities, so the figures can add up to more than the total. " : ""}IE support or oppose filed by an affiliate is included when that affiliate is not also selected, and dropped from the total when it is, so each dollar is counted once. ${selTies.length} ties drawn'
# the original v4 page after last edit has this longer string
if s.count(old_banner_note)!=1:
    # try without multi prefix from a slightly different build
    print('banner count', s.count('ties drawn'), 'multi prefix', s.count('Each figure per selection includes ties between selected entities'))
else:
    s=s.replace(old_banner_note, new_banner_note)

# insert year chart after money banner closing of the flex div (the first money box)
chart = '''
        {sels.length > 0 && yearBars.length > 0 ? (
          <div style={{ padding: "8px 18px 14px", border: `1px solid ${theme.border.default}`, borderRadius: 12, marginTop: 8 }}>
            <div style={{ fontSize: 13, color: theme.text.secondary, marginBottom: 6 }}>Money in the selection by year (windowed; each tie once; affiliate IEs included as on the total)</div>
            <div style={{ display: "flex", alignItems: "flex-end", gap: 6, height: 88, overflowX: "auto" }}>
              {yearBars.map((b: { y: string; v: number }) => { const mx = Math.max(...yearBars.map((x: { v: number }) => x.v), 1); return <div key={b.y} style={{ flex: "0 0 36px", textAlign: "center" }}><div style={{ height: 64, display: "flex", alignItems: "flex-end", justifyContent: "center" }}><div style={{ width: 22, height: Math.max(2, (b.v / mx) * 64), background: theme.text.primary, opacity: 0.75, borderRadius: 3 }} title={`${b.y}: ${usd(b.v)}`} /></div><div style={{ fontSize: 10, color: theme.text.secondary, marginTop: 2 }}>{b.y.slice(2)}</div></div>; })}
            </div>
          </div>
        ) : null}
'''
# insert after the money banner block: `{sels.length > 0 ? ( <div style={{ display: "flex", flexWrap: "wrap"...` ends with `) : null}`
marker = '{sels.length > 0 && selTies.length === 0 ? ('
assert s.count(marker)==1
s=s.replace(marker, chart+'\n        '+marker)

# method / coverage
cov_section = r'''
      <Section heading="Outside-money coverage, 2010–2026" id="coverage">
        <Text>Independent expenditures for every super PAC, hybrid PAC and IE spender on the map now include all Schedule E and 24/48-hour reports from the FEC bulk files for cycles 2010 through 2026, deduped by spender and transaction id (highest file number kept). Candidates are matched to anyone who is or was a member of Congress, not only sitting members. Oppose spending is a separate tie type (IE opposing) and is never counted as support. Transfers between committees on the map (for example Fairshake to Defend American Jobs and Protect Progress) are drawn as PAC or affiliate transfer ties. When you select a parent committee, IEs its affiliates filed are included as "via affiliate" ties so a Fairshake selection shows Ruben Gallego (filed by Protect Progress) without double-counting if you also select Protect Progress.</Text>
        <Text>The previous map kept only the top 5 IE targets per spender and only current members, which is why Fairshake's page omitted Gallego (the IE was filed by Protect Progress) and omitted Katie Porter and Sherrod Brown (former members). Those limits are gone. Party-committee transfer volume is still limited to transfers that land on another committee already on the map. X and Instagram remain recent-only. Other layers (LDA, FEC individual gifts, travel, White House logs) are still 2023–2026 in this revision; a 2009 backfill of those layers is in progress.</Text>
        <Table columns={["Committee", "Cycle", "FEC IE total", "Our IE total", "Coverage", "Our candidates", "Of whom members"]} align={["start", "start", "end", "end", "end", "end", "end"]} rows={COV} />
        <Text>Coverage compares our deduped bulk-file total with the PAC summary (webk) independent-expenditure column through the file's coverage date. 2024-cycle figures for Fairshake, Defend American Jobs and Protect Progress match at 100%. 2026-cycle figures can run a little over the PAC summary when 24/48-hour notices filed after the summary's coverage date are in the IE file, or when a 24/48-hour notice and a later Schedule E still carry different transaction ids (a known FEC limitation). Senate Leadership Fund (SLF PAC) files almost none of its IEs under its own id — the spending sits on affiliated committees — which is why its own coverage is near zero; its transfers to those affiliates are now drawn.</Text>
      </Section>
'''
# We'll inject COV constant and the section. First build COV from audit CSV for family + a few notables.
import csv
cov_rows=[]
want={'C00835959','C00836221','C00848440','C00865444','C00484642','C00571703','C00495028'}
for r in csv.DictReader(open('/workspace/gop-lobby-graph/full/outside_money/coverage_audit_map_spenders.csv')):
    if r['spender_id'] in want or (r['coverage_pct_of_fec_ie'] and float(r['fec_ind_exp'] or 0)>5e7):
        def fmt(x):
            try: return f"${float(x):,.0f}"
            except: return x
        cov_rows.append([r['spender_name'][:40], r['cycle'], fmt(r['fec_ind_exp']), fmt(r['our_ie_usd']), (r['coverage_pct_of_fec_ie']+'%' if r['coverage_pct_of_fec_ie']!='' else '—'), r['our_candidates'], r['our_members']])
# unique-ish, sort by name then cycle
cov_rows=sorted(cov_rows, key=lambda r:(r[0], r[1]))
cov_js='const COV: string[][] = '+json.dumps(cov_rows)+';'
# insert COV before PRESETS
s=s.replace('const PRESETS:', cov_js+'\nconst PRESETS:', 1)

# insert coverage section before Drawn vs indexed or after method
m=re.search(r'<Section heading="Drawn vs indexed"', s)
assert m
s=s[:m.start()]+cov_section+'\n      '+s[m.start():]

# TOC
s=s.replace('{ label: "Layout and dates", id: "method" }, { label: "Drawn vs indexed", id: "drawn" }',
            '{ label: "Layout and dates", id: "method" }, { label: "Outside-money coverage", id: "coverage" }, { label: "Drawn vs indexed", id: "drawn" }')

# method text: mention 2009 base and IE completeness
old_t='<Text>Time window. Each tie keeps its monthly amounts or counts from the source records, so a window adds up only what is dated inside it.'
new_t='<Text>Time window. The calendar now runs from January 2009 through December 2026, with presets for every federal cycle from 2010 to 2026 and for the Obama, Trump, Biden and second Trump administrations. Independent expenditures for map spenders are dated from 2010. Other layers are still mostly 2023–2026; undated ties are marked. Each tie keeps its monthly amounts or counts from the source records, so a window adds up only what is dated inside it.'
assert s.count(old_t)==1
s=s.replace(old_t, new_t)

# caption dates line
s=s.replace('Data as of November 22, 2026', 'Data as of December 1, 2026')
s=s.replace('LDA filings 2023Q1–2026Q3; FEC files dated 2026-11-15 to 11-18; new layers pulled 2026-11-22; X through the 2026-11-22 run; map rebuilt 2026-11-22.',
            'Outside-money IEs backfilled from FEC bulk files for cycles 2010–2026 (downloaded 2026-12-01 ET); committee transfers from itoth 2024 and 2026. Other layers remain 2023–2026 (LDA 2023Q1–2026Q3; FEC individual files dated 2026-11-15 to 11-18). X and Instagram are recent-only.')

out=OUTP/'v5.tsx'
out.write_text(s)
print('wrote', out, 'bytes', out.stat().st_size, 'rows', len(rows), 'meta', meta['n_rows'])
