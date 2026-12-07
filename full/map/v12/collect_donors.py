#!/usr/bin/env python3
"""v12: collect every donor record for Trump-controlled/directed vehicles into one table (append-only output, timestamped)."""
import json, gzip, glob, re, csv, datetime, collections
HERE = '/workspace/gop-lobby-graph/full/map/v12'
TS = datetime.datetime.now().strftime('%Y%m%d_%H%M')
def latest(p): return sorted(glob.glob(f'{HERE}/{p}'))[-1]
recs = []
def add(**k): recs.append(k)
# 1 manual
for r in json.load(open(latest('registry/donors_manual_*.json'))):
    add(entity=r['entity'], donor=r['donor'], dtype=r['dtype'], amount=r['amount'], date=r['date'], rel=r['rel'], basis=r['basis'], source=r['source'], confidence=r['confidence'], note=r['note'], src_id='')
# 2 FEC Form 13, 2025 (latest amended report + supplement)
for fn, fid in [(latest('raw/fec_1910509_*.fec'), '1910509'), (latest('raw/fec_1910510_*.fec'), '1910510')]:
    refunds = collections.defaultdict(float)
    L = open(fn, encoding='latin1').read().split('\n')
    for l in L:
        a = l.split('\x1c')
        if a[0] == 'F133': refunds[(a[6] or (a[8] + ' ' + a[7])).strip().upper()] += float(a[18] or 0)
    for l in L:
        a = l.split('\x1c')
        if a[0] != 'F132': continue
        name = a[6] if a[5] != 'IND' else ' '.join(x for x in [a[8], a[9], a[7], a[11]] if x)
        if 'UNITEMIZED' in name.upper(): 
            add(entity='INA25', donor='Unitemized donations (under $200)', dtype='agg', amount=float(a[18]), date=a[17], rel='donation', basis='FEC Form 13 line', source=f'https://docquery.fec.gov/cgi-bin/forms/C00894162/{fid}/', confidence='high', note='aggregate', src_id=fid); continue
        d = a[17]; date = f'{d[:4]}-{d[4:6]}-{d[6:]}'
        add(entity='INA25', donor=name.strip(), dtype={'IND': 'ind', 'ORG': 'org', 'PAC': 'org'}.get(a[5], 'org'), amount=float(a[18]), date=date, rel='donation', basis='FEC Form 13 (itemized donation)', source=f'https://docquery.fec.gov/cgi-bin/forms/C00894162/{fid}/', confidence='high', note=f'{a[14]}, {a[15]}', src_id=f'{fid}:{a[2]}', city=a[14], state=a[15])
    for k, v in refunds.items():
        add(entity='INA25', donor=k, dtype='refund', amount=-v, date='', rel='refund', basis='FEC Form 13 refund (F133)', source=f'https://docquery.fec.gov/cgi-bin/forms/C00894162/{fid}/', confidence='high', note='refund', src_id=fid)
# 3 FEC 2017 Schedule A (F13), dedupe exact duplicates (amended paper reports)
seen = set()
for l in gzip.open(latest('raw/fec_schedule_a_C00629584_*.jsonl.gz'), 'rt'):
    r = json.loads(l)
    nm = r['contributor_name'] or ' '.join(x for x in [r.get('contributor_first_name'), r.get('contributor_middle_name'), r.get('contributor_last_name'), r.get('contributor_suffix')] if x)
    k = (nm.upper(), r['contribution_receipt_date'], r['contribution_receipt_amount'])
    if k in seen: continue
    seen.add(k)
    ind = bool(r.get('contributor_first_name')) and not r['contributor_name']
    add(entity='INA17', donor=nm.strip(), dtype='ind' if ind else 'org', amount=r['contribution_receipt_amount'], date=(r['contribution_receipt_date'] or '')[:10], rel='donation', basis='FEC Form 13 (itemized, FEC API)', source=r.get('pdf_url') or 'https://www.fec.gov/data/receipts/?committee_id=C00629584', confidence='high', note=f"{r.get('contributor_city')}, {r.get('contributor_state')}", src_id=r.get('image_number') or '', city=r.get('contributor_city'), state=r.get('contributor_state'))
# 4 LD-203 honorary / library items to Trump vehicles (dedupe amended filings)
P = [('LIB', re.compile(r'TRUMP PRESIDENTIAL LIBRARY', re.I), '2024-11-01'), ('F250', re.compile(r'FREEDOM ?250', re.I), '2025-01-01'),
     ('TKCF', re.compile(r'TRUMP KENNEDY CENTER FOUNDATION', re.I), '2025-01-01'), ('KC', re.compile(r'KENNEDY CENTER', re.I), '2025-02-12'),
     ('BALL', re.compile(r'TRUST FOR THE NATIONAL MALL', re.I), '2025-07-01')]
best = {}
for l in gzip.open(latest('raw/ld203_trump_vehicles_*.jsonl.gz'), 'rt'):
    r = json.loads(l)
    for j, it in enumerate(r['contribution_items']):
        if it['contribution_type'] in ('feca', 'pic'): continue
        pay = it['payee_name'] or ''
        for ent, rx, d0 in P:
            if rx.search(pay):
                if (it['date'] or '') < d0: break
                k = (r['registrant']['id'], it['contribution_type'], pay.upper(), (it['honoree_name'] or '').upper(), it['date'], it['amount'])
                # keep the latest posted filing per identical item; count repeats inside one filing
                cur = best.get(k)
                key2 = (r['dt_posted'], r['filing_uuid'])
                if cur is None or key2 > cur[0]:
                    n_in = sum(1 for x in r['contribution_items'] if (x['contribution_type'], (x['payee_name'] or '').upper(), (x['honoree_name'] or '').upper(), x['date'], x['amount']) == k[1:])
                    best[k] = (key2, ent, r, it, n_in)
                break
for k, (key2, ent, r, it, n_in) in best.items():
    for _ in range(n_in):
        add(entity=ent, donor=r['registrant']['name'], dtype='org', amount=float(it['amount']), date=it['date'], rel='donation', basis=f"LD-203 {it['contribution_type_display']} ({r['filing_year']} {r['filing_period_display']})", source=r['filing_document_url'], confidence='high', note=f"payee {it['payee_name']}; honoree {it['honoree_name'][:160]}", src_id=r['filing_uuid'])
# 5 Trump Foundation 990-PF Schedule B, TY2010-2013 (IRS e-file XML via furp.org)
for fn in sorted(glob.glob(f'{HERE}/raw/trump_foundation_990pf/furp_*.xml')):
    t = open(fn, errors='ignore').read()
    yr = re.search(r'<TaxYe?a?r>(\d{4})<', t).group(1)
    fid = re.search(r'furp_(\d+)_', fn).group(1)
    for _tag, g in re.findall(r'<(ContributorInformation(?:Grp)?|ContributorInfo)>(.*?)</\1>', t, flags=re.S):
        nm = ' '.join(re.findall(r'<(?:ContributorPersonNm|ContributorPersonName|ContributorNameIndividual|ContributorNameBusiness|BusinessNameLine1(?:Txt)?)>([^<]+)<', g)).strip()
        if not nm:
            nm = ' '.join(re.findall(r'<BusinessNameLine1>([^<]+)<', g))
        amt = re.findall(r'<(?:TotalContributionsAmt|AggregateContributions|TotalContributions)>([^<]+)<', g)
        add(entity='DJTF', donor=nm, dtype='org' if re.search(r'INC|CORP|LLC|FOUNDATION|FIRM|CENTRAL|UNIVERSAL|INSTITUTE|KOMMUNICATIONS|MILLS|CO\b|PC\b', nm) else 'ind', amount=float(amt[0]) if amt else None, date=yr, rel='donation', basis=f'IRS Form 990-PF Schedule B, tax year {yr} (public for private foundations)', source=f'https://furp.org/filing/{fid}', confidence='high', note='', src_id=fid)
# SAG -> MAGA Inc outflow handled in build (edge between existing nodes)
out = f'{HERE}/evidence/donor_records_{TS}.csv'
cols = ['entity', 'donor', 'dtype', 'amount', 'date', 'rel', 'basis', 'source', 'confidence', 'note', 'src_id', 'city', 'state']
with open(out, 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols, extrasaction='ignore'); w.writeheader()
    for r in recs: w.writerow({c: r.get(c, '') for c in cols} | {'_pulled': ''} if False else {c: r.get(c, '') for c in cols})
c = collections.Counter(r['entity'] for r in recs); s = collections.defaultdict(float)
for r in recs:
    if r['amount'] and r['rel'] not in ('pledge',): s[r['entity']] += r['amount']
print(out, len(recs)); print(c); print({k: round(v) for k, v in s.items()})
