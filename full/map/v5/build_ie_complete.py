#!/usr/bin/env python3
"""Rebuild independent-expenditure and committee-transfer edges, 2010-2026.

- IE: FEC bulk independent_expenditure_{year}.csv for every cycle 2010-2026
  (Schedule E + 24/48-hour reports). Dedup (spe_id, tran_id) keeping the
  highest file_num. Match candidates to current AND historical members.
- Transfers and PAC contributions: stream itoth (and itpas2) for every
  super PAC / hybrid / IE spender already on the map, plus committees they
  funded. 24A/24E are left to the IE file so they are not double-counted.
- Never overwrites prior outputs: previous CSVs are copied to *.prev_<stamp>.*
- No FEC API key is used.
"""
from __future__ import annotations
import csv, json, os, sys, shutil, datetime, collections, zipfile, re, gzip, io

HERE = os.path.dirname(os.path.abspath(__file__))
OM = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(OM, '..', '..'))
IEH = os.path.join(OM, 'raw', 'ie_hist')
BULK = os.path.join(REPO, 'full', 'money_all', 'raw', 'fec_bulk')
MAP = os.path.join(REPO, 'full', 'map')
NOW = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
STAMP = datetime.datetime.now().astimezone().strftime('%Y%m%d_%H%M')
BASE_MONTH = (2009, 1)  # month index 0

def prev_copy(path):
    if os.path.exists(path):
        root, ext = os.path.splitext(path)
        if path.endswith('.csv.gz'):
            dest = path[:-7] + f'.prev_{STAMP}.csv.gz'
        else:
            dest = f'{root}.prev_{STAMP}{ext}'
        shutil.copy2(path, dest)
        return dest
    return None

def mi(d):
    """Return month index from 2009-01, or None."""
    if not d:
        return None
    d = d.strip()
    y = m = None
    if re.match(r'^\d{4}-\d{2}', d):
        y, m = int(d[:4]), int(d[5:7])
    else:
        for fmt in ('%d-%b-%y', '%d-%b-%Y', '%m/%d/%Y', '%m%d%Y'):
            try:
                dt = datetime.datetime.strptime(d, fmt)
                y, m = dt.year, dt.month
                break
            except ValueError:
                continue
    if y is None:
        return None
    idx = (y - BASE_MONTH[0]) * 12 + (m - BASE_MONTH[1])
    return max(0, min(215, idx))  # 2009-01 .. 2026-12

def iso_date(d):
    if not d:
        return ''
    d = d.strip()
    if re.match(r'^\d{4}-\d{2}-\d{2}', d):
        return d[:10]
    for fmt in ('%d-%b-%y', '%d-%b-%Y', '%m/%d/%Y', '%m%d%Y'):
        try:
            return datetime.datetime.strptime(d, fmt).date().isoformat()
        except ValueError:
            continue
    return ''

def load_members():
    """Every legislator with a bioguide, including historical. FEC ids mapped."""
    mems = {}
    fec2bio = {}
    for fn in ('legislators-current.json', 'legislators-historical.json'):
        current = 'current' in fn
        for rec in json.load(open(os.path.join(REPO, 'raw', fn))):
            bio = rec['id']['bioguide']
            terms = rec.get('terms') or []
            last = terms[-1] if terms else {}
            served_from = min((t['start'] for t in terms), default='')
            served_to = max((t.get('end') or '9999-12-31' for t in terms), default='')
            served_2009 = any((t.get('end') or '9999') >= '2009-01-01' and t['start'] <= '2026-12-31' for t in terms)
            party = last.get('party') or ''
            p = 'D' if party.startswith('Demo') else 'R' if party.startswith('Repub') else 'I' if party.startswith('Ind') else 'U'
            ch = last.get('type', '')  # sen/rep
            st = last.get('state', '')
            office = ('S-' if ch == 'sen' else 'H-') + st if st else ch
            name = rec['name'].get('official_full') or (rec['name'].get('first', '') + ' ' + rec['name'].get('last', ''))
            fecs = list(rec['id'].get('fec') or [])
            entry = dict(bio=bio, name=name, party=p, party_name=party, office=office, state=st,
                         chamber=ch, fec=fecs, current=current, served_from=served_from,
                         served_to=served_to, served_2009plus=served_2009, last_end=last.get('end') or '')
            # prefer current file if both (shouldn't happen)
            if bio not in mems or current:
                mems[bio] = entry
            for f in fecs:
                fec2bio[f] = bio
    return mems, fec2bio

def load_map_spenders():
    d = json.load(open(os.path.join(MAP, 'v2', 'map_v2.json')))
    ids = json.load(open(os.path.join(MAP, 'v2', 'map_v2_ids.json')))['ids']
    spenders = {}  # fec_id -> {idx, name, id}
    members = {}
    for i, r in enumerate(d['rows']):
        kind, name, *rest = r.split('|')
        iid = ids[i]
        if kind == 'S' and iid.startswith('S') and len(iid) >= 10:
            cid = iid[1:]  # SC00835959 -> C00835959? wait id is SC00835959, so [1:] is C00835959. Good.
            spenders[cid] = dict(idx=i, name=name, id=iid)
        if kind == 'M':
            members[iid[1:] if iid.startswith('M') else iid] = dict(idx=i, name=name, id=iid)
    return d, ids, spenders, members

TPN = {'O':'super_pac_ie_only','U':'single_candidate_ie','V':'hybrid_pac_nonqualified','W':'hybrid_pac_qualified',
       'N':'pac_nonqualified','Q':'pac_qualified','X':'party_nonqualified','Y':'party_qualified',
       'I':'ie_filer_not_committee','C':'communication_cost','E':'electioneering'}

def load_cm():
    CM = {}
    for c in ('10','12','14','16','18','20','22','24','26'):
        p = os.path.join(BULK, f'cm{c}.txt')
        if not os.path.exists(p):
            continue
        for l in open(p, encoding='latin-1'):
            f = l.rstrip('\n').split('|')
            if f and f[0] and f[0] not in CM:
                CM[f[0]] = dict(name=f[1], tp=f[9] if len(f)>9 else '', party=f[10] if len(f)>10 else '', connected=f[13] if len(f)>13 else '')
    return CM

def rebuild_ie(mems, fec2bio, CM):
    rows = {}
    raw = 0
    by_year_raw = {}
    for y in range(2010, 2027, 2):
        path = os.path.join(IEH, f'independent_expenditure_{y}.csv')
        n = 0
        for r in csv.DictReader(open(path, encoding='latin-1')):
            raw += 1; n += 1
            k = (r['spe_id'], r['tran_id']) if r.get('tran_id') else (r['spe_id'], r.get('file_num'), r.get('image_num'), r.get('exp_amo'))
            fn = int(r['file_num'] or 0)
            if k not in rows or fn >= int(rows[k].get('file_num') or 0):
                r['_y'] = str(y)
                rows[k] = r
        by_year_raw[y] = n
    out = []
    for r in rows.values():
        try:
            amt = float(r['exp_amo'] or 0)
        except ValueError:
            amt = 0
        bio = fec2bio.get(r.get('cand_id') or '')
        m = mems.get(bio) if bio else None
        cm = CM.get(r['spe_id'], {})
        exp = iso_date(r.get('exp_date')) or iso_date(r.get('dissem_dt')) or iso_date(r.get('receipt_dat'))
        dissem = iso_date(r.get('dissem_dt'))
        tid = r.get('tran_id') or ''
        qf = 'ok'
        if tid.startswith('WFT') and amt >= 1e6:
            qf = 'excluded_implausible_webform'
        elif tid.startswith('WFT'):
            qf = 'webform_filer'
        out.append(dict(
            spender_id=r['spe_id'], spender_name=(r.get('spe_nam') or '').strip(),
            spender_type=TPN.get(cm.get('tp',''), cm.get('tp','') or 'not_in_committee_master'),
            spender_connected_org=cm.get('connected',''),
            cand_id=r.get('cand_id') or '', cand_name=r.get('cand_name') or '',
            bioguide=bio or '', member=m['name'] if m else '', member_party=m['party'] if m else '',
            member_current='Y' if m and m['current'] else ('N' if m else ''),
            office=r.get('can_office') or '', state=r.get('can_office_state') or '',
            district=r.get('can_office_dis') or '', cand_party=r.get('cand_pty_aff') or '',
            support_oppose=r.get('sup_opp') or '', amount=amt,
            exp_date=exp, dissem_date=dissem, purpose=r.get('pur') or '', payee=r.get('pay') or '',
            election_type=r.get('ele_type') or '', fec_file_num=r.get('file_num') or '',
            amndt_ind=r.get('amndt_ind') or '', tran_id=tid, image_num=r.get('image_num') or '',
            fec_url=(f"https://docquery.fec.gov/cgi-bin/fecimg/?{r['image_num']}" if r.get('image_num') else ''),
            fec_election_yr=r.get('fec_election_yr') or '', bulk_file_year=r['_y'],
            quality_flag=qf, computed_at=NOW))
    return out, raw, by_year_raw

def write_gz_csv(path, rows, fields=None):
    if not rows:
        return
    fields = fields or list(rows[0].keys())
    prev_copy(path)
    with gzip.open(path, 'wt', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction='ignore')
        w.writeheader(); w.writerows(rows)

def write_csv(path, rows, fields=None):
    if not rows:
        open(path, 'w').write('')
        return
    fields = fields or list(rows[0].keys())
    prev_copy(path)
    with open(path, 'w', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction='ignore')
        w.writeheader(); w.writerows(rows)

def aggregate_member_edges(out):
    agg = collections.defaultdict(lambda: dict(amount=0.0, n=0, first='9999', last='', months=collections.defaultdict(float)))
    for o in out:
        if not o['bioguide'] or o['quality_flag'].startswith('excluded'):
            continue
        so = {'S': 'support', 'O': 'oppose'}.get(o['support_oppose'], o['support_oppose'] or 'unspecified')
        # cycle from election year if even, else from exp date
        ey = o['fec_election_yr'] or ''
        try:
            cy = str(int(ey) + (int(ey) % 2)) if ey else (str((int(o['exp_date'][:4]) + int(o['exp_date'][:4]) % 2)) if o['exp_date'] else o['bulk_file_year'])
        except Exception:
            cy = o['bulk_file_year']
        k = (o['spender_id'], o['bioguide'], so, cy)
        a = agg[k]
        a.update(spender_name=o['spender_name'], spender_type=o['spender_type'],
                 spender_connected_org=o['spender_connected_org'], member=o['member'],
                 member_party=o['member_party'], member_current=o['member_current'], cand_id=o['cand_id'])
        a['amount'] += o['amount']; a['n'] += 1
        if o['exp_date']:
            a['first'] = min(a['first'], o['exp_date']); a['last'] = max(a['last'], o['exp_date'])
            ix = mi(o['exp_date'])
            if ix is not None:
                a['months'][ix] += o['amount']
    E = []
    for k, a in agg.items():
        E.append(dict(spender_id=k[0], spender_name=a['spender_name'], spender_type=a['spender_type'],
                      spender_connected_org=a['spender_connected_org'], bioguide=k[1], member=a['member'],
                      member_party=a['member_party'], member_current=a['member_current'],
                      support_oppose=k[2], cycle=k[3], usd=round(a['amount'], 2), n_expenditures=a['n'],
                      first_date='' if a['first']=='9999' else a['first'], last_date=a['last'],
                      months_json=json.dumps({str(m): round(v, 2) for m, v in sorted(a['months'].items())}),
                      source='FEC bulk independent_expenditure 2010-2026 (Sched E + 24/48h), deduped',
                      computed_at=NOW))
    E.sort(key=lambda e: -e['usd'])
    return E

# Transaction types that are committee-to-committee money (not IEs)
OUT_TYPES = {'24G', '22G', '22J', '22K', '22H', '24K', '24Z', '24C', '24F', '24I', '24T'}
IN_TYPES = {'18G', '18J', '18K', '18H', '11C', '12G'}  # receipts; invert to source->filer

def stream_itoth(path, keep_ids):
    """Yield parsed itoth rows where filer or other_id is in keep_ids."""
    z = zipfile.ZipFile(path)
    name = z.namelist()[0]
    with z.open(name) as raw:
        for line in raw:
            # cheap prefilter
            s = line.decode('latin-1').rstrip('\n')
            f = s.split('|')
            if len(f) < 16:
                continue
            filer, tp, oid = f[0], f[5], f[15]
            if filer not in keep_ids and oid not in keep_ids:
                continue
            memo_cd = f[18] if len(f) > 18 else ''
            yield dict(filer=filer, amndt=f[1], rpt=f[2], pgi=f[3], image=f[4], tp=tp,
                       entity=f[6], name=f[7], city=f[8], state=f[9], date=iso_date(f[13]) or iso_date(f[13]),
                       raw_date=f[13], amount=float(f[14] or 0), other_id=oid,
                       tran_id=f[16] if len(f)>16 else '', file_num=f[17] if len(f)>17 else '',
                       memo_cd=memo_cd, memo_text=f[19] if len(f)>19 else '',
                       sub_id=f[20] if len(f)>20 else '')

def stream_pas2(path, keep_ids):
    """itpas2: committee contributions to candidates (and some committees)."""
    # fields: https://www.fec.gov/campaign-finance-data/contributions-committees-candidates-file-description/
    # 0 CMTE_ID 5 TRANSACTION_TP 7 NAME 13 DT 14 AMT 15 OTHER_ID 16 CAND_ID ...
    z = zipfile.ZipFile(path)
    name = z.namelist()[0]
    with z.open(name) as raw:
        for line in raw:
            f = line.decode('latin-1').rstrip('\n').split('|')
            if len(f) < 16:
                continue
            if f[0] not in keep_ids:
                continue
            cand = f[16] if len(f) > 16 else ''
            yield dict(filer=f[0], amndt=f[1], rpt=f[2], pgi=f[3], image=f[4], tp=f[5],
                       entity=f[6], name=f[7], date=iso_date(f[13]), raw_date=f[13],
                       amount=float(f[14] or 0), other_id=f[15], cand_id=cand,
                       tran_id=f[17] if len(f)>17 else '', file_num=f[18] if len(f)>18 else '',
                       memo_cd=f[19] if len(f)>19 else '', memo_text=f[20] if len(f)>20 else '')

def webk_totals():
    # field 5 receipts, 6 trans_from_aff, 12 disb, 13 trans_to_aff, 22 contrib_to_other, 23 ind_exp
    out = {}
    for cyc, fn in (('2024', 'webk24.txt'), ('2026', 'webk26.txt')):
        p = os.path.join(BULK, fn)
        if not os.path.exists(p):
            continue
        for line in open(p, encoding='latin-1'):
            f = line.rstrip('\n').split('|')
            if len(f) < 27:
                continue
            def fl(i):
                try:
                    return float(f[i] or 0)
                except ValueError:
                    return 0.0
            out[(f[0], cyc)] = dict(name=f[1], tp=f[2], receipts=fl(5), trans_from_aff=fl(6),
                                    disb=fl(12), trans_to_aff=fl(13), contrib_to_other=fl(22),
                                    ind_exp=fl(23), covg_end=f[26], source=fn)
    return out

def main():
    print('loading members and map', flush=True)
    mems, fec2bio = load_members()
    print('members', len(mems), 'fec ids', len(fec2bio), flush=True)
    dmap, map_ids, spenders, map_members = load_map_spenders()
    print('map spenders', len(spenders), 'map members', len(map_members), flush=True)
    CM = load_cm()

    print('rebuilding IEs 2010-2026', flush=True)
    ie_rows, raw, by_year_raw = rebuild_ie(mems, fec2bio, CM)
    print('raw', raw, 'dedup', len(ie_rows), flush=True)
    write_gz_csv(os.path.join(OM, 'ie_expenditures_dedup_2010_2026.csv.gz'), ie_rows)
    # also refresh the live 2023-26-style file? keep old file; new name is explicit.

    E = aggregate_member_edges(ie_rows)
    write_csv(os.path.join(OM, 'edges_ie_spender_to_member_2010_2026.csv'), E)
    print('member IE edges', len(E), 'members', len({e['bioguide'] for e in E}), 'spenders', len({e['spender_id'] for e in E}), flush=True)

    # Affiliates: start with map spenders, add committees they transferred to / from
    keep = set(spenders)
    # first pass transfers among known, then expand once
    transfers = []
    contribs = []  # committee -> candidate (24K to CCM / pas2)
    itoth_files = []
    for y in (2024, 2026, 2022, 2020, 2018, 2016, 2014, 2012, 2010):
        yy = str(y)[2:]
        p = os.path.join(BULK, f'oth{yy}.zip')
        if os.path.exists(p):
            itoth_files.append((str(y), p))
        # earlier oth may not be downloaded yet

    # If only 24/26 present, say so
    print('itoth files', [y for y,_ in itoth_files], flush=True)

    seen_sub = set()
    for cyc, p in itoth_files:
        n = 0
        for r in stream_itoth(p, keep):  # first pass only map spenders as filer or other
            n += 1
            if r['memo_cd'] == 'X':
                continue
            key = (r['filer'], r['tran_id'] or r['sub_id'], r['amount'], r['date'])
            if key in seen_sub:
                continue
            seen_sub.add(key)
            r['cycle'] = cyc
            oid = r['other_id']
            if r['tp'] in OUT_TYPES and oid.startswith('C') and len(oid) == 9:
                transfers.append(dict(from_id=r['filer'], to_id=oid, to_name=r['name'], tp=r['tp'],
                                      usd=r['amount'], date=r['date'], cycle=cyc, tran_id=r['tran_id'],
                                      image=r['image'], memo=r['memo_text'], direction='outbound',
                                      computed_at=NOW))
                if r['filer'] in spenders:
                    keep.add(oid)  # expand affiliates
            elif r['tp'] in IN_TYPES and oid.startswith('C') and len(oid) == 9:
                # receipt: source is other_id, dest is filer
                transfers.append(dict(from_id=oid, to_id=r['filer'], to_name='', tp=r['tp'] + '_in',
                                      usd=r['amount'], date=r['date'], cycle=cyc, tran_id=r['tran_id'],
                                      image=r['image'], memo=r['memo_text'], direction='inbound_inverted',
                                      computed_at=NOW))
                if r['filer'] in spenders:
                    keep.add(oid)
            elif r['tp'] in ('24K', '24Z') and (oid.startswith('H') or oid.startswith('S') or oid.startswith('P') or (len(oid)==9 and oid[0] in 'HSP')):
                contribs.append(dict(from_id=r['filer'], cand_id=oid, cand_name=r['name'], tp=r['tp'],
                                     usd=r['amount'], date=r['date'], cycle=cyc, tran_id=r['tran_id'],
                                     source='itoth', computed_at=NOW))
        print(' itoth', cyc, 'kept-prefilter lines with map ids', n, 'transfers so far', len(transfers), flush=True)

    # pas2 for map spenders (+ affiliates just added)
    for y in (2024, 2026, 2022, 2020, 2018, 2016, 2014, 2012, 2010):
        yy = str(y)[2:]
        p = os.path.join(BULK, f'pas2{yy}.zip')
        if not os.path.exists(p):
            continue
        n = 0
        for r in stream_pas2(p, spenders):  # only original map spenders' direct contributions
            if r['memo_cd'] == 'X':
                continue
            n += 1
            cid = r['cand_id'] or r['other_id']
            contribs.append(dict(from_id=r['filer'], cand_id=cid, cand_name=r['name'], tp=r['tp'],
                                 usd=r['amount'], date=r['date'], cycle=str(y), tran_id=r['tran_id'],
                                 source='itpas2', computed_at=NOW))
        print(' pas2', y, 'rows', n, flush=True)

    write_csv(os.path.join(OM, 'edges_committee_transfers_2024_2026.csv'), transfers)
    write_csv(os.path.join(OM, 'edges_spender_to_candidate_contrib.csv'), contribs)

    # Aggregate transfers (prefer outbound 24G over inbound invert of same dollars)
    t_out = collections.defaultdict(lambda: dict(usd=0.0, n=0, first='9999', last='', months=collections.defaultdict(float), tps=set(), names=''))
    for t in transfers:
        if t['direction'] != 'outbound':
            continue
        k = (t['from_id'], t['to_id'])
        a = t_out[k]
        a['usd'] += t['usd']; a['n'] += 1; a['names'] = t['to_name'] or a['names']; a['tps'].add(t['tp'])
        if t['date']:
            a['first'] = min(a['first'], t['date']); a['last'] = max(a['last'], t['date'])
            ix = mi(t['date'])
            if ix is not None:
                a['months'][ix] += t['usd']
    Tagg = [dict(from_id=k[0], to_id=k[1], to_name=a['names'], tps='|'.join(sorted(a['tps'])),
                 usd=round(a['usd'], 2), n=a['n'], first_date='' if a['first']=='9999' else a['first'],
                 last_date=a['last'], months_json=json.dumps({str(m): round(v, 2) for m, v in sorted(a['months'].items())}),
                 computed_at=NOW) for k, a in t_out.items()]
    Tagg.sort(key=lambda e: -e['usd'])
    write_csv(os.path.join(OM, 'edges_committee_transfers_agg.csv'), Tagg)

    # Coverage audit for every map spender
    WK = webk_totals()
    # our IE totals by spender x cycle (ok rows, all candidates)
    our = collections.defaultdict(lambda: dict(usd=0.0, n=0, n_cand=set(), n_mem=set(), usd_mem=0.0))
    for o in ie_rows:
        if o['quality_flag'].startswith('excluded'):
            continue
        ey = o['fec_election_yr'] or o['bulk_file_year']
        try:
            cy = str(int(ey) + (int(ey) % 2))
        except Exception:
            cy = ey
        if cy not in ('2024', '2026', '2022', '2020', '2018', '2016', '2014', '2012', '2010'):
            # bin by year of date
            if o['exp_date']:
                y = int(o['exp_date'][:4]); cy = str(y + y % 2)
        a = our[(o['spender_id'], cy)]
        a['usd'] += o['amount']; a['n'] += 1
        if o['cand_id']:
            a['n_cand'].add(o['cand_id'])
        if o['bioguide']:
            a['n_mem'].add(o['bioguide']); a['usd_mem'] += o['amount']

    audit = []
    for sid, info in sorted(spenders.items(), key=lambda x: x[1]['name']):
        for cyc in ('2024', '2026'):
            w = WK.get((sid, cyc), {})
            a = our.get((sid, cyc), dict(usd=0, n=0, n_cand=set(), n_mem=set(), usd_mem=0))
            fec_ie = w.get('ind_exp', None)
            pct = (a['usd'] / fec_ie * 100) if fec_ie else None
            audit.append(dict(
                spender_id=sid, spender_name=info['name'], cycle=cyc,
                fec_ind_exp=fec_ie if fec_ie is not None else '',
                fec_receipts=w.get('receipts', ''), fec_disb=w.get('disb', ''),
                fec_trans_to_aff=w.get('trans_to_aff', ''), fec_trans_from_aff=w.get('trans_from_aff', ''),
                fec_covg_end=w.get('covg_end', ''),
                our_ie_usd=round(a['usd'], 2), our_ie_rows=a['n'],
                our_candidates=len(a['n_cand']), our_members=len(a['n_mem']),
                our_ie_usd_to_members=round(a['usd_mem'], 2),
                coverage_pct_of_fec_ie=('' if pct is None else round(pct, 1)),
                on_map='Y', computed_at=NOW))
    audit.sort(key=lambda r: -(r['fec_ind_exp'] or 0))
    write_csv(os.path.join(OM, 'coverage_audit_map_spenders.csv'), audit)

    # Validation: Fairshake family vs named candidates
    FAM = {
        'C00835959': 'Fairshake',
        'C00836221': 'Defend American Jobs',
        'C00848440': 'Protect Progress',
    }
    targets = {
        'Gallego': dict(bio='G000574', fecs=['S4AZ00139', 'H4AZ07043'], want='support'),
        'Porter': dict(bio='P000618', fecs=['S4CA00522', 'H8CA45130'], want='oppose'),
        'Brown': dict(bio='B000944', fecs=['S6OH00163', 'H2OH13033'], want='oppose'),
        'Moreno': dict(bio='M001242', fecs=['S4OH00192'], want='support'),
    }
    val = dict(computed_at=NOW, family=FAM, cases={})
    for label, t in targets.items():
        recs = [o for o in ie_rows if not o['quality_flag'].startswith('excluded') and (
            o['bioguide'] == t['bio'] or o['cand_id'] in t['fecs'] or t['bio'] and t['bio'] in (o['bioguide'],)
        ) and o['spender_id'] in FAM]
        by = collections.defaultdict(lambda: dict(usd=0.0, n=0, first='', last='', so=''))
        for o in recs:
            so = {'S': 'support', 'O': 'oppose'}.get(o['support_oppose'], o['support_oppose'])
            k = (o['spender_id'], so, o['fec_election_yr'] or o['bulk_file_year'])
            a = by[k]; a['usd'] += o['amount']; a['n'] += 1; a['so'] = so
            if o['exp_date']:
                a['first'] = min(a['first'] or o['exp_date'], o['exp_date'])
                a['last'] = max(a['last'], o['exp_date'])
        val['cases'][label] = dict(expected=t, rows=[{
            'spender': FAM[k[0]], 'spender_id': k[0], 'support_oppose': v['so'], 'cycle': k[2],
            'usd': round(v['usd'], 2), 'n': v['n'], 'first': v['first'], 'last': v['last']
        } for k, v in sorted(by.items(), key=lambda x: -x[1]['usd'])],
            total_usd=round(sum(v['usd'] for v in by.values()), 2))
    # family transfer totals
    val['transfers'] = [t for t in Tagg if t['from_id'] in FAM or t['to_id'] in FAM]
    val['webk_family'] = {f'{sid} {cyc}': WK.get((sid, cyc)) for sid in FAM for cyc in ('2024', '2026')}
    json.dump(val, open(os.path.join(OM, 'validation_fairshake.json'), 'w'), indent=2)

    # stats
    ok = [o for o in ie_rows if not o['quality_flag'].startswith('excluded')]
    st = dict(
        computed_at=NOW, raw_rows=raw, raw_by_year=by_year_raw, dedup_rows=len(ie_rows),
        usd_all_ok=round(sum(o['amount'] for o in ok)),
        usd_to_members=round(sum(o['amount'] for o in ok if o['bioguide'])),
        members_matched=len({o['bioguide'] for o in ok if o['bioguide']}),
        current_members=len({o['bioguide'] for o in ok if o['member_current']=='Y'}),
        former_members=len({o['bioguide'] for o in ok if o['member_current']=='N'}),
        edges_member=len(E),
        map_spenders=len(spenders),
        transfer_rows=len(transfers), transfer_pairs=len(Tagg),
        itoth_cycles=[y for y,_ in itoth_files],
        pas2_contrib_rows=len(contribs),
    )
    json.dump(st, open(os.path.join(OM, 'ie_complete_stats.json'), 'w'), indent=2)
    print(json.dumps(st, indent=2))
    print('validation totals:')
    for label, c in val['cases'].items():
        print(' ', label, c['total_usd'], c['rows'][:4])

if __name__ == '__main__':
    main()
