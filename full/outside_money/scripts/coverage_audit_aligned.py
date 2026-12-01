#!/usr/bin/env python3
"""IE and committee-totals coverage audit.

IE comparison uses the FEC two-year cycle of the expenditure/dissemination date,
not fec_election_yr (which can put 2024-dated IEs in the 2026 file). Totals are
compared only through the PAC summary (webk) coverage date. Same spender +
candidate + date + amount + support/oppose rows are collapsed to the highest
file number only when at least one row is an amendment (A*); all-new (N) same-
day same-amount rows are kept, because they can be genuine separate buys.

Post-coverage-date IEs stay in our file (they are real later spending) and are
reported separately, not in the coverage percentage.
"""
import csv,gzip,os,json,collections,re,datetime

BULK='/workspace/gop-lobby-graph/full/money_all/raw/fec_bulk'
IE='/workspace/gop-lobby-graph/full/outside_money/ie_expenditures_dedup_2010_2026.csv.gz'
OUT='/workspace/gop-lobby-graph/full/outside_money'
MAP_V2=json.load(open('/workspace/gop-lobby-graph/full/map/v2/map_v2.json'))
IDS=json.load(open('/workspace/gop-lobby-graph/full/map/v2/map_v2_ids.json'))['ids']
# v5 added members but S/C ids are unchanged at the front
ROWS=open('/workspace/gop-lobby-graph/full/map/v5/rows.txt').read().splitlines()
IDS5=json.load(open('/workspace/gop-lobby-graph/full/map/v5/ids.json'))
if isinstance(IDS5,dict) and 'ids' in IDS5: IDS5=IDS5['ids']

def mdy(d):
    d=(d or '').strip()
    if not d: return ''
    if len(d)>=10 and d[4]=='-': return d[:10]
    try:
        a,b,c=d.split('/'); return f'{int(c):04d}-{int(a):02d}-{int(b):02d}'
    except: return ''

def fl(x):
    try: return float(x or 0)
    except: return 0

def cycle_of_date(d):
    if not d or len(d)<4: return ''
    try:
        y=int(d[:4]); return str(y+y%2)
    except: return ''

# --- webk ---
WK={}  # (cid, cycle) -> dict
for y in range(2010,2027,2):
    yy=str(y)[2:]
    path=os.path.join(BULK,f'webk{yy}.txt')
    if not os.path.exists(path):
        continue
    nfields=None
    for line in open(path,encoding='latin-1'):
        f=line.rstrip('\n').split('|')
        if nfields is None: nfields=len(f)
        if len(f)<20: continue
        # standard PAC summary: 0=id 1=name 5=receipts 6=trans_from_aff 12=disb 13=trans_to_aff 23=IND_EXP 26=covg_end
        rec=dict(cid=f[0], name=f[1], cycle=str(y),
                 receipts=fl(f[5] if len(f)>5 else 0),
                 trans_from=fl(f[6] if len(f)>6 else 0),
                 disb=fl(f[12] if len(f)>12 else 0),
                 trans_to=fl(f[13] if len(f)>13 else 0),
                 ie=fl(f[23] if len(f)>23 else 0),
                 covg=mdy(f[26] if len(f)>26 else ''),
                 covg_raw=f[26] if len(f)>26 else '',
                 nfields=len(f))
        WK[(f[0],str(y))]=rec

# --- map money entities (S and C) ---
ents=[]
for i,row in enumerate(ROWS):
    parts=row.split('|')
    k=parts[0]
    if k not in ('S','C','B'): continue  # spenders, committees, bundlers
    name=parts[1]
    cid=''
    ident=IDS5[i] if i<len(IDS5) else ''
    # ids like SC00835959 or CC00075820 — strip kind letter(s) to C...
    m=re.search(r'(C\d{8})', ident or '')
    if m: cid=m.group(1)
    ents.append(dict(i=i,k=k,name=name,cid=cid,id=ident,sub=parts[3] if len(parts)>3 else ''))

# --- IE rows ---
def load_ie():
    rows=[]
    with gzip.open(IE,'rt') as f:
        for r in csv.DictReader(f):
            if str(r.get('quality_flag','')).startswith('excluded'): continue
            r['amt']=fl(r['amount'])
            r['dt']=r.get('exp_date') or r.get('dissem_date') or ''
            r['cy']=cycle_of_date(r['dt']) or ''
            try: r['fn']=int(r.get('fec_file_num') or 0)
            except: r['fn']=0
            r['am']=(r.get('amndt_ind') or '').strip().upper()
            rows.append(r)
    return rows

IES=load_ie()

def collapse_amendments(rs):
    g=collections.defaultdict(list)
    for r in rs:
        k=(r['spender_id'], r.get('cand_id') or r.get('cand_name'), r['dt'], round(r['amt'],2), r.get('support_oppose'))
        g[k].append(r)
    out=[]
    n_collapsed=0; extra=0.0
    for k,vs in g.items():
        if len(vs)>1 and any(v['am'].startswith('A') for v in vs):
            vs=sorted(vs, key=lambda r:r['fn'])
            out.append(vs[-1]); n_collapsed+=len(vs)-1; extra+=sum(v['amt'] for v in vs[:-1])
        else:
            out.extend(vs)
    return out, n_collapsed, extra

# IE audit rows
ie_rows=[]
by_spender=collections.defaultdict(list)
for r in IES:
    by_spender[r['spender_id']].append(r)

# all map S/C with a committee id, plus any spender with IE and webk among map
map_cids=set(e['cid'] for e in ents if e['cid'])
name_of={e['cid']:e['name'] for e in ents if e['cid']}
kind_of={e['cid']:e['k'] for e in ents if e['cid']}

# also include large webk IE committees even if only one map name
for e in ents:
    if not e['cid']: continue
    cid=e['cid']
    for cy in [str(y) for y in range(2010,2027,2)]:
        w=WK.get((cid,cy))
        rs_all=[r for r in by_spender.get(cid,[]) if r['cy']==cy]
        # also report if we have IEs or webk ie
        if not rs_all and (not w or (w['ie']==0 and e['k']!='S')):
            # still record S entities with zero in that cycle? skip to keep table useful
            if e['k']!='S':
                continue
        cut=w['covg'] if w else '9999-12-31'
        rscut=[r for r in rs_all if r['dt'] and (not w or r['dt']<=cut)]
        rscut,ncoll,extra=collapse_amendments(rscut)
        ours=sum(r['amt'] for r in rscut)
        after=sum(r['amt'] for r in rs_all if r['dt'] and w and r['dt']>cut)
        fec=w['ie'] if w else None
        pct='' if not fec else (ours/fec*100 if fec else 0)
        cands=set((r.get('cand_id') or r.get('cand_name')) for r in rscut)
        mems=set(r['bioguide'] for r in rscut if r.get('bioguide'))
        note=[]
        if after: note.append(f'${after:,.0f} after coverage date {w["covg_raw"]}')
        if ncoll: note.append(f'collapsed {ncoll} amendment dups (${extra:,.0f})')
        if e['k']=='S' and fec==0 and ours==0 and after==0:
            continue
        if fec is None and ours==0: continue
        ie_rows.append(dict(
            cid=cid, name=e['name'], kind=e['k'], cycle=cy,
            fec_ie=round(fec,2) if fec is not None else '',
            our_ie_through_covg=round(ours,2),
            coverage_pct=round(pct,1) if pct!='' else '',
            after_covg=round(after,2),
            covg_end=w['covg'] if w else '',
            our_candidates=len(cands),
            our_members=len(mems),
            amendment_dups_collapsed=ncoll,
            note='; '.join(note),
        ))

# write full IE audit
fn=os.path.join(OUT,'coverage_ie_aligned_2010_2026.csv')
fields=list(ie_rows[0].keys()) if ie_rows else []
with open(fn,'w',newline='') as f:
    w=csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(ie_rows)
print('wrote',fn,'n',len(ie_rows))

# Page COV: large 2024/2026 spenders (FEC IE >= $10M or Fairshake family or previous COV set) plus notable residuals
family={'C00835959','C00836221','C00848440'}
prev_names={'AB PAC','Americans for Prosperity Action','CLF','DCCC','Defend American Jobs','FF PAC','Fairshake','HMP','Make America Great Again','NO Going Back','Protect Progress','SLF PAC','SMP','United Democracy Project','WIN IT Back','WinSenate'}
cov=[]
for r in ie_rows:
    if r['cycle'] not in ('2024','2026'): continue
    fec=r['fec_ie'] or 0
    if r['cid'] in family or (isinstance(fec,float) and fec>=1e7) or any(r['name'].startswith(n) or n in r['name'] for n in prev_names):
        pct=f"{r['coverage_pct']:.1f}%" if r['coverage_pct']!='' else '—'
        after=f"${r['after_covg']:,.0f}" if r['after_covg'] else '—'
        cov.append([
            r['name'][:40], r['cycle'],
            f"${r['fec_ie']:,.0f}" if r['fec_ie']!='' else '—',
            f"${r['our_ie_through_covg']:,.0f}",
            pct,
            after,
            str(r['our_candidates']), str(r['our_members'])
        ])
cov.sort(key=lambda x:(x[0].lower(), x[1]))
open(os.path.join(OUT,'cov_page_rows.json'),'w').write(json.dumps(cov))
print('COV rows',len(cov))

# summary of 2024/2026 coverage quality for S with fec>=1e6
print('\n=== 2024/2026 map spenders FEC IE >= $1M (date-aligned, amendment-collapsed) ===')
print(f"{'name':36} cy   fec            ours           pct    after")
for r in ie_rows:
    if r['kind']!='S' or r['cycle'] not in ('2024','2026'): continue
    fec=r['fec_ie'] or 0
    if not isinstance(fec,float) or fec<1e6: continue
    print(f"{r['name'][:36]:36} {r['cycle']} {fec:14,.0f} {r['our_ie_through_covg']:14,.0f} {r['coverage_pct']:6}  {r['after_covg']:12,.0f}  {r['note'][:60]}")

# Fairshake family all cycles
print('\n=== Fairshake family all cycles ===')
for cid,nm in [('C00835959','Fairshake'),('C00836221','DAJ'),('C00848440','PP')]:
    for r in ie_rows:
        if r['cid']==cid:
            print(nm,r['cycle'],'fec',r['fec_ie'],'ours',r['our_ie_through_covg'],'pct',r['coverage_pct'],'after',r['after_covg'],r['note'])

# histogram of coverage for 2024/2026 S fec>=1e6
print('\n=== coverage buckets (S, 24/26, fec>=$1M) ===')
buckets=collections.Counter()
for r in ie_rows:
    if r['kind']!='S' or r['cycle'] not in ('2024','2026'): continue
    fec=r['fec_ie'] or 0
    if not isinstance(fec,float) or fec<1e6: continue
    p=r['coverage_pct']
    if p=='': buckets['no fec']; continue
    if 99<=p<=101: buckets['99-101']
    elif 95<=p<99: buckets['95-99']
    elif 101<p<=105: buckets['101-105']
    elif p<95: buckets[f'under95 ({p})']
    else: buckets[f'over105 ({r["name"][:24]} {r["cycle"]} {p})']
print(dict(buckets))
