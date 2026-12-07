#!/usr/bin/env python3
"""v12 data build: Trump-controlled vehicles + their disclosed donors, added to the v11 graph.
Reads v11/out (unchanged), registry/*.json, evidence/donor_records_*.csv, raw SAG FEC pull. Writes v12/out/*."""
import csv, glob, gzip, json, math, os, re, sys, collections, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from match_lib import org_keys, person_key
import match_donors as MD
V11 = os.path.join(HERE, '..', 'v11', 'out'); OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
TS = datetime.datetime.now().strftime('%Y%m%d_%H%M')
b36d = '0123456789abcdefghijklmnopqrstuvwxyz'
def b36(n):
    n = int(n); s = ''
    if n < 0: raise ValueError(n)
    while True:
        n, r = divmod(n, 36); s = b36d[r] + s
        if n == 0: return s
rows = open(f'{V11}/rows.txt').read().rstrip('\n').split('\n')
es = open(f'{V11}/es.txt').read().split()
ixe = open(f'{V11}/ixe.txt').read().split()
dt = open(f'{V11}/dt.txt').read().split()
lay = open(f'{V11}/lay.txt').read().split(' ')
lev = open(f'{V11}/lev.txt').read().rstrip('\n').split('\n')
N0, E0, X0 = len(rows), len(es), len(ixe)
assert len(lay) == N0
R = [r.split('|') for r in rows]
MONMAX = max(int(t.split('.')[2], 36) for t in lay) * 100
REG = json.load(open(sorted(glob.glob(f'{HERE}/registry/entities_*.json'))[-1]))
REC = list(csv.DictReader(open(sorted(glob.glob(f'{HERE}/evidence/donor_records_*.csv'))[-1])))
TYB = 56
TYN = ['Gift to Trump vehicle|4|$', 'Settlement paid to Trump vehicle|4|$', 'Pledge to Trump vehicle (announced)|4|$', 'Named donor, amount undisclosed|4|', 'Trump vehicle → host or processing org|4|']
TY_GIFT, TY_SETTLE, TY_PLEDGE, TY_UNDISC, TY_HOST = range(TYB, TYB + 5)
CONF = {'high': 0, 'medium': 1, 'low': 2}
def mi(y, m): return (y - 2009) * 12 + (m - 1)
def parse_date(s):
    """-> list of month indexes covered, and kind: 'm' exact month, 'y' year-only, 's' span"""
    s = (s or '').strip()
    if not s: return None, None
    if re.fullmatch(r'\d{8}', s): s = f'{s[:4]}-{s[4:6]}-{s[6:]}'
    if '~' in s:
        a, b = s.split('~')
        def one(x, end):
            p = x.split('-'); y = int(p[0]); m = int(p[1]) if len(p) > 1 else (12 if end else 1); return mi(y, m)
        return list(range(one(a, False), one(b, True) + 1)), 's'
    p = s.split('-')
    if len(p) == 1: return list(range(mi(int(p[0]), 1), mi(int(p[0]), 12) + 1)), 'y'
    return [mi(int(p[0]), int(p[1]))], 'm'
# ---------- existing-node tags ----------
tagged = []
TAGS = {n['name'] if isinstance(n, dict) else n: (n['tag'] if isinstance(n, dict) else REG['existing_tags'][n]) for n in (REG['existing_tags'] if isinstance(REG['existing_tags'], list) else REG['existing_tags'])}
TAGS['Make America Great Again Inc.'] = 'Trump-allied (not controlled) · super PAC (2024 MAGA Inc., FEC C00825851)'
for i, a in enumerate(R):
    for nm, tag in TAGS.items():
        if a[1] == nm and a[0] in 'CS':
            tg = tag if isinstance(tag, str) else tag.get('tag', '')
            if tg and tg not in a[3]: a[3] = (a[3] + ' · ' if a[3] else '') + tg; tagged.append((i, nm, tg))
# ---------- new nodes ----------
newrows, newlay, levadd, info = [], [], [], collections.defaultdict(list)
def add_node(kind, name, lean, sub, drawn, x, y, mon, cls, ln, metric0):
    i = N0 + len(newrows)
    xs, ys = (b36(round(x)), b36(round(y))) if drawn else ('', '')
    newrows.append([kind, name.replace('|', '/'), lean, sub.replace('|', '/'), xs, ys, '' if not drawn else '0', b36(max(0, metric0))])
    lnp = '' if ln is None else b36(round((ln + 1) * 50))
    newlay.append(f'{b36(round(x * 2))}.{b36(round(y * 2))}.{b36(max(0, min(mon, MONMAX)) // 100)}.{cls}{lnp}')
    return i
ENT = {e['id']: e for e in REG['entities']}
# entity positions: arc near the top of the Republican bubble (centre 760,350 rx200 ry280)
drawn_xy = [(int(a[4], 36), int(a[5], 36)) for a in R if a[4]]
GRID = collections.defaultdict(list)
def gadd(x, y): GRID[(int(x // 10), int(y // 10))].append((x, y))
for u, v in drawn_xy: gadd(u, v)
def free(x, y, d):
    cx, cy = int(x // 10), int(y // 10)
    for gx in (cx - 1, cx, cx + 1):
        for gy in (cy - 1, cy, cy + 1):
            for u, v in GRID.get((gx, gy), ()):
                if (x - u) ** 2 + (y - v) ** 2 < d * d: return False
    return True
def in_ell(x, y, b):
    return ((x - b[0]) / b[2]) ** 2 + ((y - b[1]) / b[3]) ** 2 <= 0.92
BR, BX = (760, 350, 200, 280), (500, 350, 55, 300)
def place(b, near, d, used):
    for r in range(0, 400, 2):
        n = max(1, r // 2)
        for k in range(n):
            a = 2 * math.pi * k / n
            x, y = near[0] + r * math.cos(a), near[1] + r * math.sin(a)
            if in_ell(x, y, b) and free(x, y, d):
                used.append((x, y)); gadd(x, y); return x, y
    raise SystemExit('no slot')
used = []
order = ['INA25', 'LIB', 'BOP', 'BALL', 'F250', 'KC', 'TKCF', 'TRN25', 'FTF', 'INA17', 'LIBF', 'DJTF', 'SAG']
ENODE = {}
ent_tot = {}
for k, eid in enumerate(order):
    e = ENT[eid]
    recs = [r for r in REC if r['entity'] == eid]
    gave = max(0.0, sum(float(r['amount'] or 0) for r in recs if r['rel'] not in ('pledge',) and r['dtype'] != 'agg') + sum(float(r['amount'] or 0) for r in recs if r['dtype'] == 'agg'))
    ent_tot[eid] = gave
    ang = math.pi * (0.15 + 0.7 * k / (len(order) - 1))
    near = (760 - 150 * math.cos(ang) * 0.9, 130 + 40 * math.sin(ang * 2))
    x, y = place(BR, near, 9, used)
    kind = 'N' if eid == 'SAG' else 'T'
    ENODE[eid] = add_node(kind, e['name'], 'R', e['sub'], True, x, y, int(gave), 'r', 1.0, int(gave // 1000))
    levadd.append(f"{b36(ENODE[eid])}|{'Republican by control' if e['status'] != 'allied' else 'Republican: allied with Trump'} — {e['control']}")
    info[ENODE[eid]] += [('Control evidence', e['control'] + ' Sources: ' + ' ; '.join(e.get('control_src', []))),
                         ('IDs', e.get('ids', '')), ('Donor disclosure', e['disclosure']), ('Sources', ' ; '.join(e.get('sources', [])))]
# ---------- donors ----------
recs = [r for r in REC if r['dtype'] != 'agg']
ina25_names = {r['donor'].upper(): r['dtype'] for r in recs if r['entity'] == 'INA25' and r['dtype'] in ('org', 'ind')}
for r in recs:
    if r['dtype'] == 'refund': r['dtype'] = ina25_names.get(r['donor'].upper(), 'org')
def mmatch(r):
    i, how, c = MD.match(r['donor'], r['dtype'])
    if i is not None and MD.N[i][0] == 'M' and how.startswith('person'):
        sub = MD.N[i][3]; st = sub.split('-')[1] if '-' in sub else ''
        if not (r.get('city', '').upper() == 'WASHINGTON' or (st and st == r.get('state', ''))): return None, '', 0
    return i, how, c
EXTRA_ALIAS = {"CHEVRON PRODUCTS COMPANY": 15621, "META": 591, "ALTRIA GROUP, INC.": 586, "HP INC.": 4612, "CANTOR FITZGERALD AND CO": 11640, "BLACKROCK FINANCIAL MANAGEMENT INC": 13119,
               "CAPITAL ONE SERVICES LLC CORPORATE": 7450, "CONCOPHILLIPS COMPANY": 643, "VERIZON FINANCIAL SERVICE": 10850, "STANLEY BLACK DECKER, INC": 11898, "BP COMPANY NORTH AMERICA, INC.": 2925,
               "EXXONMOBIL": 8271, "ARCELORMITTAL": 5855, "EXTREMITYCARE": 9419, "TETHER": 11185, "HARD ROCK INTERNATIONAL": 11690, "UFC": 13470}
def alias_lookup(name):
    u = name.upper().strip()
    if u in EXTRA_ALIAS: return EXTRA_ALIAS[u]
    for k, v in EXTRA_ALIAS.items():
        if u.startswith(k): return v
    return None
def disp(name):
    if name.isupper() or name == name.upper():
        t = ' '.join(w.capitalize() if len(w) > 3 or not w.isalpha() else (w if w in ('LLC', 'LP', 'INC', 'USA', 'US', 'PAC', 'LLP', 'AI', 'NA', 'II', 'III', 'IV') else w.capitalize()) for w in name.split())
        return t
    return name
groups = collections.OrderedDict()
match_log = []
refunds = [r for r in recs if float(r['amount'] or 0) < 0 and r['entity'] == 'INA25']
recs_main = [r for r in recs if not (float(r['amount'] or 0) < 0 and r['entity'] == 'INA25')]
unmatched_refunds = []
for r in recs_main:
    i, how, c = mmatch(r)
    if i is None:
        a = alias_lookup(r['donor'])
        if a is not None: i, how, c = a, 'manual alias', 1
    if i is not None:
        key = ('n', i)
    elif r['dtype'] == 'ind':
        key = ('p', person_key(r['donor']) + '|' + r.get('state', ''))
    else:
        ks = org_keys(r['donor']); key = ('o', ks[0] if ks else r['donor'].upper())
    g = groups.setdefault(key, {'recs': [], 'name': r['donor'], 'dtype': r['dtype'], 'node': i, 'how': how, 'mc': c})
    g['recs'].append(r)
    if r['dtype'] != 'refund' and float(r['amount'] or 0) > float(g.get('_best', -1)): g['_best'] = float(r['amount'] or 0); g['name'] = r['donor']
    match_log.append((r['entity'], r['donor'], r['dtype'], r['amount'], r['date'], key[0] + ':' + str(key[1]), how, c, R[i][0] if i is not None else '', R[i][1] if i is not None else ''))
# refunds: attach to the donor's group by name (refund rows carry no state); otherwise list as unmatched
pidx = collections.defaultdict(list)
for key, g in groups.items():
    for r in g['recs']:
        if r['entity'] == 'INA25':
            pidx[r['donor'].upper()].append(key); pidx[person_key(r['donor'])].append(key)
            for kk in org_keys(r['donor']): pidx['O:' + kk].append(key)
for r in refunds:
    ks = pidx.get(r['donor'].upper()) or pidx.get(person_key(r['donor'])) or [k for kk in org_keys(r['donor']) for k in pidx.get('O:' + kk, [])]
    ks = list(dict.fromkeys(ks))
    if len(ks) == 1: groups[ks[0]]['recs'].append(r); match_log.append((r['entity'], r['donor'], 'refund', r['amount'], r['date'], ks[0][0] + ':' + str(ks[0][1]), 'refund→donor', 0, '', ''))
    else: unmatched_refunds.append(r); match_log.append((r['entity'], r['donor'], 'refund', r['amount'], r['date'], 'unmatched-refund', '', '', '', ''))
def gtotal(g): return sum(float(r['amount'] or 0) for r in g['recs'] if r['rel'] != 'pledge')
def gpledge(g): return sum(float(r['amount'] or 0) for r in g['recs'] if r['rel'] == 'pledge')
THRESH = float(os.environ.get('V12_MIN', '0'))
small = collections.defaultdict(lambda: {'n': 0, 'v': 0.0, 'months': collections.Counter()})
EDGE_REC = []  # (src, tgt, ty, value, conf, dated tokens, high)
def edge_dt(rs, total):
    """build DT token body (without index) for an edge from its records, values scaled to total."""
    pts = collections.Counter(); kinds = set(); spans = set(); undated = 0.0
    for r in rs:
        v = float(r['amount'] or 0); ms, kd = parse_date(r['date'])
        if ms is None: undated += v; kinds.add('u'); continue
        ms = [m for m in ms if 0 <= m < 216]
        if not ms: continue
        kinds.add(kd)
        if kd == 's': spans.add((ms[0], ms[-1]))
        for m in ms: pts[m] += v / len(ms) if v else 0
    if not kinds or kinds == {'u'}: return None
    if kinds == {'s'} and len(spans) == 1 and (total <= 0 or sum(pts.values()) <= 0):
        a, b = spans.pop(); return '~' + b36(a).rjust(2, '0') + b36(b).rjust(2, '0')
    if kinds == {'s'} and len(spans) == 1:
        a, b = spans.pop(); return '~' + b36(a).rjust(2, '0') + b36(b).rjust(2, '0')
    if sum(pts.values()) <= 0:
        a, b = min(pts), max(pts); return '~' + b36(a).rjust(2, '0') + b36(b).rjust(2, '0')
    sc = total / sum(pts.values()) if total > 0 else 1
    kd = 'D' if kinds == {'m'} else 'A'
    vals = []
    acc = 0
    items = sorted(pts.items())
    for j, (m, v) in enumerate(items):
        vv = round(v * sc) if j < len(items) - 1 else max(0, round(total) - acc)
        acc += vv; vals.append(b36(m).rjust(2, '0') + b36(max(0, vv)))
    return kd + ','.join(vals)
donor_node = {}
newD = 0
for key, g in groups.items():
    tot = gtotal(g); pl = gpledge(g)
    amt_known = any(float(r['amount'] or 0) != 0 for r in g['recs'])
    gross = sum(float(r['amount'] or 0) for r in g['recs'] if float(r['amount'] or 0) > 0)
    keep = g['node'] is not None or gross >= THRESH or pl > 0 or not amt_known
    if not keep and gross <= 0: continue  # refund-only group: netted in the evidence CSV, nothing to draw
    if not keep:
        for r in g['recs']:
            s = small[r['entity']]; s['v'] += float(r['amount'] or 0); s['n'] += 1 if float(r['amount'] or 0) > 0 else 0
            ms, kd = parse_date(r['date'])
            if ms and float(r['amount'] or 0) > 0: s['months'][ms[0]] += float(r['amount'] or 0)
        continue
    if g['node'] is not None:
        donor_node[key] = g['node']
    else:
        ents = sorted({r['entity'] for r in g['recs']}, key=lambda e: order.index(e))
        sub = 'Donor to Trump vehicles' + (' · individual' if g['dtype'] == 'ind' else ' · government' if g['dtype'] == 'state' else ' · organisation')
        donor_node[key] = ('new', g, sub)
# place new donor nodes: middle band, clustered by primary entity
ent_y = {e: 60 + 580 * k / (len(order) - 1) for k, e in enumerate(order)}
used_x = []
for key, v in list(donor_node.items()):
    if isinstance(v, tuple):
        g = v[1]; tot = gtotal(g) + gpledge(g)
        prim = max({r['entity'] for r in g['recs']}, key=lambda e: sum(float(r['amount'] or 0) for r in g['recs'] if r['entity'] == e))
        big = any(float(r['amount'] or 0) >= 1e6 and r['confidence'] == 'high' for r in g['recs'])
        x, y = place(BX, (500, ent_y[prim]), 6 if big else 2.2, used_x)
        nm = disp(g['name']) + (' household' if False else '')
        i = add_node('D', nm, 'U', v[2], big, x, y, int(gtotal(g)), 'x', 0.0, int(gtotal(g) // 1000))
        donor_node[key] = i; newD += 1
# small-donor aggregate nodes per entity
for eid, s in small.items():
    if s['n'] == 0: continue
    x, y = place(BX, (500, ent_y[eid]), 2.2, used_x)
    s['v'] = max(0.0, s['v'])
    i = add_node('D', f"Smaller itemized donors to {ENT[eid]['name']} (under ${int(THRESH):,} each, {s['n']} records)", 'U', 'Donor to Trump vehicles · aggregate of small itemized records', False, x, y, int(s['v']), 'x', 0.0, int(s['v'] // 1000))
    rs = [{'amount': str(v), 'date': f"{2009 + m // 12}-{m % 12 + 1:02d}"} for m, v in s['months'].items()]
    EDGE_REC.append((i, ENODE[eid], TY_GIFT, round(s['v']), 0, edge_dt(rs, s['v']), False))
    info[i].append(('Records', f"{s['n']} itemized records each under ${int(THRESH):,}, total ${s['v']:,.0f}; full list in v12/evidence/donor_matches_{TS}.csv"))
# ---------- donor → entity edges ----------
REL_TY = {'donation': TY_GIFT, 'received': TY_GIFT, 'in-kind': TY_UNDISC, 'sponsor': TY_UNDISC, 'settlement': TY_SETTLE, 'pledge': TY_PLEDGE}
ENAME = {e: ENT[e]['name'] for e in ENT}
def short_src(r):
    if r.get('src_id'):
        sid = r['src_id']
        if r['entity'] in ('INA25',): return 'FEC file ' + sid.split(':')[0]
        if r['entity'] == 'INA17': return 'FEC image ' + sid
        if r['entity'] == 'DJTF': return 'IRS e-file ' + sid + ' (furp.org/filing/' + sid + ')'
        return r['source'].split(' ; ')[0]
    return r['source'].split(' ; ')[0]
overlap_rows = []
for key, g in groups.items():
    if key not in donor_node: continue
    d = donor_node[key]
    by = collections.defaultdict(list)
    for r in g['recs']:
        ty = REL_TY.get(r['rel'], TY_GIFT)
        if ty != TY_UNDISC and float(r['amount'] or 0) == 0: ty = TY_UNDISC
        by[(r['entity'], ty)].append(r)
    lines = []
    for (eid, ty), rs in by.items():
        v = sum(float(r['amount'] or 0) for r in rs)
        if ty == TY_UNDISC: v = 0
        if v < 0: v = 0
        c = max(max(CONF.get(r['confidence'], 1) for r in rs), g['mc'])
        tok = edge_dt([r for r in rs if float(r['amount'] or 0) > 0] or rs, v)
        hi = (v >= 1e6 and c == 0) or (eid == 'BOP' and ty == TY_PLEDGE)
        EDGE_REC.append((d, ENODE[eid], ty, round(v), c, tok, hi))
        dates = sorted({r['date'] for r in rs if r['date']})
        dd = (dates[0] if len(dates) == 1 else f'{dates[0]} to {dates[-1]}') if dates else 'undated'
        lab = {TY_GIFT: 'gave', TY_SETTLE: 'settlement', TY_PLEDGE: 'pledged', TY_UNDISC: 'named, amount undisclosed'}[ty]
        refunded = sum(-float(r['amount']) for r in rs if float(r['amount'] or 0) < 0)
        srcs = sorted({short_src(r) for r in rs})
        lines.append(f"{ENAME[eid]}: {lab}{' $' + format(round(v), ',') if ty != TY_UNDISC else ''}{' (net of $' + format(round(refunded), ',') + ' refunded)' if refunded else ''}, {dd}; {rs[0]['basis']}; {', '.join(srcs[:3])}{' +' + str(len(srcs) - 3) + ' more' if len(srcs) > 3 else ''}{'; name match: ' + g['how'] if g['node'] is not None and g['how'] not in ('exact name', 'state→FARA principal (government)') else ''}")
        overlap_rows.append((eid, d, ty, v, c))
    info[d].append(('Gifts to Trump vehicles', ' | '.join(lines)))
# host/processing orgs
EDGE_REC.append((ENODE['BALL'], 14858, TY_HOST, 0, 0, None, True))
EDGE_REC.append((ENODE['F250'], 10210, TY_HOST, 0, 0, None, True))
assert R[14858][1] == 'TRUST FOR THE NATIONAL MALL' and R[10210][1] == 'NATIONAL PARK FOUNDATION'
info[14858].append(('Trump vehicle', 'Processes gifts for the White House ballroom (see the ballroom node); its own 2025 Form 990 Schedule B donor names are RESTRICTED.'))
info[10210].append(('Trump vehicle', 'Freedom 250 LLC is its wholly owned LLC (see the Freedom 250 node).'))
# SAG outflows to super PACs (FEC Schedule A, filed by recipients)
sagf = sorted(glob.glob(f'{HERE}/raw/fec_schedule_a_contributor_SAG_*.jsonl.gz'))[-1]
seen = set(); sag_out = collections.defaultdict(list)
for l in gzip.open(sagf, 'rt'):
    x = json.loads(l)
    k = (x['committee_id'], x['contribution_receipt_date'], x['contribution_receipt_amount'], x.get('image_number'))
    if k in seen: continue
    seen.add(k)
    ks = org_keys(x['committee']['name']); tgt = None
    for kk in ks:
        c = [i for i in MD.ix_full.get(kk, set()) if R[i][0] in 'SC']
        if c: tgt = c[0]
    if tgt is None: continue
    sag_out[tgt].append({'amount': str(x['contribution_receipt_amount']), 'date': x['contribution_receipt_date'][:10], 'img': x.get('pdf_url')})
for tgt, rs in sag_out.items():
    v = sum(float(r['amount']) for r in rs)
    EDGE_REC.append((ENODE['SAG'], tgt, 25, round(v), 0, edge_dt(rs, v), v >= 1e6))
    info[ENODE['SAG']].append((f'Gave to {R[tgt][1]}', f"${v:,.0f} (FEC Schedule A, filed by the recipient): " + ', '.join(f"{r['date']} ${float(r['amount']):,.0f} {r['img']}" for r in rs)))
# ---------- assemble ----------
hi_e = [e for e in EDGE_REC if e[6]]; lo_e = [e for e in EDGE_REC if not e[6]]
K = len(hi_e)
def etok(e): return f"{b36(e[0])}.{b36(e[1])}.{b36(e[2])}.{b36(e[3])}" + (f".{e[4]}" if e[4] else '')
es2 = es + [etok(e) for e in hi_e]
ixe2 = ixe + [etok(e) for e in lo_e]
dt2 = []
for t in dt:
    m = re.match(r'^([0-9a-z]+)(.)(.*)$', t); i = int(m.group(1), 36)
    if i >= E0: i += K
    dt2.append(b36(i) + m.group(2) + m.group(3))
for j, e in enumerate(hi_e):
    if e[5]: dt2.append(b36(E0 + j) + e[5])
for j, e in enumerate(lo_e):
    if e[5]: dt2.append(b36(E0 + K + X0 + j) + e[5])
# mark existing indexed donors with drawn edges as drawn
madedrawn = 0
for e in hi_e:
    for n in (e[0], e[1]):
        if n < N0 and not R[n][4]:
            t = lay[n].split('.'); R[n][4] = b36(round(int(t[0], 36) / 2)); R[n][5] = b36(round(int(t[1], 36) / 2)); R[n][6] = R[n][6] or '0'; madedrawn += 1
rows2 = ['|'.join(a) for a in R] + ['|'.join(a) for a in newrows]
lay2 = lay + newlay
infol = []
for i, items in sorted(info.items()):
    for lab, txt in items: infol.append(f"{b36(i)}|{lab}|{txt.replace(chr(10), ' ')}")
open(f'{OUT}/rows.txt', 'w').write('\n'.join(rows2) + '\n')
open(f'{OUT}/es.txt', 'w').write(' '.join(es2))
open(f'{OUT}/ixe.txt', 'w').write(' '.join(ixe2))
open(f'{OUT}/dt.txt', 'w').write(' '.join(dt2))
open(f'{OUT}/lay.txt', 'w').write(' '.join(lay2))
open(f'{OUT}/lev.txt', 'w').write('\n'.join(lev + levadd) + '\n')
open(f'{OUT}/tv.txt', 'w').write('\n'.join(infol) + '\n')
json.dump(TYN, open(f'{OUT}/ty_new.json', 'w'))
with open(f'{HERE}/evidence/donor_matches_{TS}.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['entity', 'donor', 'dtype', 'amount', 'date', 'group_key', 'match', 'match_conf', 'node_kind', 'node_name']); w.writerows(match_log)
json.dump({'ENODE': ENODE, 'N0': N0, 'E0': E0, 'X0': X0, 'K_new_edges': K, 'lo_new_edges': len(lo_e), 'new_nodes': len(newrows), 'new_D': newD, 'tagged': tagged, 'made_drawn': madedrawn, 'thresh': THRESH,
           'overlap_rows': overlap_rows, 'unmatched_refunds': [(r['donor'], r['amount']) for r in unmatched_refunds], 'ent_tot': ent_tot}, open(f'{OUT}/build_stats.json', 'w'))
print('nodes', N0, '+', len(newrows), 'D', newD, 'edges hi', K, 'lo', len(lo_e), 'dt', len(dt), '->', len(dt2), 'made drawn', madedrawn, 'tagged', len(tagged))
for f in ('rows', 'es', 'ixe', 'dt', 'lay', 'lev', 'tv'):
    p = f'{OUT}/{f}.txt'; raw = open(p, 'rb').read(); print(f, len(raw), len(gzip.compress(raw, 9)))
