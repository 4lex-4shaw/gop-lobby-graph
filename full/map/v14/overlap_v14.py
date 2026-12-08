#!/usr/bin/env python3
"""Overlap of Trump-crypto investors and partners with lobbying clients (map firms via Firm→client LD-2 ties; MAGA-4 export;
LD-2 client names for nodes not on the map) and with v12 donors to Trump vehicles. Writes out/page_tables.json and evidence/crypto_overlap_<TS>.csv"""
import csv, glob, json, os, sys, collections, datetime, gzip
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'v12'))
from match_lib import org_keys, core
TS = datetime.datetime.now().strftime('%Y%m%d_%H%M'); OUT = f'{HERE}/out'
rows = [r.split('|') for r in open(f'{OUT}/rows.txt').read().rstrip('\n').split('\n')]
S = json.load(open(f'{OUT}/build_stats.json')); NODE = S['NODE']
REG = json.load(open(sorted(glob.glob(f'{HERE}/registry/crypto_entities_*.json'))[-1]))
VEH = {v['id'] for v in REG['vehicles']}
firms = collections.defaultdict(set)
for f in ('es', 'ixe'):
    for t in open(f'{OUT}/{f}.txt').read().split():
        a = t.split('.')
        if int(a[2], 36) == 50: firms[int(a[1], 36)].add(rows[int(a[0], 36)][1])
        if int(a[2], 36) == 17: firms[int(a[0], 36)].add(rows[int(a[1], 36)][1] + ' (FARA)')
maga = {}
for r in csv.DictReader(open(f'{HERE}/../../timeline2024/export_clients_20261202_1717.csv')):
    fs = {x.strip() for x in r['firms'].split(';') if x.strip()}
    for k in org_keys(r['client']): maga.setdefault(k, {}).setdefault('f', set()).update(fs); maga[k]['inc'] = maga[k].get('inc', 0) + float(r['lda_income_window'] or 0); maga[k].setdefault('cl', set()).add(r['client'])
def maga_of(name):
    f, inc, cl = set(), 0, set()
    for k in org_keys(name):
        if k in maga: f |= maga[k]['f']; inc += maga[k]['inc']; cl |= maga[k]['cl']
    return f, inc, cl
# LD-2 (all registrants, 2023-26 selected quarters) by client name, for new nodes
LD = collections.defaultdict(lambda: collections.defaultdict(float))
for r in csv.DictReader(gzip.open(f'{HERE}/../../ld2/selected_quarters_2023_26.csv.gz', 'rt')):
    for k in org_keys(r['client']): LD[k][r['registrant']] += float(r['income'] or 0)
MAPFIRMS = {a[1].upper() for a in rows if a[0] == 'R'}
ALIAS = {'SUN': ['TRON DAO', 'TRON BLOCKCHAIN AND DAO'], 'BITGO': ['BITGO, INC.']}
# v12 donor overlap
S12 = json.load(open(f'{HERE}/../v12/out/build_stats.json'))
don12 = collections.defaultdict(lambda: collections.Counter())
for eid, d, ty, v, c in S12['overlap_rows']: don12[d][eid] += v
# per-node crypto totals
agg = collections.defaultdict(lambda: {'buy': 0.0, 'deal': 0.0, 'ties': collections.Counter(), 'vehicles': set(), 'conf': set()})
for t in REG['ties']:
    for side, other in ((t['src'], t['tgt']), (t['tgt'], t['src'])):
        if side in VEH: continue
        x = agg[side]; x['ties'][t['ty']] += 1; x['conf'].add(t['conf'])
        if other in VEH: x['vehicles'].add(other)
        if side == t['src'] and t['ty'] == 'BUY': x['buy'] += t['amount']
        if side == t['src'] and t['ty'] == 'DEAL': x['deal'] += t['amount']
out = []
for k, x in agg.items():
    i = NODE[k]; nm = rows[i][1]; kind = rows[i][0]
    mf = sorted(firms.get(i, set()))
    m4, m4inc, m4cl = maga_of(nm) if kind in 'KDY' and 'individual' not in rows[i][3] else (set(), 0, set())
    ld = collections.Counter()
    for n2 in [nm] + ALIAS.get(k, []):
        for kk in org_keys(n2):
            for reg, inc in LD.get(kk, {}).items(): ld[reg] += inc
    if ('individual' in rows[i][3] and k not in ALIAS) or 'wallet' in rows[i][3] or k.startswith('LB'): ld = collections.Counter()
    d12 = dict(don12.get(i, {}))
    out.append(dict(key=k, node=i, name=nm, kind=kind, buy=x['buy'], deal=x['deal'], vehicles=sorted(x['vehicles']), ties=dict(x['ties']), conf=sorted(x['conf']),
                    map_firms=mf, maga4=sorted(m4), maga4_income=m4inc, maga4_clients=sorted(m4cl), ld2_registrants={r: v for r, v in ld.most_common()}, ld2_income=sum(ld.values()),
                    ld2_map_firms=sorted(r for r in ld if r.upper() in MAPFIRMS), v12_donor=d12))
out.sort(key=lambda r: -(r['buy'] + r['deal']))
with open(f'{HERE}/evidence/crypto_overlap_{TS}.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['node', 'name', 'kind', 'bought_or_invested_usd', 'deal_usd', 'vehicles', 'tie_types', 'confidence', 'map_firms_ld2_all_years', 'maga4_firms_since_2024_11', 'maga4_income_usd', 'ld2_registrants_2023_26', 'ld2_income_2023_26_usd', 'v12_vehicle_gifts'])
    for r in out: w.writerow([r['node'], r['name'], r['kind'], round(r['buy']), round(r['deal']), ';'.join(r['vehicles']), ';'.join(f'{a}:{b}' for a, b in r['ties'].items()), ';'.join(r['conf']), ';'.join(r['map_firms']), ';'.join(r['maga4']), round(r['maga4_income']), ';'.join(f'{a}={round(b)}' for a, b in r['ld2_registrants'].items()), round(r['ld2_income']), ';'.join(f'{a}={round(b)}' for a, b in r['v12_donor'].items())])
lob = [r for r in out if r['map_firms'] or r['maga4'] or r['ld2_registrants']]
m4 = [r for r in out if r['maga4'] or any(f.split(',')[0] in ('Ballard Partners', 'Checkmate Government Relations', 'Miller Strategies', 'Continental Strategy') for f in r['map_firms'])]
d12 = [r for r in out if r['v12_donor']]
summary = dict(rows=out, n=len(out), n_lobby=len(lob), lobby_usd=sum(r['buy'] + r['deal'] for r in lob), n_m4=len(m4), m4_usd=sum(r['buy'] + r['deal'] for r in m4), n_v12=len(d12))
json.dump(summary, open(f'{OUT}/page_tables.json', 'w'), indent=1, default=list)
for r in out:
    if r['map_firms'] or r['maga4'] or r['ld2_registrants'] or r['v12_donor'] or r['buy'] or r['deal']:
        print(f"{r['name'][:42]:42} {r['kind']} buy {r['buy']:>14,.0f} deal {r['deal']:>14,.0f} | firms {len(r['map_firms'])} {r['map_firms'][:3]} | M4 {r['maga4']} ${r['maga4_income']:,.0f} | LD2 {list(r['ld2_registrants'])[:4]} ${r['ld2_income']:,.0f} | v12 {r['v12_donor']}")
print('lobby', len(lob), summary['lobby_usd'], 'm4', len(m4), summary['m4_usd'], 'v12', len(d12))
