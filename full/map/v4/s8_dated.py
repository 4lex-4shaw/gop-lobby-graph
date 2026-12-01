# Dated monthly series for every Page edge (v2 es + v3 ixe), from transaction-level sources.
# Month index 0 = 2021-01. Output map_v4_dated.json: {edge_index: {"k": kind, "m": {month: value}} | {"k":"r","r":[m0,m1]}}
import sys; sys.path.insert(0,'/workspace/mapbuild/v4')
from common import B, rd, okey, f
import json, csv, gzip, glob, re, collections, datetime
V2='/workspace/mapbuild/v2/'; V3='/workspace/mapbuild/v3/'
d=json.load(open(V2+'map_v2.json')); ids=json.load(open(V2+'map_v2_ids.json'))['ids']; TYS=d['TYS']
x=json.load(open(V3+'map_v3_indexed.json'))
def pe(t):
    a=t.split('.'); return [int(a[0],36),int(a[1],36),TYS[int(a[2],36)],int(a[3],36),int(a[4]) if len(a)>4 and a[4] else 0]
E=[pe(t) for t in d['es'].split(' ') if t]+[pe(t) for t in x['ixe'].split(' ') if t]
IDS=set(ids)
def mi(s):
    s=(s or '').strip()
    mm=re.match(r'^(\d{1,2})/(\d{1,2})/(\d{4})',s)
    if mm: s='%s-%02d'%(mm.group(3),int(mm.group(1)))
    if len(s)<7 or not s[:4].isdigit(): return None
    try: y=int(s[:4]); m=int(s[5:7])
    except: return None
    if not 1<=m<=12: return None
    return (y-2021)*12+m-1
need=collections.defaultdict(dict)   # type -> (skey,tkey) -> edge index
for i,(s,t,ty,v,c) in enumerate(E): need[ty][(ids[s],ids[t])]=i
SER=collections.defaultdict(lambda: collections.defaultdict(float)); KIND={}; RNG={}
def add(ty,sk,tk,m,v,kind='d'):
    i=need[ty].get((sk,tk))
    if i is None or m is None: return
    SER[i][m]+=v; KIND[i]=kind
def spread(ty,sk,tk,months,v,kind):
    months=[m for m in months if m is not None]
    for m in months: add(ty,sk,tk,m,v/len(months),kind)
def rng(ty,sk,tk,m0,m1):
    i=need[ty].get((sk,tk))
    if i is None or m0 is None: return
    m1=m1 if m1 is not None else (2026-2021)*12+11
    a,b=RNG.get(i,(m0,m1)); RNG[i]=(min(a,m0),max(b,m1))
cyc=lambda c: list(range((int(c)-2-2021)*12+12,(int(c)-2021)*12+12))   # 2024 -> 2023-01..2024-12
yr=lambda y: list(range((int(y)-2021)*12,(int(y)-2021)*12+12))
key2pid={}
for r in rd('money_all/ranking_money_all_with_pac.csv'):
    for k in r['person_key'].split('|'): key2pid[k]=r['person_id']
P=lambda p: key2pid.get(p,p)
# ---------- direct: FEC rows (cap 7000, memo X / low conf / party committees X,Y,Z excluded) + LD-203 (cap 7000, party payee x0.5, PAC-sourced x0.5 x0.5) ----------
CMT={}
for yy in ('24','26'):
    for line in open(B+f'money_all/raw/fec_bulk/cm{yy}.txt',encoding='latin-1'):
        q=line.split('|'); CMT[q[0]]=q[9]
dn=need['direct']
for r in rd('money_all/edges_fec_all.csv'):
    k=('L'+r['person_id'],'M'+r['bioguide'])
    if k not in dn or r['memo_cd']=='X' or r['match_confidence'].startswith('low') or CMT.get(r['fec_committee_id']) in ('X','Y','Z'): continue
    add('direct',*k,mi(r['date']),min(float(r['amount']),7000.0))
for r in rd('money_all/edges_ld203_all_dedup.csv'):
    k=('L'+r['person_id'],'M'+r['bioguide'])
    if k not in dn or r['dup_of_fec_sub_id']: continue
    try: raw=float(r['amount'] or 0)
    except: raw=0.0
    a=min(raw,7000.0)*(0.5 if r['payee_kind']=='party_or_party_jfc' else 1.0)*(1.0 if r['contributor_kind']=='self' else 0.5)
    add('direct',*k,mi(r['date']),a)
print('direct',sum(1 for i in SER if E[i][2]=='direct'),len(dn),flush=True)
# ---------- lobbyist -> PAC rows (topac exact; also date weights for pacind / jfc) ----------
LP=collections.defaultdict(lambda: collections.defaultdict(float)); LPC=collections.defaultdict(lambda: collections.defaultdict(float))
needp={k[0][1:] for k in list(need['pacind'])+list(need['jfc'])}
for r in rd('money_all/edges_lobbyist_to_pac_all.csv'):
    p=r['person_id']; m=mi(r['date']); v=f(r['usd'])
    for pre in ('C','S'): add('topac','L'+p,pre+r['fec_committee_id'],m,v)
    if p in needp and m is not None:
        LP[p][m]+=v; LPC[(p,r['fec_committee_id'],r['cycle'])][m]+=v
for (sk,tk),i in need['pacind'].items():
    w=LP.get(sk[1:])
    if w and sum(w.values())>0:
        T=sum(w.values())
        for m,v in w.items(): add('pacind',sk,tk,m,E[i][3]*v/T,'a')
for r in rd('money_all/edges_lobbyist_jfc_split_to_member.csv'):
    k=('L'+r['person_id'],'M'+r['bioguide'])
    if k not in need['jfc']: continue
    v=f(r['credited_usd']); w=LPC.get((r['person_id'],r['jfc_id'],r['cycle']))
    if w and sum(w.values())>0:
        T=sum(w.values())
        for m,x_ in w.items(): add('jfc',*k,m,v*x_/T)
    else: spread('jfc',*k,cyc(r['cycle']),v,'c')
print('pac',flush=True)
# ---------- PAC -> member (pas2 rows, direct contributions and in-kind) ----------
for r in rd('money_all/raw/pas2_member_rows_2023_2026.csv.gz'):
    if r['category'] not in ('direct_contribution','direct_inkind'): continue
    for pre in ('C','S'): add('pac2mem',pre+r['committee_id'],'M'+r['bioguide'],mi(r['date']),f(r['amount']))
# ---------- bundling (half-year periods, spread over the 6 months) ----------
for r in rd('money_all/edges_bundling_all.csv'):
    if r['scored']!='True': continue
    k='B'+okey(r['matched_registrant'] or r['bundler']); h=r['half_year']; y=int(h[:4]); s0=(y-2021)*12+(0 if h.endswith('H1') else 6)
    spread('bundling',k,'M'+r['member_bioguide'],list(range(s0,s0+6)),f(r['bundled_usd']),'h')
print('bundling',flush=True)
# ---------- LD-2 raw: lobbyist-client $ share, client-bill filings, client-agency filings (by quarter, spread over its 3 months) ----------
sys.path.insert(0,B+'ld2')
src=open(B+'ld2/build_ld2.py').read()
ns={'re':re}; exec(src[src.index('BILL=re.compile'):src.index('BILLS={}')],ns); bills_in=ns['bills_in']
ns2={'re':re}; exec(src[src.index('SUF=re.compile'):src.index("QS={")],ns2); ckey=ns2['ckey']
s5=open(V3+'s5x_graph.py').read()
ns3={}; exec(s5[s5.index('RULES=['):s5.index('AGV=collections')],ns3); agency=ns3['agency']
pid_of={}
for r in rd('money_all/people_all.csv'):
    for lid in r['person_key'].split('|'): pid_of[int(lid)]=r['person_id']
LCQ=collections.defaultdict(float); CBQ=collections.defaultdict(float); CAQ=collections.defaultdict(float); CL={}; seen=set()
for fn in sorted(glob.glob(B+'ld2/raw/ld2full_*.jsonl.gz')):
    for line in gzip.open(fn,'rt'):
        try: dd=json.loads(line)
        except: continue
        if dd['uuid'] in seen: continue
        seen.add(dd['uuid'])
        qm=re.search(r'[1-4]',dd['t'] or '')
        if not qm: continue
        qn=int(qm.group(0)); m0=(dd['y']-2021)*12+(qn-1)*3
        inc=float(dd['inc'] or 0); exp=float(dd['exp'] or 0); amt=inc or exp
        if inc>=5_000_000: amt=exp if not inc else 0
        ck=ckey(dd['cn']); CL.setdefault(ck,dd['cn'])
        lobs=set(); bills=set(); ents=set()
        for a in dd['acts']:
            bills|={b for b,_ in bills_in(a['d'],dd['y'])}
            for e in a['e']: ents.add(e)
            for l in a['l']: lobs.add(l[0])
        nl=len(lobs) or 1
        for lid in lobs:
            p=pid_of.get(lid)
            if p: LCQ[(P(p),ck,m0)]+=amt/nl
        for b in bills: CBQ[(ck,b,m0)]+=1
        for e in ents:
            g=agency(e)
            if g: CAQ[(ck,g,m0)]+=1
print('ld2 scanned',len(seen),flush=True)
CK2={ck:okey(n) for ck,n in CL.items()}
for (p,ck,m0),v in LCQ.items(): spread('client','L'+p,'K'+CK2[ck],[m0,m0+1,m0+2],v,'q')
for (ck,b,m0),v in CBQ.items(): spread('clientbill','K'+CK2[ck],'W'+b,[m0,m0+1,m0+2],v,'q')
for (ck,g,m0),v in CAQ.items(): spread('clientagency','K'+CK2[ck],'A'+g,[m0,m0+1,m0+2],v,'q')
# ---------- FARA ----------
for r in rd('fara/edges_principal_registrant.csv'):
    rng('fprincipal','F'+r['foreign_principal'],'R'+r['registration_number'],mi(r['fp_registration_date']),mi(r['fp_termination_date']))
for r in rd('fara/edges_registrant_agent.csv'):
    for p0 in r['lda_person_ids'].split('|'):
        if p0: rng('faraagent','R'+r['registration_number'],'L'+P(p0),mi(r['short_form_date']),mi(r['short_form_termination_date']))
for r in rd('fara/edges_fara_contact_member.csv'):
    add('faracontact','R'+r['registration_number'],'M'+r['bioguide'],mi(r['date_stamped']),1)
for r in rd('fara/edges_fara_contribution_member.csv'):
    add('faracontrib','R'+r['registration_number'],'M'+r['bioguide'],mi(r['contribution_date']) or mi(r['date_stamped']),f(r['amount_usd']))
print('fara',flush=True)
# ---------- outside money ----------
for r in rd('outside_money/ie_expenditures_dedup.csv.gz'):
    so=r['support_oppose']
    if so not in ('S','O'): continue
    ty='iesup' if so=='S' else 'ieopp'
    add(ty,'S'+r['spender_id'],'M'+r['bioguide'],mi(r['dissem_date']) or mi(r['exp_date']),f(r['amount']))
for r in rd('outside_money/edges_lobbyist_to_superpac.csv'):
    add('lobspac','L'+P(r['person_id']),'S'+r['fec_committee_id'],mi(r['date']),f(r['amount']))
for r in rd('outside_money/edges_client_org_to_superpac_rows.csv'):
    add('clientspac','K'+okey(r['client_name']),'S'+r['fec_committee_id'],mi(r['date']),f(r['amount']))
def nkey(ein,name):
    k='K'+okey(name); return k if k in IDS else 'N'+ein
for r in rd('nonprofits/edges_nonprofit_to_superpac_fec.csv'):
    spread('npspac',nkey(r['org_ein'],r['org']),'S'+r['fec_committee_id'],cyc(r['cycle']),f(r['usd']),'c')
def taxyear(tpe):
    m=mi(tpe[:4]+'-'+tpe[4:6]) if len(tpe)>=6 and tpe[:6].isdigit() else mi(tpe)
    return list(range(m-11,m+1)) if m is not None else []
for r in rd('nonprofits/edges_org_to_org_grants.csv.gz'):
    if r['quality_flag']!='ok': continue
    a=nkey(r['grantor_ein'],r['grantor']); b=nkey(r['grantee_ein'],r['grantee_name']) if r['grantee_ein'] else 'N'+okey(r['grantee_name'])
    if (a,b) in need['grant']: spread('grant',a,b,taxyear(r['tax_period_end']),f(r['usd']),'t')
for r in rd('nonprofits/edges_org_to_527_or_committee_schedC.csv'):
    a=nkey(r['org_ein'],r['org']); v=f(r['paid_internal_funds'])+f(r['contributions_received_delivered'])
    for b in ('S'+r['fec_committee_id'],'C'+r['fec_committee_id'],'N'+(r['recipient_ein'] or okey(r['recipient_527']))):
        if (a,b) in need['schedc']: spread('schedc',a,b,taxyear(r['tax_period_end']),v,'t')
for r in rd('nonprofits/irs527_contributions_2023_26.csv.gz'):
    if r['contributor_kind']!='org_lda_client': continue
    add('c527','K'+okey(r['lda_client_name'] or r['lda_client_key']),'N'+r['org_527_ein'],mi(r['date']),f(r['amount']))
print('outside',flush=True)
# ---------- legislative / executive ----------
for r in rd('legislative/edges_lobbyist_witness_to_committee.csv'):
    for p0 in r['lobbyist_person_ids'].split('|'):
        if p0: add('witness','L'+P(p0),'H'+r['committee_code'],mi(r['date']),1)
for r in rd('legislative/edges_witness_org_to_committee.csv'):
    rng('orgwitness','K'+okey(r['lda_org_name']),'H'+r['committee_code'],mi(r['first_date']),mi(r['last_date']))
for r in rd('executive/edges_lobbyist_to_agency_oira.csv'):
    g=agency(r['agency'].split('-',1)[-1])
    for p0 in r['lobbyist_person_id'].split('|'):
        if p0 and g: add('oiral','L'+P(p0),'A'+g,mi(r['date']),1)
om=collections.defaultdict(set)
for r in rd('executive/oira_attendees.csv'):
    g=agency(r['agency'].split('-',1)[-1])
    if not g: continue
    for k in r['lda_org_keys'].split('|'):
        if k: om[('K'+okey(k),'A'+g)].add((r['meeting_id'],mi(r['date'])))
for (a,b),s in om.items():
    for mid,m in s: add('oira',a,b,m,1)
for r in rd('executive/edges_lobbyist_to_wh_visitee.csv'):
    rng('whvisit','L'+P(r['lobbyist_person_id']),'AWhite House and EOP',mi(r['first_date']),mi(r['last_date']))
# ---------- ethics ----------
TN={r['lda_org_key']:(r['lda_org_name'] or r['lda_org_key']) for r in rd('ethics/edges_member_company_trades.csv') if r['lda_org_key']}
for r in rd('ethics/stock_transactions.csv'):
    if r['lda_org_key']: add('trade','M'+r['bioguide'],'K'+okey(TN.get(r['lda_org_key'],r['lda_org_key'])),mi(r['tx_date']),1)
tvk={}
for r in rd('ethics/edges_travel_sponsor_to_member.csv'):
    if r['bioguide']: tvk[(r['sponsor'],r['lda_org_key'])]=okey(r['lda_org_key'] or r['sponsor'])
for r in rd('ethics/house_privately_funded_travel.csv'):
    k=okey(r['lda_org_key'] or r['sponsor'])
    for pre in ('K','N'): add('travel',pre+k,'M'+r['bioguide'],mi(r['departure']),1)
for r in rd('ethics/edges_travel_sponsor_to_member.csv'):   # fallback: years field
    k=okey(r['lda_org_key'] or r['sponsor'])
    for pre in ('K','N'):
        i=need['travel'].get((pre+k,'M'+r['bioguide']))
        if i is not None and i not in SER and r['years']:
            ms=[m for y in r['years'].split('|') if y.strip().isdigit() for m in yr(y)]
            spread('travel',pre+k,'M'+r['bioguide'],ms,f(r['n_trips']),'y')
for fn in ('state_events/edges_member_codel_cotravel.csv','state_events/edges_senator_codel_cotravel.csv'):
    for r in rd(fn):
        ms=[m for y in r['years'].split('|') if y.strip().isdigit() for m in yr(y)]
        for a,b in (('M'+r['bioguide_a'],'M'+r['bioguide_b']),('M'+r['bioguide_b'],'M'+r['bioguide_a'])):
            if (a,b) in need['codel']: spread('codel',a,b,ms,1,'y')
# ---------- social ----------
for r in rd('x_all/x_edges_all_party.csv'):
    w=f(r['weight_raw'])
    if w>0: add('x','L'+P(r['person_id']),'M'+r['member_bioguide'],mi(r['date_utc']),w)
for i,(s,t,ty,v,c) in enumerate(E):
    if ty=='ig' and ids[s][0]=='L':
        pass
MEMn={}
for r in rd('money_all/member_totals_all_with_pac.csv'): MEMn[r['member'].lower()]=r['bioguide']
igL=[k[0] for k in need['ig']]
for r in rd('instagram/edges_instagram.csv'):
    for nm in r['members_named'].split(';'):
        b=MEMn.get(nm.strip().lower())
        if not b and nm.strip():
            t=nm.strip().lower().split(); c=[bb for n,bb in MEMn.items() if n.split()[0]==t[0] and n.split()[-1]==t[-1]]; b=c[0] if len(c)==1 else None
        for L in set(igL):
            if b: add('ig',L,'M'+b,mi(r['post_date']),1)
# ---------- finalize: scale each series to the edge's Page value, integers that sum exactly ----------
out={}; stats=collections.defaultdict(lambda: collections.Counter()); ratios=collections.defaultdict(list)
for i,(s,t,ty,v,c) in enumerate(E):
    if i in SER and sum(SER[i].values())>0 and v>0:
        S=SER[i]; tot=sum(S.values()); ratios[ty].append(tot/v)
        sc={m:x_*v/tot for m,x_ in S.items() if x_>0}
        q={m:int(x_) for m,x_ in sc.items()}; rem=v-sum(q.values())
        for m in sorted(sc,key=lambda m:-(sc[m]-int(sc[m])))[:rem]: q[m]+=1
        q={m:n for m,n in q.items() if n>0}
        out[i]={'k':KIND.get(i,'d'),'m':q}; stats[ty]['dated']+=1
    elif i in RNG:
        out[i]={'k':'r','r':list(RNG[i])}; stats[ty]['range']+=1
    else: stats[ty]['undated']+=1
rep={ty:dict(stats[ty],within2pct=sum(1 for r in ratios[ty] if abs(r-1)<=0.02),median_ratio=(sorted(ratios[ty])[len(ratios[ty])//2] if ratios[ty] else None)) for ty in TYS}
json.dump({'base':'2021-01','edges':out,'stats':rep},open('/workspace/mapbuild/v4/map_v4_dated.json','w'),separators=(',',':'))
for ty in TYS: print(ty,rep[ty])
