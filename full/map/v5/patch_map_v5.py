#!/usr/bin/env python3
"""Build v5 map data: complete IEs for map spenders (2010-2026), historical members,
affiliate transfers, via-affiliate IE ties, 2009-base date encoding."""
from __future__ import annotations
import csv, json, os, re, gzip, math, collections, datetime, shutil

REPO = '/workspace/gop-lobby-graph'
OM = os.path.join(REPO, 'full', 'outside_money')
OUT = '/workspace/mapbuild/v5'
os.makedirs(OUT, exist_ok=True)
NOW = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
SHIFT = 144  # 2009-01 -> 2021-01
NMON = 216
IESUP, IEOPP = 21, 22
SPACTRANS, IESUPVIA, IEOPPVIA = 46, 47, 48
BUB = {'d': [240, 350, 197, 276], 'r': [760, 350, 200, 280], 'x': [500, 350, 55, 300]}

def b36(n):
    n = int(round(n)); s = ''; n = max(0, n)
    if n == 0: return '0'
    while n:
        s = '0123456789abcdefghijklmnopqrstuvwxyz'[n % 36] + s
        n //= 36
    return s

def m36(m):
    s = b36(m)
    return s.zfill(2)

def load_members():
    mems = {}
    fec2 = {}
    NICK = {'KATHERINE':'KATIE','KATIE':'KATHERINE','JAMES':'JIM','JIM':'JAMES','WILLIAM':'BILL','BILL':'WILLIAM',
            'ROBERT':'BOB','BOB':'ROBERT','ROBERT':'ROB','ROB':'ROBERT','MICHAEL':'MIKE','MIKE':'MICHAEL',
            'JOSEPH':'JOE','JOE':'JOSEPH','ANDREW':'ANDY','ANDY':'ANDREW','THOMAS':'TOM','TOM':'THOMAS',
            'RICHARD':'DICK','DICK':'RICHARD','RICHARD':'RICK','RICK':'RICHARD','CHRISTOPHER':'CHRIS','CHRIS':'CHRISTOPHER',
            'STEPHEN':'STEVE','STEVEN':'STEVE','STEVE':'STEVEN','DANIEL':'DAN','DAN':'DANIEL','CHARLES':'CHUCK','CHUCK':'CHARLES',
            'ELIZABETH':'LIZ','LIZ':'ELIZABETH','BENJAMIN':'BEN','BEN':'BENJAMIN','MATTHEW':'MATT','MATT':'MATTHEW',
            'ANTHONY':'TONY','TONY':'ANTHONY','PATRICK':'PAT','PAT':'PATRICK','GREGORY':'GREG','GREG':'GREGORY',
            'EDWARD':'ED','ED':'EDWARD','TIMOTHY':'TIM','TIM':'TIMOTHY','JOHN':'JACK','JACK':'JOHN',
            'SHERROD':'SHERROD','BERNIE':'BERNARD','BERNARD':'BERNIE'}
    def firsts(n):
        fs = {re.sub(r'[^A-Z]','', (n.get('first') or '').upper())}
        if n.get('nickname'):
            fs.add(re.sub(r'[^A-Z]','', n['nickname'].upper()))
        of = re.sub(r'[^A-Z ]','', (n.get('official_full') or '').upper()).split()
        if of: fs.add(of[0])
        for f in list(fs):
            if f in NICK: fs.add(NICK[f])
        return {f for f in fs if f}
    for fn, current in (('legislators-current.json', True), ('legislators-historical.json', False)):
        for rec in json.load(open(os.path.join(REPO, 'raw', fn))):
            bio = rec['id']['bioguide']
            terms = rec.get('terms') or []
            last = terms[-1] if terms else {}
            party = last.get('party') or ''
            p = 'D' if party.startswith('Demo') else 'R' if party.startswith('Repub') else 'I' if party.startswith('Ind') else 'U'
            ch, st = last.get('type',''), last.get('state','')
            office = ('S-' if ch=='sen' else 'H-') + st if st else ch
            name = rec['name'].get('official_full') or (rec['name'].get('first','')+' '+rec['name'].get('last',''))
            lastn = re.sub(r'[^A-Z]','', (rec['name'].get('last') or '').upper())
            states = {t.get('state') for t in terms if t.get('state')}
            served_2009 = any((t.get('end') or '9999') >= '2009-01-01' for t in terms)
            entry = dict(bio=bio, name=name, party=p, office=office, state=st, states=states,
                         last=lastn, firsts=firsts(rec['name']), current=current, served_2009=served_2009,
                         fec=list(rec['id'].get('fec') or []))
            if bio not in mems or current:
                mems[bio] = entry
            for f in entry['fec']:
                fec2[f] = bio
    # FEC candidate master: map Senate/House campaign IDs of people who already served
    by_key = collections.defaultdict(list)
    for m in mems.values():
        by_key[m['last']].append(m)
    for cyc in ('10','12','14','16','18','20','22','24','26'):
        p = os.path.join(REPO, 'full', 'money_all', 'raw', 'fec_bulk', f'cn{cyc}.txt')
        if not os.path.exists(p):
            continue
        for line in open(p, encoding='latin-1'):
            f = line.rstrip('\n').split('|')
            if len(f) < 6: continue
            cid, cname, st = f[0], f[1], f[4]
            if cid in fec2: continue
            if ',' not in cname: continue
            last, rest = cname.split(',', 1)
            last = re.sub(r'[^A-Z]','', last.upper())
            first = re.sub(r'[^A-Z]','', rest.strip().split()[0].upper()) if rest.strip() else ''
            hits = []
            for m in by_key.get(last, []):
                if first in m['firsts'] or any(first.startswith(x) or x.startswith(first) for x in m['firsts'] if len(first)>=3):
                    if (not st) or st in m['states'] or st == m['state']:
                        hits.append(m)
            if len(hits) == 1:
                fec2[cid] = hits[0]['bio']
    return mems, fec2

def rematch_ie(mems, fec2):
    """Re-read row-level IEs and rebuild member edges with improved cand_id matching."""
    path = os.path.join(OM, 'ie_expenditures_dedup_2010_2026.csv.gz')
    # also name-match leftover: LAST, FIRST against members + state
    by_last = collections.defaultdict(list)
    for m in mems.values():
        by_last[m['last']].append(m)
    rows = []
    n_fix = 0
    with gzip.open(path, 'rt') as f:
        for r in csv.DictReader(f):
            if r.get('quality_flag','').startswith('excluded'):
                continue
            bio = r.get('bioguide') or fec2.get(r.get('cand_id') or '') or ''
            if not bio and r.get('cand_name') and ',' in r['cand_name']:
                last, rest = r['cand_name'].split(',', 1)
                last = re.sub(r'[^A-Z]','', last.upper())
                first = re.sub(r'[^A-Z]','', rest.strip().split()[0].upper()) if rest.strip() else ''
                st = (r.get('state') or '').upper()
                hits = [m for m in by_last.get(last, []) if first in m['firsts'] or (len(first)>=3 and any(first.startswith(x) or x.startswith(first) for x in m['firsts']))]
                if st:
                    hits2 = [m for m in hits if st in m['states'] or st == m['state']]
                    if hits2: hits = hits2
                if len(hits) == 1:
                    bio = hits[0]['bio']; n_fix += 1
            if not bio:
                continue
            m = mems[bio]
            so = {'S':'support','O':'oppose'}.get(r.get('support_oppose') or r.get('sup_opp') or '', (r.get('support_oppose') or 'unspecified'))
            try: amt = float(r['amount'])
            except: continue
            rows.append(dict(spender_id=r['spender_id'], spender_name=r['spender_name'], bioguide=bio,
                             member=m['name'], member_party=m['party'], member_current='Y' if m['current'] else 'N',
                             support_oppose=so, amount=amt, exp_date=r.get('exp_date') or r.get('dissem_date') or '',
                             fec_election_yr=r.get('fec_election_yr') or '', bulk=r.get('bulk_file_year') or ''))
    print('IE rows to members', len(rows), 'extra name matches', n_fix, flush=True)
    # aggregate (sid, bio, so) all cycles + monthly
    agg = collections.defaultdict(lambda: dict(usd=0.0, n=0, months=collections.defaultdict(float), first='9999', last='', name='', party='', current='', sn=''))
    def mi(d):
        if not d or len(d)<7: return None
        try:
            y,m = int(d[:4]), int(d[5:7])
            return max(0, min(215, (y-2009)*12 + (m-1)))
        except: return None
    for o in rows:
        k = (o['spender_id'], o['bioguide'], o['support_oppose'])
        a = agg[k]
        a['usd'] += o['amount']; a['n'] += 1
        a['name']=o['member']; a['party']=o['member_party']; a['current']=o['member_current']; a['sn']=o['spender_name']
        if o['exp_date']:
            a['first']=min(a['first'], o['exp_date']); a['last']=max(a['last'], o['exp_date'])
            ix = mi(o['exp_date'])
            if ix is not None: a['months'][ix]+=o['amount']
    return agg

def main():
    print('members...', flush=True)
    mems, fec2 = load_members()
    print('members', len(mems), 'fec ids', len(fec2), 'porter senate', fec2.get('S4CA00522'), flush=True)
    assert fec2.get('S4CA00522')=='P000618', 'Porter Senate ID should resolve'
    agg = rematch_ie(mems, fec2)

    d = json.load(open(os.path.join(REPO,'full/map/v2/map_v2.json')))
    ids = json.load(open(os.path.join(REPO,'full/map/v2/map_v2_ids.json')))['ids']
    x = json.load(open(os.path.join(REPO,'full/map/v3/map_v3_indexed.json')))
    lay = json.load(open(os.path.join(REPO,'full/map/v4/map_v4_layout.json')))
    dated = json.load(open('/workspace/mapbuild/v4/map_v4_dated.json'))

    # parse existing edges
    def parse_es(s, start_i=0):
        out=[]
        toks = s if isinstance(s, list) else s.split()
        for k,e in enumerate(toks):
            p=e.split('.')
            out.append(dict(s=int(p[0],36), t=int(p[1],36), ty=int(p[2],36), v=int(p[3],36), c=int(p[4],36) if len(p)>4 else 0, i=start_i+k))
        return out
    EDGES = parse_es(d['es'], 0)
    XEDGES = parse_es(x['ixe'], len(EDGES))
    ALLE = EDGES + XEDGES
    print('existing edges', len(EDGES), 'xed', len(XEDGES), flush=True)

    # maps
    S = {}  # cid -> idx
    M = {}  # bio -> idx
    for i,r in enumerate(d['rows']):
        kind=r.split('|')[0]; iid=ids[i]
        if kind=='S': S[iid[1:]] = i
        if kind=='M': M[iid[1:]] = i
    FAM = {'C00835959','C00836221','C00848440'}

    # totals per member from map spenders
    mem_usd = collections.defaultdict(float)
    fam_usd = collections.defaultdict(float)
    n_pairs_map = 0
    for (sid,bio,so),a in agg.items():
        if sid in S:
            mem_usd[bio]+=a['usd']; n_pairs_map += 1
            if sid in FAM: fam_usd[bio]+=a['usd']
    print('map-spender pairs', n_pairs_map, 'members', len(mem_usd), flush=True)

    # decide new members to add
    new_bios = []
    for bio, usd in mem_usd.items():
        if bio in M: continue
        draw = (usd >= 5_000_000) or (fam_usd[bio] >= 100_000) or bio in ('P000618','B000944')
        new_bios.append((bio, usd, draw))
    new_bios.sort(key=lambda t: -t[1])
    print('new members', len(new_bios), 'drawn', sum(1 for *_,dr in new_bios if dr), flush=True)

    rows = list(d['rows']); idsl = list(ids); ndrawn = d['ndrawn']
    # existing layout
    # lay['lay'] tokens, also lay may have x,y arrays
    lay_toks = lay['lay'].split()
    assert len(lay_toks)==len(rows)

    # existing positions for collision
    pos=[]
    for i,t in enumerate(lay_toks):
        a=t.split('.')
        pos.append((int(a[0],36)/2, int(a[1],36)/2, a[3][0] if len(a)>3 else 'x', int(a[2],36)*100 if len(a)>2 else 0))

    # place new members
    golden = math.pi * (3-math.sqrt(5))
    groups = {'d':[], 'r':[], 'x':[]}
    for bio, usd, draw in new_bios:
        m=mems[bio]
        cls = 'd' if m['party']=='D' else 'r' if m['party']=='R' else 'x'
        groups[cls].append((bio, usd, draw, m))

    def place(cls, items):
        cx,cy,rx,ry = BUB[cls]
        outp=[]
        for i,(bio,usd,draw,m) in enumerate(items):
            ang = i*golden
            # sit mid-to-outer ring so we don't fight the dense centre
            rad = 0.50 + 0.48 * math.sqrt((i+1)/max(1,len(items)))
            x = cx + rx * rad * math.cos(ang)
            y = cy + ry * rad * math.sin(ang) * 1.15
            # light collision vs existing + new
            for _ in range(40):
                hit=False
                myr = 3.0
                for (ex,ey,_,_) in pos:
                    if (x-ex)**2+(y-ey)**2 < (myr+4)**2:
                        x += (x-ex)*0.15 or 1; y += (y-ey)*0.15 or 1; hit=True; break
                for (ex,ey) in outp:
                    if (x-ex)**2+(y-ey)**2 < (myr+3)**2:
                        x += 2; y += 1.5; hit=True; break
                if not hit: break
            x=max(20,min(980,x)); y=max(20,min(680,y))
            outp.append((x,y))
        return outp

    new_nodes_meta=[]
    for cls, items in groups.items():
        coords = place(cls, items)
        for (bio,usd,draw,m),(x,y) in zip(items, coords):
            idx = len(rows)
            # row: kind|name|lean|sub|x36|y36|score|metrics
            x36,y36 = b36(round(x*2)), b36(round(y*2))
            xy = f'{x36}|{y36}' if draw else '|'
            sub = m['office'] + (' (former)' if not m['current'] else '')
            rows.append(f"M|{m['name']}|{m['party']}|{sub}|{xy}|0|")
            idsl.append('M'+bio)
            mon = int(round(usd/100))
            lean_code = b36(int(round(( {'D':-1,'R':1}.get(m['party'],0)+1)*50 )))
            lay_toks.append(f"{b36(round(x*2))}.{b36(round(y*2))}.{b36(mon)}.{cls}{lean_code}")
            pos.append((x,y,cls,usd))
            M[bio]=idx
            if draw:
                # they are after ndrawn; d flag comes from xy present
                pass
            new_nodes_meta.append(dict(idx=idx, bio=bio, name=m['name'], party=m['party'], usd=usd, draw=draw, current=m['current']))

    # existing IE edge lookup
    def ends_ids(e):
        return idsl[e['s']], idsl[e['t']]
    exist_ie = {}  # (sid,bio,so) -> edge record (first one)
    for e in ALLE:
        if e['ty'] not in (IESUP, IEOPP): continue
        sid = idsl[e['s']][1:] if idsl[e['s']].startswith('S') else idsl[e['t']][1:]
        bio = idsl[e['t']][1:] if idsl[e['t']].startswith('M') else idsl[e['s']][1:]
        so = 'support' if e['ty']==IESUP else 'oppose'
        exist_ie[(sid,bio,so)] = e

    # shift existing dates
    new_dated = {}
    for k,e in dated['edges'].items():
        i=int(k)
        if e['k']=='r':
            new_dated[i] = {'k':'~','r':[int(e['r'][0])+SHIFT, int(e['r'][1])+SHIFT]}
        else:
            mm = {str(int(m)+SHIFT): v for m,v in e['m'].items()}
            new_dated[i] = {'k': e['k'], 'm': mm}

    # update existing IE values + months; collect new edges
    new_E = []  # drawn-drawn go to EDGES
    new_X = []  # involving an undrawn node go to XEDGES
    updated = 0
    added = 0
    def is_drawn(i):
        # xy present in row (field 4)
        parts=rows[i].split('|')
        return bool(parts[4]) if len(parts)>4 else False

    for (sid,bio,so),a in agg.items():
        if sid not in S or bio not in M: continue
        si, mi_ = S[sid], M[bio]
        ty = IESUP if so=='support' else IEOPP
        val = int(round(a['usd']))
        months = {str(m): round(v,2) for m,v in a['months'].items()}
        key=(sid,bio,so)
        if key in exist_ie:
            e = exist_ie[key]
            e['v'] = val  # in-place update of ALLE item
            new_dated[e['i']] = {'k':'d','m':months}
            updated += 1
        else:
            rec = dict(s=si, t=mi_, ty=ty, v=val, c=0, months=months)
            if is_drawn(si) and is_drawn(mi_):
                new_E.append(rec)
            else:
                new_X.append(rec)
            added += 1
    print('IE updated', updated, 'added', added, 'E', len(new_E), 'X', len(new_X), flush=True)

    # Transfers between map S nodes (and new affiliates if we had any)
    # Use the agg file but only pairs where both ends are map S, type 24G primarily
    trans_path = os.path.join(OM, 'edges_committee_transfers_agg.csv')
    trans_used=[]
    if os.path.exists(trans_path):
        for r in csv.DictReader(open(trans_path)):
            if r['from_id'] in S and r['to_id'] in S:
                usd=float(r['usd'])
                if usd < 1000: continue
                months=json.loads(r['months_json'] or '{}')
                rec=dict(s=S[r['from_id']], t=S[r['to_id']], ty=SPACTRANS, v=int(round(usd)), c=0, months=months)
                new_E.append(rec)
                trans_used.append(dict(from_id=r['from_id'], to_id=r['to_id'], usd=usd, name=r['to_name']))
    print('transfers on map', trans_used, flush=True)

    # Via-affiliate: parent (funds affiliate) -> affiliate's member IEs
    # Affiliate map from transfers among FAM (and generally among map S)
    parent_of = collections.defaultdict(set)  # affiliate -> parents
    for t in trans_used:
        parent_of[t['to_id']].add(t['from_id'])
    # also hard-wire Fairshake family in case
    parent_of['C00836221'].add('C00835959')
    parent_of['C00848440'].add('C00835959')
    via_n=0
    for aff, parents in parent_of.items():
        if aff not in S: continue
        for (sid,bio,so),a in agg.items():
            if sid != aff or bio not in M: continue
            for par in parents:
                if par not in S: continue
                # skip if parent already has its own IE of same so to this member
                if (par,bio,so) in exist_ie or any(e['s']==S[par] and e['t']==M[bio] and e['ty']==(IESUP if so=='support' else IEOPP) for e in new_E+new_X):
                    # still add via? no, would duplicate same-direction own IE
                    continue
                ty = IESUPVIA if so=='support' else IEOPPVIA
                rec=dict(s=S[par], t=M[bio], ty=ty, v=int(round(a['usd'])), c=0, months={str(m):round(v,2) for m,v in a['months'].items()}, via=aff)
                if is_drawn(S[par]) and is_drawn(M[bio]):
                    new_E.append(rec)
                else:
                    new_X.append(rec)
                via_n += 1
    print('via edges', via_n, flush=True)

    # assign indices and rebuild es strings
    def fmt(e):
        s=f"{b36(e['s'])}.{b36(e['t'])}.{b36(e['ty'])}.{b36(e['v'])}"
        if e.get('c'): s += '.'+b36(e['c'])
        return s

    # rewrite existing es with updated values
    es_old = [fmt(e) for e in EDGES]
    ixe_old = [fmt(e) for e in XEDGES]
    # ALLE on the Page is EDGES.concat(XEDGES) = es_old + es_add + ixe_old + ixe_add.
    # Existing XEDGES (and their dates) must be shifted by len(new_E).
    shift = len(new_E)
    dated_shift = {}
    for i,e in list(new_dated.items()):
        if i >= len(EDGES):  # old XEDGES indices 3316..
            dated_shift[i+shift] = e
        else:
            dated_shift[i] = e
    new_dated = dated_shift
    es_add=[]; ixe_add=[]
    via_meta={}
    next_i = len(EDGES)  # first new EDGES index
    for rec in new_E:
        rec['i']=next_i
        if rec.get('months') is not None:
            new_dated[next_i]={'k':'d','m':{str(k):v for k,v in rec['months'].items()}}
        if rec.get('via'):
            via_meta[next_i]=rec['via']
        es_add.append(fmt(rec)); next_i+=1
    next_i = len(EDGES) + len(new_E) + len(XEDGES)
    for rec in new_X:
        rec['i']=next_i
        if rec.get('months') is not None:
            new_dated[next_i]={'k':'d','m':{str(k):v for k,v in rec['months'].items()}}
        if rec.get('via'):
            via_meta[next_i]=rec['via']
        ixe_add.append(fmt(rec)); next_i+=1

    es_s = ' '.join(es_old+es_add)
    ixe_s = ' '.join(ixe_old+ixe_add)
    lay_s = ' '.join(lay_toks)

    # encode dated: 2-char months, 2009 base
    parts=[]
    for i,e in sorted(new_dated.items()):
        if e['k'] in ('~','r'):
            r=e.get('r') or e.get('range')
            parts.append(b36(i)+'~'+m36(r[0])+m36(r[1]))
        else:
            L={'q':3,'h':6,'y':12,'c':24}.get(e['k'],1)
            agg_m={}
            for m,v in e['m'].items():
                g=int(m)-int(m)%L; agg_m[g]=agg_m.get(g,0)+v
            kind=e['k'].upper() if e['k']!='~' else '~'
            if kind=='R': kind='~'
            parts.append(b36(i)+kind+','.join(m36(m)+b36(max(0,int(round(v)))) for m,v in sorted(agg_m.items()) if v>0))
    dt=' '.join(parts)
    # split in 4
    n=len(parts)
    ch=[' '.join(parts[k*n//4:(k+1)*n//4]) for k in range(4)]

    # write artifacts
    meta=dict(computed_at=NOW, n_rows=len(rows), n_old=1294, n_new_members=len(new_bios),
              n_new_drawn=sum(1 for *_,dr in new_bios if dr),
              n_edges=len(es_old)+len(es_add), n_xed=len(ixe_old)+len(ixe_add),
              ie_updated=updated, ie_added=added, via=via_n, transfers=trans_used,
              porter=M.get('P000618'), brown=M.get('B000944'),
              fairshake=S.get('C00835959'), daj=S.get('C00836221'), pp=S.get('C00848440'),
              gallego=M.get('G000574'), moreno=M.get('M001242'))
    json.dump(meta, open(os.path.join(OUT,'patch_meta.json'),'w'), indent=2)
    json.dump(new_nodes_meta, open(os.path.join(OUT,'new_members.json'),'w'), indent=2)
    json.dump(via_meta, open(os.path.join(OUT,'via_meta.json'),'w'))
    open(os.path.join(OUT,'rows.txt'),'w').write('\n'.join(rows)+'\n')
    json.dump(idsl, open(os.path.join(OUT,'ids.json'),'w'))
    open(os.path.join(OUT,'es.txt'),'w').write(es_s)
    open(os.path.join(OUT,'ixe.txt'),'w').write(ixe_s)
    open(os.path.join(OUT,'lay.txt'),'w').write(lay_s)
    open(os.path.join(OUT,'dated_enc.txt'),'w').write(dt)
    json.dump(ch, open(os.path.join(OUT,'dt_chunks.json'),'w'))
    json.dump(new_dated, open(os.path.join(OUT,'dated.json'),'w'))
    print('meta', json.dumps(meta, indent=2))
    print('dated bytes', len(dt), 'es bytes', len(es_s), 'rows', len(rows))

if __name__=='__main__':
    main()
