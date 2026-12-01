#!/usr/bin/env python3
"""Aggregate latest-per-quarter LD-2 income and rosters for map firms, 2022Q4–2026."""
import csv, gzip, json, os, glob, re, collections, datetime

REPO = '/workspace/gop-lobby-graph'
OUT = '/workspace/gop-lobby-graph/full/map/v6'
os.makedirs(OUT, exist_ok=True)

def norm(s):
    s = re.sub(r"[^A-Z0-9 ]", " ", (s or "").upper())
    s = re.sub(r"\b(LLP|LLC|INC|INCORPORATED|LTD|PC|PA|PLLC|LP|CO|COMPANY|CORP|CORPORATION|GROUP|PLLC)\b", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

# firm income universe
firms = list(csv.DictReader(open(f'{REPO}/full/ld2/firm_income_2023_26.csv')))
for r in firms:
    r['income_total'] = float(r['income_total'] or 0)
    r['n_clients'] = int(r['n_clients'] or 0)
    r['nid'] = str(r['registrant_id'])
    r['nname'] = norm(r['registrant'])

# FARA registrants
fara = list(csv.DictReader(open(f'{REPO}/full/fara/fara_registrants.csv')))
fara_by_lda = collections.defaultdict(list)
fara_by_norm = collections.defaultdict(list)
for r in fara:
    for lid in (r.get('lda_registrant_ids') or '').split('|'):
        lid = lid.strip()
        if lid:
            fara_by_lda[lid].append(r)
    fara_by_norm[norm(r['registrant'])].append(r)

# current map firms (R) and lobbyist employers
ids = json.load(open(f'{REPO}/full/map/v5/ids.json'))
if isinstance(ids, dict) and 'ids' in ids:
    ids = ids['ids']
rows = open(f'{REPO}/full/map/v5/rows.txt').read().splitlines()
map_R = {}  # index -> (id, name)
map_L_firm = []
for i, r in enumerate(rows):
    a = r.split('|')
    if a[0] == 'R':
        map_R[i] = (ids[i], a[1])
    if a[0] == 'L':
        map_L_firm.append((i, ids[i], a[1], a[3]))

# thresholds
DRAW_INCOME = 15_000_000
INDEX_INCOME = 1_000_000
# rids to give full ties: drawn firms + firms of map lobbyists + FARA already on map + Ballard
want_names = set()
want_rids = set()
for r in firms:
    if r['income_total'] >= DRAW_INCOME or 'BALLARD PARTNERS' == r['registrant']:
        want_rids.add(r['nid']); want_names.add(r['nname'])
for i, ident, name in ((k, *map_R[k]) for k in map_R):
    want_names.add(norm(name))
for i, ident, name, firm in map_L_firm:
    want_names.add(norm(firm))
# add rids whose name matches
for r in firms:
    if r['nname'] in want_names:
        want_rids.add(r['nid'])

print('want_rids', len(want_rids), 'want_names', len(want_names), 'firms >=15M', sum(1 for r in firms if r['income_total']>=DRAW_INCOME), '>=1M', sum(1 for r in firms if r['income_total']>=INDEX_INCOME))

# map period
def period_of(rec):
    t = (rec.get('t') or '')
    p = (rec.get('p') or '')
    for q, keys in (('Q1', ('Q1', '1A', '1T', '1@', 'first_quarter')),
                    ('Q2', ('Q2', '2A', '2T', '2@', 'second_quarter')),
                    ('Q3', ('Q3', '3A', '3T', '3@', 'third_quarter')),
                    ('Q4', ('Q4', '4A', '4T', '4@', 'fourth_quarter', 'year_end'))):
        if any(k in t or k in p for k in keys):
            return q
    return None

# latest filing per (rid, cid, year, period)
best = {}  # key -> (posted, rec)
nread = 0
kept = 0
paths = sorted(glob.glob(f'{REPO}/full/ld2/raw/ld2full_*.jsonl.gz'))
# skip mid-year-only historic types? include all
for path in paths:
    with gzip.open(path, 'rt') as f:
        for line in f:
            if not line.strip():
                continue
            rec = json.loads(line)
            nread += 1
            rid = str(rec.get('rid') or '')
            if rid not in want_rids:
                continue
            y = rec.get('y')
            per = period_of(rec)
            if not y or not per:
                continue
            # skip no-activity? still keep for roster if lobbyists listed; income may be 0
            cid = str(rec.get('cid') or '')
            posted = rec.get('posted') or rec.get('f') or ''
            key = (rid, cid, int(y), per)
            prev = best.get(key)
            if not prev or posted > prev[0]:
                best[key] = (posted, rec)
                kept += 1
    if nread and nread % 200000 == 0:
        print('read', nread, 'kept keys', len(best), flush=True)
print('read', nread, 'keys', len(best), flush=True)

# aggregate
# firm-client-quarter income
fcq = collections.defaultdict(float)  # (rid,cid,y,q) -> inc
fc_name = {}
firm_name = {}
roster = collections.defaultdict(lambda: collections.defaultdict(int))  # rid -> lid -> filings
lobbyist_name = {}
firm_year = collections.defaultdict(lambda: collections.defaultdict(float))

for (rid, cid, y, per), (posted, rec) in best.items():
    inc = rec.get('inc')
    try:
        inc = float(inc) if inc not in (None, '') else 0.0
    except Exception:
        inc = 0.0
    firm_name[rid] = rec.get('rn') or firm_name.get(rid, '')
    if cid:
        fc_name[(rid, cid)] = rec.get('cn') or fc_name.get((rid, cid), '')
        fcq[(rid, cid, y, per)] += inc
        firm_year[rid][y] += inc
    for act in rec.get('acts') or []:
        for lob in act.get('l') or []:
            # [id, first, last, covered, new]
            if not lob:
                continue
            lid = str(lob[0])
            fn = (lob[1] or '').strip(); ln = (lob[2] or '').strip()
            roster[rid][lid] += 1
            if lid not in lobbyist_name and (fn or ln):
                lobbyist_name[lid] = (fn + ' ' + ln).strip()

# write outputs
def dump(name, obj):
    p = os.path.join(OUT, name)
    with open(p, 'w') as f:
        json.dump(obj, f)
    print('wrote', p, 'bytes', os.path.getsize(p))

dump('firm_meta.json', {
    'computed_at': datetime.datetime.now().astimezone().isoformat(timespec='seconds'),
    'nread': nread, 'nkeys': len(best),
    'want_rids': sorted(want_rids),
    'draw_income': DRAW_INCOME, 'index_income': INDEX_INCOME,
})
# compact tables
with open(os.path.join(OUT, 'firm_client_quarter.csv'), 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['registrant_id', 'registrant', 'client_id', 'client', 'year', 'quarter', 'income'])
    for (rid, cid, y, per), inc in sorted(fcq.items()):
        if inc <= 0:
            continue
        w.writerow([rid, firm_name.get(rid, ''), cid, fc_name.get((rid, cid), ''), y, per, f'{inc:.2f}'])
print('fcq rows', sum(1 for v in fcq.values() if v > 0))

with open(os.path.join(OUT, 'firm_roster.csv'), 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['registrant_id', 'registrant', 'lda_lobbyist_id', 'lobbyist', 'n_filings'])
    for rid, d in roster.items():
        for lid, n in sorted(d.items(), key=lambda x: -x[1]):
            w.writerow([rid, firm_name.get(rid, ''), lid, lobbyist_name.get(lid, ''), n])
print('roster rows', sum(len(d) for d in roster.values()))

# Ballard snapshot
bal_rid = '401104288'
bal_clients = collections.defaultdict(float)
bal_year = collections.defaultdict(float)
bal_q = collections.defaultdict(float)
for (rid, cid, y, per), inc in fcq.items():
    if rid != bal_rid:
        continue
    bal_clients[(cid, fc_name.get((rid, cid), ''))] += inc
    bal_year[y] += inc
    bal_q[(y, per)] += inc
topc = sorted(bal_clients.items(), key=lambda x: -x[1])
dump('ballard_validation.json', {
    'registrant_id': bal_rid,
    'name': firm_name.get(bal_rid),
    'income_by_year': {str(k): v for k, v in sorted(bal_year.items())},
    'income_total': sum(bal_year.values()),
    'n_clients': len(bal_clients),
    'top_clients': [{'client_id': c[0], 'client': c[1], 'income': inc} for c, inc in topc[:25]],
    'roster': [{'lda_lobbyist_id': lid, 'name': lobbyist_name.get(lid, ''), 'n_filings': n}
               for lid, n in sorted(roster.get(bal_rid, {}).items(), key=lambda x: -x[1])],
    'n_roster': len(roster.get(bal_rid, {})),
})
print('BALLARD income', sum(bal_year.values()), 'year', dict(bal_year), 'clients', len(bal_clients), 'roster', len(roster.get(bal_rid, {})))
print('top 8 clients')
for c, inc in topc[:8]:
    print(' ', c[1], f'{inc:,.0f}')
print('done')
