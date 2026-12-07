#!/usr/bin/env python3
import csv, glob, sys, collections, json, datetime
sys.path.insert(0, '/workspace/gop-lobby-graph/full/map/v12')
from match_lib import org_keys, person_key, core
HERE = '/workspace/gop-lobby-graph/full/map/v12'; V11 = '/workspace/gop-lobby-graph/full/map/v11/out'
TS = datetime.datetime.now().strftime('%Y%m%d_%H%M')
rows = open(f'{V11}/rows.txt').read().rstrip('\n').split('\n')
N = [r.split('|') for r in rows]
deg = collections.Counter()
for f in ('es.txt', 'ixe.txt'):
    for t in open(f'{V11}/{f}').read().split():
        a = t.split('.'); deg[int(a[0], 36)] += 1; deg[int(a[1], 36)] += 1
ORGK = 'KRSCNBFV'
ix_full = collections.defaultdict(set); ix_core = collections.defaultdict(set); ix_p = collections.defaultdict(set)
for i, a in enumerate(N):
    k, name = a[0], a[1]
    if k in ORGK:
        for key in org_keys(name):
            ix_full[key].add(i)
            c = core(key)
            if c: ix_core[c].add(i)
    if k in 'LMP':
        pk = person_key(name)
        if pk: ix_p[pk].add(i)
ALIAS = {'AMAZON': ['AMAZON COM SERVICES', 'AMAZON COM'], 'COMCAST NBCUNIVERSAL': ['COMCAST'], 'RAI SERVICES REYNOLDS AMERICAN': ['RAI SERVICES', 'REYNOLDS AMERICAN'],
         'FLORIDA CRYSTALS FANJUL': ['FLORIDA CRYSTALS'], 'TIKTOK': ['TIKTOK'], 'X': ['X CORP'], 'RHI II ROCKET COMPANIES AFFILIATE': ['ROCKET COMPANIES'],
         'BOEING': ['BOEING'], 'JOHN DEERE': ['DEERE'], 'UFC': ['ZUFFA'], 'EXXONMOBIL': ['EXXON MOBIL'], 'MASTERCARD': ['MASTERCARD'], 'LOCKHEED MARTIN': ['LOCKHEED MARTIN'],
         'NORTHROP GRUMMAN': ['NORTHROP GRUMMAN'], 'ORACLE': ['ORACLE'], 'PALANTIR': ['PALANTIR TECHNOLOGIES'], 'SAP': ['SAP AMERICA'], 'UNITEDHEALTH': ['UNITEDHEALTH'],
         'DELOITTE': ['DELOITTE'], 'HP': ['HP'], 'INDYCAR': ['INDYCAR'], 'GOOGLE YOUTUBE SETTLEMENT VIA JOHN P COALE ESQ TRUST': ['GOOGLE'],
         'TETHER OPERATIONS LIMITED TETHER AMERICA': ['TETHER'], 'HARD ROCK': ['HARD ROCK'], 'MICRON TECHNOLOGY': ['MICRON TECHNOLOGY'], 'PARSONS': ['PARSONS']}
STATES = {'Qatar': 801, 'Saudi Arabia': 2721, 'United Arab Emirates': 815, 'Kuwait': 2745, 'Kazakhstan': 2753, 'Uzbekistan': 2776, 'Bahrain': 2754, 'Morocco': 2770}
def pick(c):
    return max(c, key=lambda i: (deg[i], N[i][4] != '', -i))
def match(donor, dtype):
    if dtype == 'state':
        if donor in STATES: return STATES[donor], 'state→FARA principal (government)', 1
        return None, '', 0
    if dtype in ('agg', 'refund'): return None, '', 0
    cands = set(); how = ''
    if dtype == 'org':
        ks = org_keys(donor)
        for k in ks:
            if k in ix_full: cands |= ix_full[k]; how = 'exact name'
        if not cands:
            for k in ks:
                for al in ALIAS.get(k, []):
                    for kk in (al,):
                        cands |= ix_full.get(kk, set()) | ix_core.get(core(kk) or '~', set())
                if cands: how = 'alias'; break
        if not cands:
            for k in ks:
                c = core(k)
                if c and c in ix_core: cands |= ix_core[c]; how = 'core name'
        cands = {i for i in cands if N[i][0] in ORGK}
        if cands: return pick(cands), how, 0 if how == 'exact name' else 1
    else:
        pk = person_key(donor.replace(' household', '').replace(' Household', ''))
        c = ix_p.get(pk, set())
        if len(c) == 1: return next(iter(c)), 'person name (unique)', 1
    return None, '', 0
if __name__ == '__main__':
    recs = list(csv.DictReader(open(sorted(glob.glob(f'{HERE}/evidence/donor_records_*.csv'))[-1])))
    out = []
    for r in recs:
        i, how, c = match(r['donor'], r['dtype'])
        out.append(dict(r, node=i if i is not None else '', node_kind=N[i][0] if i is not None else '', node_name=N[i][1] if i is not None else '', match=how, match_conf=c))
    fn = f'{HERE}/evidence/donor_matches_{TS}.csv'
    w = csv.DictWriter(open(fn, 'w', newline=''), fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
    m = [o for o in out if o['node'] != '']
    print(fn, len(out), 'matched', len(m))
    print(collections.Counter((o['entity'], o['node_kind']) for o in m))
    seen = set()
    for o in sorted(m, key=lambda o: -(float(o['amount'] or 0))):
        k = (o['donor'], o['node_name'])
        if k in seen: continue
        seen.add(k); print(o['entity'], '|', o['donor'], '->', o['node_kind'], o['node_name'], '|', o['match'], o['amount'])
