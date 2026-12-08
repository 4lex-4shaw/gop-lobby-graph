#!/usr/bin/env python3
"""v14 data build: Trump crypto ventures (WLF/WLFI, USD1, $TRUMP, $MELANIA) as kind-T vehicles, their investors, partners,
insiders and top holders (new kind Y, or existing map nodes), and tie types 61-68. Reads v12/out (unchanged) and
registry/crypto_entities_*.json. Writes v14/out/* (same formats as v12/out) and out/build_stats.json."""
import json, glob, os, re, math, collections, gzip, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
V12 = os.path.join(HERE, '..', 'v12', 'out'); OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
b36d = '0123456789abcdefghijklmnopqrstuvwxyz'
def b36(n):
    n = int(n); s = ''
    if n < 0: raise ValueError(n)
    while True:
        n, r = divmod(n, 36); s = b36d[r] + s
        if n == 0: return s
rows = open(f'{V12}/rows.txt').read().rstrip('\n').split('\n')
es = open(f'{V12}/es.txt').read().split(); ixe = open(f'{V12}/ixe.txt').read().split(); dt = open(f'{V12}/dt.txt').read().split()
lay = open(f'{V12}/lay.txt').read().split(' '); lev = open(f'{V12}/lev.txt').read().rstrip('\n').split('\n'); tv = open(f'{V12}/tv.txt').read().rstrip('\n').split('\n')
N0, E0, X0 = len(rows), len(es), len(ixe)
assert len(lay) == N0
R = [r.split('|') for r in rows]
MONMAX = max(int(t.split('.')[2], 36) for t in lay) * 100
REG = json.load(open(sorted(glob.glob(f'{HERE}/registry/crypto_entities_*.json'))[-1]))
TYN = ['Bought tokens or invested in a Trump crypto venture|9|$', 'Token sale or deal partner|9|$', 'Proceeds or fees to a Trump-controlled entity (OGE 278e)|9|$',
       'Owner, founder or officer of a crypto venture|9|', 'Top $TRUMP holder (dinner leaderboard)|9|', '5%+ holder of a WLFI treasury company (SEC 13G)|9|shares',
       'Announced plan to buy (no purchase confirmed)|9|', 'Alleged in litigation (not proven)|9|']
TYB = 61
TYID = {k: TYB + j for j, k in enumerate(['BUY', 'DEAL', 'PROC', 'ROLE', 'HOLD', 'G13', 'PLAN', 'ALLEG'])}
CONF = {'filed': 0, 'onchain': 1, 'press': 1, 'alleged': 2}
CLAB = {'filed': 'filed or official', 'onchain': 'on-chain attributed', 'press': 'press-reported', 'alleged': 'allegation (not proven)'}
def mi(y, m): return (y - 2009) * 12 + (m - 1)
def parse_date(s):
    s = (s or '').strip()
    if not s: return None, None
    if '~' in s:
        a, b = s.split('~')
        def one(x, end):
            p = x.split('-'); y = int(p[0]); m = int(p[1]) if len(p) > 1 else (12 if end else 1); return mi(y, m)
        return list(range(one(a, False), one(b, True) + 1)), 's'
    p = s.split('-')
    if len(p) == 1: return list(range(mi(int(p[0]), 1), mi(int(p[0]), 12) + 1)), 'y'
    return [mi(int(p[0]), int(p[1]))], 'm'
def edge_dt(rs, total):
    pts = collections.Counter(); kinds = set(); spans = set()
    for r in rs:
        v = float(r['amount'] or 0); ms, kd = parse_date(r['date'])
        if ms is None: kinds.add('u'); continue
        ms = [m for m in ms if 0 <= m < 216]
        if not ms: continue
        kinds.add(kd)
        if kd == 's': spans.add((ms[0], ms[-1]))
        for m in ms: pts[m] += v / len(ms) if v else 0
        if not v: pts[ms[0]] += 0; pts[ms[-1]] += 0
    if not kinds or kinds == {'u'}: return None
    if kinds == {'s'} and len(spans) == 1:
        a, b = spans.pop(); return '~' + b36(a).rjust(2, '0') + b36(b).rjust(2, '0')
    if sum(pts.values()) <= 0:
        a, b = min(pts), max(pts); return '~' + b36(a).rjust(2, '0') + b36(b).rjust(2, '0')
    sc = total / sum(pts.values()) if total > 0 else 1
    kd = 'D' if kinds == {'m'} else 'A'
    vals = []; acc = 0; items = sorted(pts.items())
    for j, (m, v) in enumerate(items):
        vv = round(v * sc) if j < len(items) - 1 else max(0, round(total) - acc)
        acc += vv; vals.append(b36(m).rjust(2, '0') + b36(max(0, vv)))
    return kd + ','.join(vals)
# ---------- placement (same grid and ellipse logic as v12) ----------
GRID = collections.defaultdict(list)
def gadd(x, y): GRID[(int(x // 10), int(y // 10))].append((x, y))
for a in R:
    if a[4]: gadd(int(a[4], 36), int(a[5], 36))
def free(x, y, d):
    cx, cy = int(x // 10), int(y // 10)
    for gx in (cx - 1, cx, cx + 1):
        for gy in (cy - 1, cy, cy + 1):
            for u, v in GRID.get((gx, gy), ()):
                if (x - u) ** 2 + (y - v) ** 2 < d * d: return False
    return True
def in_ell(x, y, b): return ((x - b[0]) / b[2]) ** 2 + ((y - b[1]) / b[3]) ** 2 <= 0.92
BR, BX = (760, 350, 200, 280), (500, 350, 55, 300)
def place(b, near, d):
    for r in range(0, 400, 2):
        n = max(1, r // 2)
        for k in range(n):
            a = 2 * math.pi * k / n; x, y = near[0] + r * math.cos(a), near[1] + r * math.sin(a)
            if in_ell(x, y, b) and free(x, y, d): gadd(x, y); return x, y
    raise SystemExit('no slot')
newrows, newlay, levadd = [], [], []
info = collections.defaultdict(list)
def add_node(kind, name, lean, sub, drawn, x, y, mon, cls, ln, metric0):
    i = N0 + len(newrows)
    xs, ys = (b36(round(x)), b36(round(y))) if drawn else ('', '')
    newrows.append([kind, name.replace('|', '/'), lean, sub.replace('|', '/'), xs, ys, '' if not drawn else '0', b36(max(0, metric0))])
    lnp = '' if ln is None else b36(round((ln + 1) * 50))
    newlay.append(f'{b36(round(x * 2))}.{b36(round(y * 2))}.{b36(max(0, min(mon, MONMAX)) // 100)}.{cls}{lnp}')
    return i
SRC = REG['sources']
def surl(k): return SRC[k]['url']
def sline(k): return f"{SRC[k]['note']} {SRC[k]['url']} (source date {SRC[k]['date']})"
NODE = {}
for k, (i, nm) in REG['existing'].items():
    assert R[i][1] == nm, (k, i, R[i][1]); NODE[k] = i
# money per node (for metrics and drawn state)
T = REG['ties']
MONEY_IN = collections.Counter(); MONEY_OUT = collections.Counter()
for t in T:
    if t['ty'] in ('BUY', 'PROC', 'DEAL') and t['amount']:
        # Sun's $45M is inside WLF's $550M public-round total, so it is not added to WLF's money-in metric again
        if not (t['src'] == 'SUN' and t['tgt'] == 'WLF'): MONEY_IN[t['tgt']] += t['amount']
        MONEY_OUT[t['src']] += t['amount']
# vehicles: lower part of the Republican bubble
VORD = ['WLF', 'DTMD', 'USD1', 'DTSC', 'TRUMP', 'CIC', 'MELANIA', 'MKT']
VNEAR = {'WLF': (700, 540), 'DTMD': (735, 505), 'USD1': (760, 580), 'DTSC': (790, 545), 'TRUMP': (840, 520), 'CIC': (865, 485), 'MELANIA': (690, 610), 'MKT': (660, 580)}
VEH = {v['id']: v for v in REG['vehicles']}
for vid in VORD:
    v = VEH[vid]
    x, y = place(BR, VNEAR[vid], 9)
    got = MONEY_IN[vid]
    NODE[vid] = add_node('T', v['name'], 'R', v['sub'], True, x, y, int(got), 'r', 1.0, int(got // 1000))
    levadd.append(f"{b36(NODE[vid])}|Republican by control — {v['control']}")
    info[NODE[vid]] += [('Control evidence', v['control']), ('IDs', v['ids']), ('Disclosure', v['disclosure']), ('Sources', ' ; '.join(sline(k) for k in v['sources']))]
# Y nodes: drawn if they have a drawn tie; placed in the middle band, near y of their main vehicle
def is_hi(t): return CONF[t['conf']] == 0 and (t['amount'] >= 1e6 and t['ty'] in ('BUY', 'PROC', 'DEAL') or t['ty'] == 'ROLE')
HI_NODES = set()
for t in T:
    if is_hi(t): HI_NODES.update([t['src'], t['tgt']])
VY = {'WLF': 540, 'USD1': 590, 'TRUMP': 470, 'MELANIA': 640, 'ALT5': 520, 'MMA': 560, 'DTMD': 540, 'DTSC': 590, 'CIC': 470, 'MKT': 640, 'WCD': 540}
for nid, nm, sub in [(n['id'], n['name'], n['sub']) for n in REG['nodes']]:
    tgts = [t['tgt'] for t in T if t['src'] == nid] or [t['src'] for t in T if t['tgt'] == nid]
    y0 = VY.get(tgts[0], 560) if tgts else 560
    big = nid in HI_NODES
    x, y = place(BX, (500, y0), 6 if big else 2.2)
    out = MONEY_OUT[nid]
    NODE[nid] = add_node('Y', nm, 'U', sub, big, x, y, int(out), 'x', 0.0, int(out // 1000))
# ---------- edges ----------
EDGE_REC = []
NAME = lambda k: (VEH[k]['name'] if k in VEH else next((n['name'] for n in REG['nodes'] if n['id'] == k), None) or R[NODE[k]][1])
lines = collections.defaultdict(list)
for t in T:
    s, g = NODE[t['src']], NODE[t['tgt']]; ty = TYID[t['ty']]; c = CONF[t['conf']]
    recs = t['records'] or [dict(amount=t['amount'], date=t['date'])]
    money = TYN[ty - TYB].split('|')[2] == '$'
    v = t['amount'] if (money or t['ty'] == 'G13') else 0
    tok = edge_dt(recs if money else [dict(amount=0, date=t['date'])], v if money else 0)
    EDGE_REC.append((s, g, ty, round(v), c, tok, is_hi(t)))
    amt = f"${t['amount']:,.0f}" if money and t['amount'] else (f"{t['amount']:,.0f} shares" if t['ty'] == 'G13' else 'no amount')
    txt = f"{TYN[ty - TYB].split('|')[0]}: {NAME(t['src'])} → {NAME(t['tgt'])}; {amt}; {t['date']}; {CLAB[t['conf']]}. {t['basis']}." + (f" {t['note']}" if t['note'] else '') + f" Source: {surl(t['source'])} ({SRC[t['source']]['date']})"
    vs, vg = t['src'] in VEH, t['tgt'] in VEH
    lines[g if (vs and not vg) else s].append(txt)
for i, ls in lines.items():
    for j, l in enumerate(ls): info[i].append(('Trump crypto ventures' if j == 0 else 'Trump crypto ventures (cont.)', l))
# vehicle summary lines
for vid in VORD:
    i = NODE[vid]
    ins = [t for t in T if t['tgt'] == vid and t['ty'] in ('BUY', 'DEAL', 'PROC') and t['amount']]
    by = collections.Counter()
    for t in ins: by[t['conf']] += t['amount'] if not (vid == 'WLF' and t['src'] == 'SUN') else 0
    if ins: info[i].insert(0, ('Money in (by confidence)', '; '.join(f"{CLAB[k]} ${v:,.0f}" for k, v in sorted(by.items())) + ('. Justin Sun\'s $45M is inside the public-round total and is not added twice.' if vid == 'WLF' else '') + ' Amounts in different rows are not all additive (see each tie).'))
# ---------- assemble (same as v12) ----------
hi_e = [e for e in EDGE_REC if e[6]]; lo_e = [e for e in EDGE_REC if not e[6]]; K = len(hi_e)
def etok(e): return f"{b36(e[0])}.{b36(e[1])}.{b36(e[2])}.{b36(e[3])}" + (f".{e[4]}" if e[4] else '')
es2 = es + [etok(e) for e in hi_e]; ixe2 = ixe + [etok(e) for e in lo_e]
dt2 = []
for t in dt:
    m = re.match(r'^([0-9a-z]+)(.)(.*)$', t); i = int(m.group(1), 36)
    if i >= E0: i += K
    dt2.append(b36(i) + m.group(2) + m.group(3))
for j, e in enumerate(hi_e):
    if e[5]: dt2.append(b36(E0 + j) + e[5])
for j, e in enumerate(lo_e):
    if e[5]: dt2.append(b36(E0 + K + X0 + j) + e[5])
madedrawn = []
for e in hi_e:
    for n in (e[0], e[1]):
        if n < N0 and not R[n][4]:
            t = lay[n].split('.'); R[n][4] = b36(round(int(t[0], 36) / 2)); R[n][5] = b36(round(int(t[1], 36) / 2)); R[n][6] = R[n][6] or '0'; madedrawn.append((n, R[n][1]))
rows2 = ['|'.join(a) for a in R] + ['|'.join(a) for a in newrows]
infol = [l for l in tv if l]
for i, items in sorted(info.items()):
    for lab, txt in items: infol.append(f"{b36(i)}|{lab}|{txt.replace(chr(10), ' ').replace('|', '/')}")
open(f'{OUT}/rows.txt', 'w').write('\n'.join(rows2) + '\n')
open(f'{OUT}/es.txt', 'w').write(' '.join(es2)); open(f'{OUT}/ixe.txt', 'w').write(' '.join(ixe2)); open(f'{OUT}/dt.txt', 'w').write(' '.join(dt2))
open(f'{OUT}/lay.txt', 'w').write(' '.join(lay + newlay)); open(f'{OUT}/lev.txt', 'w').write('\n'.join(lev + levadd) + '\n'); open(f'{OUT}/tv.txt', 'w').write('\n'.join(infol) + '\n')
json.dump(TYN, open(f'{OUT}/ty_new.json', 'w'), ensure_ascii=False)
json.dump({'NODE': NODE, 'N0': N0, 'E0': E0, 'X0': X0, 'K_new_edges': K, 'lo_new_edges': len(lo_e), 'new_nodes': len(newrows), 'new_T': len(VORD), 'new_Y': len(newrows) - len(VORD),
           'made_drawn': madedrawn, 'TYB': TYB, 'TYID': TYID, 'money_in': MONEY_IN, 'money_out': MONEY_OUT, 'built': datetime.datetime.now().isoformat()}, open(f'{OUT}/build_stats.json', 'w'), indent=1)
print('nodes', N0, '+', len(newrows), 'edges hi', K, 'lo', len(lo_e), 'dt', len(dt), '->', len(dt2), 'made drawn', madedrawn)
for f in ('rows', 'es', 'ixe', 'dt', 'lay', 'lev', 'tv'):
    p = f'{OUT}/{f}.txt'; raw = open(p, 'rb').read(); print(f, len(raw), len(gzip.compress(raw, 9)))
