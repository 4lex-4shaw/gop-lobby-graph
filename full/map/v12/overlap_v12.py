#!/usr/bin/env python3
"""Totals per Trump vehicle and donor overlap with lobbying clients (map firms + MAGA-4 export). Writes out/page_tables.json and evidence/overlap_<TS>.csv"""
import csv, glob, json, os, sys, collections, datetime, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from match_lib import org_keys, core
TS = datetime.datetime.now().strftime('%Y%m%d_%H%M')
OUT = f'{HERE}/out'
rows = [r.split('|') for r in open(f'{OUT}/rows.txt').read().rstrip('\n').split('\n')]
S = json.load(open(f'{OUT}/build_stats.json'))
REG = json.load(open(sorted(glob.glob(f'{HERE}/registry/entities_*.json'))[-1]))
ENT = {e['id']: e for e in REG['entities']}
REC = list(csv.DictReader(open(sorted(glob.glob(f'{HERE}/evidence/donor_records_*.csv'))[-1])))
ENODE = S['ENODE']; NODE2E = {v: k for k, v in ENODE.items()}
# firms per client node (Firm → client LD-2, all years on the map)
firms = collections.defaultdict(set)
for f in ('es', 'ixe'):
    for t in open(f'{OUT}/{f}.txt').read().split():
        a = t.split('.')
        if int(a[2], 36) == 50: firms[int(a[1], 36)].add(rows[int(a[0], 36)][1])
# MAGA-4 export
maga = {}
for r in csv.DictReader(open(f'{HERE}/../../timeline2024/export_clients_20261202_1717.csv')):
    for k in org_keys(r['client']):
        maga.setdefault(k, set()).update(x.strip() for x in r['firms'].split(';') if x.strip())
        c = core(k)
        if c: maga.setdefault('C:' + c, set()).update(x.strip() for x in r['firms'].split(';') if x.strip())
def maga_firms(name):
    out = set()
    for k in org_keys(name):
        out |= maga.get(k, set())
    if not out:
        for k in org_keys(name):
            c = core(k)
            if c: out |= maga.get('C:' + c, set())
    return out
# per-donor totals from overlap_rows (donor node, entity, ty, v, conf)
TYG, TYS, TYP, TYU = 56, 57, 58, 59
don = collections.defaultdict(lambda: {'gave': 0.0, 'pledged': 0.0, 'settle': 0.0, 'ents': set(), 'conf': 2, 'undisc': set()})
for eid, d, ty, v, c in S['overlap_rows']:
    x = don[d]; x['ents'].add(eid); x['conf'] = min(x['conf'], c)
    if ty == TYG: x['gave'] += v
    elif ty == TYS: x['settle'] += v
    elif ty == TYP: x['pledged'] += v
    else: x['undisc'].add(eid)
# entity totals from records
ent = {}
for eid in ENODE:
    rs = [r for r in REC if r['entity'] == eid]
    amt = lambda r: float(r['amount'] or 0)
    filed = sum(amt(r) for r in rs if r['confidence'] == 'high' and r['rel'] in ('donation', 'received', 'refund') and amt(r) != 0)
    press = sum(amt(r) for r in rs if r['confidence'] != 'high' and r['rel'] in ('donation', 'received') and amt(r) > 0)
    settle = sum(amt(r) for r in rs if r['rel'] == 'settlement')
    pledged = sum(amt(r) for r in rs if r['rel'] == 'pledge')
    named0 = len({r['donor'] for r in rs if amt(r) == 0 and r['dtype'] != 'agg'})
    donors = len({r['donor'].upper() for r in rs if r['dtype'] not in ('agg',) and amt(r) >= 0})
    onmap = len({d for e2, d, *_ in S['overlap_rows'] if e2 == eid and d < S['N0']})
    ent[eid] = dict(filed=filed, press=press, settle=settle, pledged=pledged, named_undisclosed=named0, donors=donors, onmap=onmap)
# donor table
drows = []
for d, x in don.items():
    nm = rows[d][1]; k = rows[d][0]
    fm = sorted(firms.get(d, set())); mf = sorted(maga_firms(nm)) if (k in 'KNSC' or (k == 'D' and 'organisation' in rows[d][3])) else []
    drows.append(dict(node=d, name=nm, kind=k, gave=x['gave'], settle=x['settle'], pledged=x['pledged'], ents=sorted(x['ents']), undisc=sorted(x['undisc']), firms=fm, maga=mf, conf=x['conf']))
drows.sort(key=lambda r: -(r['gave'] + r['settle']))
with open(f'{HERE}/evidence/overlap_{TS}.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['node', 'name', 'kind', 'gave_usd', 'settlement_usd', 'pledged_usd', 'vehicles', 'named_undisclosed_at', 'map_firms_ld2_all_years', 'maga4_firms_since_2024_11', 'min_conf'])
    for r in drows: w.writerow([r['node'], r['name'], r['kind'], round(r['gave']), round(r['settle']), round(r['pledged']), ';'.join(r['ents']), ';'.join(r['undisc']), ';'.join(r['firms']), ';'.join(r['maga']), r['conf']])
M4 = ('Ballard Partners', 'Checkmate Government Relations', 'Miller Strategies, LLC', 'Continental Strategy, LLC')
def m4(r):
    s = set(r['maga'])
    for f in r['firms']:
        for m in M4:
            if f.lower().startswith(m.split(',')[0].lower()): s.add(m.split(',')[0])
    return sorted({x.replace(', LLC', '') for x in s})
lob = [r for r in drows if r['firms'] or r['maga']]
m4d = [r for r in drows if m4(r)]
summary = dict(ent=ent, n_donor_nodes=len(drows), n_lobby_clients=len(lob), n_maga4=len(m4d),
               gave_by_lobby_clients=sum(r['gave'] + r['settle'] for r in lob), gave_by_maga4=sum(r['gave'] + r['settle'] for r in m4d),
               top=[dict(r, m4=m4(r)) for r in drows[:60]], top_maga4=[dict(r, m4=m4(r)) for r in sorted(m4d, key=lambda r: -(r['gave'] + r['settle']))[:60]],
               top_pledge=[dict(r, m4=m4(r)) for r in sorted(drows, key=lambda r: -r['pledged']) if r['pledged'] > 0][:15])
json.dump(summary, open(f'{OUT}/page_tables.json', 'w'), indent=1, default=list)
print(json.dumps(ent, indent=0))
print('donor nodes', len(drows), 'lobby clients', len(lob), '$', round(summary['gave_by_lobby_clients']), 'MAGA4', len(m4d), round(summary['gave_by_maga4']))
for r in drows[:40]: print(f"{r['name'][:45]:45} {r['kind']} gave {r['gave']:>14,.0f} settle {r['settle']:>12,.0f} {','.join(r['ents'])} | M4 {m4(r)} | firms {len(r['firms'])}")
print('--- MAGA-4 donors')
for r in sorted(m4d, key=lambda r: -(r['gave'] + r['settle']))[:45]: print(f"{r['name'][:45]:45} {r['gave'] + r['settle']:>14,.0f} {','.join(r['ents'])} | {m4(r)}")
