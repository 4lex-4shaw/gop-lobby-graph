#!/usr/bin/env python3
"""Policy-event timeline dataset for the DC influence map.
usage: build_events.py <rows.txt> <ids.json> <outdir>
Reads (all append-only, timestamped): raw/bills_passed_*.jsonl.gz (GovInfo BILLSTATUS), evidence/ld2_links_*.json.gz (LD-2 2009-2026),
raw/fr_presdocs_meta_* / raw/fr_presdocs_text_* (Federal Register), evidence/posts_all_* (Trump posts), ../../timeline2024/export_events_*.csv
(MRB-11 curated events). Writes <outdir>/events_full.csv, links_full.csv.gz, tl_pack.txt, tl_stats.json."""
import json,gzip,glob,collections,re,csv,sys,datetime,os
from entmap import load_rows,loose
from namematch import Matcher,clean
import rules
from curated_dir import assess
ROWS,IDS,OUT=sys.argv[1],sys.argv[2],sys.argv[3]
os.makedirs(OUT,exist_ok=True)
NOW=datetime.datetime.now().astimezone().isoformat()
def latest(p): return sorted(glob.glob(p))[-1]
N=load_rows(ROWS,IDS)
D0=datetime.date(2009,1,1)
def dnum(s): return (datetime.date.fromisoformat(s[:10])-D0).days
# ---------- entity -> LDA client names
LL=json.load(gzip.open(latest('evidence/ld2_links_*.json.gz'),'rt'))
byk=collections.defaultdict(list)
for nm in LL['clients']: byk[loose(nm)].append(nm)
ENT_CL={}
for n in N:
    if n['k'] in 'KBND' and not (n['k']=='D' and 'individual' in n['sub']):
        names=set()
        for k in {loose(n['id'][1:]),loose(n['name'])}:
            names.update(byk.get(k,[]))
        if names: ENT_CL[n['i']]=names
# industry profile: issue codes with >=15% of the entity's activity lines (max 4), min 3 lines
PROF={}
for i,names in ENT_CL.items():
    c=collections.Counter()
    for nm in names: c.update(LL['clients'][nm]['iss'])
    tot=sum(c.values())
    if tot<3: continue
    top=[k for k,v in c.most_common(4) if v/tot>=0.15]
    if top: PROF[i]=top
# ---------- bills
B={}
for l in gzip.open(latest('raw/bills_passed_*.jsonl.gz'),'rt'):
    b=json.loads(l); B[b['bill_id']]=b
def ms(b):
    if b['became_law'] or b['laws']: return (b['became_law'] or b['passed_senate'] or b['passed_house'] or b['introduced']),'law'
    if b['vetoed']: return b['vetoed'],'veto'
    if b['passed_house'] and b['passed_senate']: return max(b['passed_house'],b['passed_senate']),'both'
    return (b['passed_house'] or b['passed_senate']),('house' if b['passed_house'] else 'senate')
def qi(x): return (x//10)*4+(x%10)-1
def qd(d): return int(d[:4])*4+(int(d[5:7])-1)//3
EV=[]; LINKS=[]  # LINKS: (node, ev, reason, dir, conf, note)
evid={}
def add_ev(key,**kw):
    if key in evid: return evid[key]
    kw.setdefault('codes',{}); kw.setdefault('rule',''); kw.setdefault('countries',{})
    evid[key]=len(EV); EV.append(kw); return evid[key]
BT={'hr':'house-bill','s':'senate-bill','hjres':'house-joint-resolution','sjres':'senate-joint-resolution'}
billcnt=collections.Counter()
def bill_ev(b):
    bb=B[b]; d,kind=ms(bb)
    lab={'law':'Became law'+(f" (P.L. {bb['laws'][0]})" if bb['laws'] else ''),'veto':'Vetoed','both':'Passed both chambers','house':'Passed House','senate':'Passed Senate'}[kind]
    num={'hr':'H.R.','s':'S.','hjres':'H.J.Res.','sjres':'S.J.Res.'}[bb['type']]+' '+bb['number']
    lm=rules.LANDMARK.get(b); codes={}; rule=''
    title=bb['title']
    if lm: title=lm[0]; codes=dict(lm[1]); rule='law:'+b
    elif kind=='law' and rules.NDAA.search(title): codes={'DEF':'+'}; rule='ndaa'
    return add_ev('bill:'+b,date=d,t='L',sub=kind,title=f"{lab}: {num}, {title}",url=f"https://www.congress.gov/bill/{bb['congress']}th-congress/{BT[bb['type']]}/{bb['number']}",src='GovInfo BILLSTATUS '+bb['source_zip'],bill=b,codes=codes,rule=rule)
for i,names in ENT_CL.items():
    cit={}
    for nm in names:
        for b,x in LL['clients'][nm]['b'].items():
            if b in B:
                c=cit.get(b); cit[b]=[min(c[0],x[0]),max(c[1],x[1]),c[2]+x[2]] if c else list(x)
    for b,(f,l,nn) in cit.items():
        bb=B[b]; d,kind=ms(bb)
        if not d: continue
        if kind in ('house','senate','both') and bb['congress']!=119: continue
        if nn<2 or qi(f)>qd(d): continue
        lab={'law':'Became law'+(f" (P.L. {bb['laws'][0]})" if bb['laws'] else ''),'veto':'Vetoed','both':'Passed both chambers','house':'Passed House','senate':'Passed Senate'}[kind]
        num={'hr':'H.R.','s':'S.','hjres':'H.J.Res.','sjres':'S.J.Res.'}[bb['type']]+' '+bb['number']
        e=bill_ev(b)
        LINKS.append((i,e,'b','0','high',f'LD-2 reports name {num} in {nn} activity lines, first {f//10} Q{f%10}, before the {kind} date; position not disclosed'))
        billcnt[b]+=1
for b in rules.LANDMARK:
    if b in B: bill_ev(b)
# ---------- Federal Register presidential documents
meta=[json.loads(l) for l in gzip.open(latest('raw/fr_presdocs_meta_*.jsonl.gz'),'rt')]
txt={}
for f in glob.glob('raw/fr_presdocs_text_*.jsonl*'):
    op=gzip.open if f.endswith('.gz') else open
    try:
        for l in op(f,'rt'):
            try: d=json.loads(l)
            except Exception: continue
            if d.get('text'): txt[d['document_number']]=d['text']
    except EOFError: pass
posts=[json.loads(l) for l in gzip.open(latest('evidence/posts_all_*.jsonl.gz'),'rt')]
lc=collections.Counter()
for p in posts:
    for w in re.findall(r'\b[a-z]{5,}\b',p['t']): lc[w]+=1
for t in txt.values():
    for w in re.findall(r'\b[a-z]{5,}\b',t): lc[w]+=1
common={w for w,c in lc.items() if c>=3}
pt=set()
for n in N:
    if n['k'] in 'MLP': pt.update(t.upper() for t in re.findall(r"[A-Za-z']+",n['name']))
BLACK={x.upper() for x in open('name_blacklist.txt').read().split('\n') if x.strip() and not x.startswith('#')}
ents=[(n['i'],n['name'],n['k']) for n in N if n['k'] in 'KFNSBRVPLD' and not (n['k']=='D' and 'individual' in n['sub']) and clean(n['name']).upper() not in BLACK]
M=Matcher(ents,common,frozenset(pt))
# countries of F nodes
FC=collections.defaultdict(list)
for n in N:
    if n['k']=='F' and n['sub']: FC[n['sub'].upper()].append(n['i'])
CNAME={'KOREA, SOUTH':['South Korea','Republic of Korea','Korea'],'KOREA, NORTH':['North Korea'],'UNITED KINGDOM':['United Kingdom','Britain'],'CHINA':['China','Chinese',"People's Republic of China"],'RUSSIA':['Russia','Russian Federation'],'UNITED ARAB EMIRATES':['United Arab Emirates','UAE'],'TAIWAN':['Taiwan'],'CONGO, DEMOCRATIC REPUBLIC OF THE':['Democratic Republic of the Congo'],'BAHAMAS, THE':['Bahamas'],'GAMBIA, THE':['Gambia']}
def cnames(c):
    if c in CNAME: return CNAME[c]
    return [c.title()]
CRX={c:re.compile(r'\b('+'|'.join(re.escape(x) for x in cnames(c))+r')\b') for c in FC}
NEGC=re.compile(r'tariff|dut(y|ies)|sanction|blocking property|restrict|suspen|prohibit|threat|imposing|adjusting imports|entry of|travel|terroris|national emergency with respect',re.I)
POSC=re.compile(r'agreement|deal|framework|lifting|revocation|revoking|terminat|implementing.{0,40}(trade|agreement)|exempt|modify(ing)? (the )?(scope|reciprocal)|reduc|normal trade relations|preferen|generalized system',re.I)
CO_SPEC=re.compile(r'acquisition|transaction|takeover|merger|divest|permit|authoriz|threat posed by|prohibit|regarding the|in the matter of|pardon|commutation|trade secret',re.I)
NEGN=re.compile(r'prohibit|threat|addressing|sanction|suspen|terminat|revok|divest|imposing|block|ban\b|restrict',re.I)
POSN=re.compile(r'authoriz|permit|approv|exempt|exclusion|grant|waiv|amend(ing)? the permit|presidential permit',re.I)
skipped=collections.Counter()
for d in meta:
    t=d.get('title') or ''; dt=d.get('signing_date') or d.get('publication_date')
    if not dt or rules.SKIP.search(t): skipped['status_quo']+=1; continue
    sub=d.get('subtype') or 'Other'
    if sub=='Proclamation' and re.search(r'\b(Day|Week|Month|Anniversary|Remembrance|Observance|Honoring|Death of|Memorial|Mourning|Thanksgiving|Heritage|Awareness|Appreciation|Prayer|Commemorat)\b',t) and not re.search(r'tariff|import|trade|dut|steel|aluminum|lumber',t,re.I):
        skipped['ceremonial']+=1; continue
    codes,hits=rules.tag(t,dt,d.get('abstract') or '')
    abs_=d.get('abstract') or ''
    s=t+' \n '+abs_+(' \n '+txt.get(d['document_number'],'') if CO_SPEC.search(t) else '')
    named=M.find(s)
    ctry={}
    for c,rx in CRX.items():
        if rx.search(t):
            if POSC.search(t): ctry[c]='+'
            elif NEGC.search(t): ctry[c]='-'
    nz={c:v for c,v in codes.items() if v[0]!='0'}
    if not (nz or named or ctry): skipped['no_link']+=1; continue
    num=d.get('executive_order_number') or d.get('proclamation_number')
    lab={'Executive Order':f'EO {num}' if num else 'Executive order','Proclamation':f'Proclamation {num}' if num else 'Proclamation'}.get(sub,sub)
    e=add_ev('fr:'+d['document_number'],date=dt,t='E',sub=sub,title=f"{lab}: {t}",url=d.get('html_url'),src='Federal Register API '+d['document_number'],
             codes={c:v[0] for c,v in codes.items()},rule='|'.join(hits),countries=ctry,pres=rules.pres_of(dt))
    for i in named:
        a=assess(t,dt,N[i]['name'])
        if a and a[0]=='x': continue  # hand-reviewed false match
        dv,why=(a if a else ('0','direction not assessed'))
        LINKS.append((i,e,'n',dv,'medium' if a else 'low','Federal Register document names the entity'+(' (title/abstract)' if M.find(t+' '+abs_)&{i} else ' (full text)')+'; '+why))
    for c,dv in ctry.items():
        for i in FC[c]: LINKS.append((i,e,'c',dv,'medium',f'Targets {c.title()} (principal\'s country)'))
# ---------- Trump posts naming entities
ACT=re.compile(r'tariff|deal|invest|billion|million|plant|factor(y|ies)|jobs|price|drug|approv|block|\bban\b|lawsuit|\bsue\b|investigat|contract|merger|acqui|subsid|\btax|regulat|\bfine\b|settle|cost|cancel|order|boycott|pardon|exempt|agreement|cut|build|manufactur|moving|leave|leaving|close|closing|antitrust|monopol|break up|license|permit|fund|grant|stock|shares|crypto|coin|bank',re.I)
BIO=re.compile(r'graduate[d]? |degree|law school|alumn|summa cum|magna cum|served as|nominat|appoint|ph\.?d|J\.D\.|bachelor',re.I)
POSW=re.compile(r'great|tremendous|congratulat|thank|fantastic|wonderful|incredible|approv|invest|welcome|proud|honou?r|record|strong|win\b|winning|beautiful|amazing|happy|best|terrific|smart|brilliant|good news|big news|exciting',re.I)
NEGW=re.compile(r'\bbad\b|terrible|disgrace|failing|fake|boycott|unfair|ripp|rip off|\bsad\b|\bweak\b|\bfire[ds]?\b|\bsue\b|lawsuit|investigat|corrupt|horrible|disaster|nasty|stupid|pathetic|ashamed|overpric|out of control|woke|threat|loser|dishonest|illegal|scam|cancel|block|\bban\b|ridiculous|should be|must|shame|crooked|radical',re.I)
URL=re.compile(r'https?://\S+')
# hand review of every candidate post (post_dir.csv: url, dir, date, note); posts not in the file are left out
PD={r['url']:(r['dir'],r['note']) for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'post_dir.csv')))}
UNREV=[]
def in_office(d):
    d=d[:10]
    return '2016-11-09'<=d<='2021-01-20' or d>='2024-11-06'  # president-elect or president
SENT=re.compile(r'(?<=[.!?])\s+|\n+')
def stone(t,i):
    # lexicon score over the sentences that name entity i only (whole-post scoring mislabels passing mentions)
    ss=[s for s in SENT.split(URL.sub(' ',t)) if i in M.find(s)]
    if not ss: return '0'
    u=' '.join(ss); sc=len(POSW.findall(u))-len(NEGW.findall(u))
    return '+' if sc>0 else '-' if sc<0 else '0'
for j,p in enumerate(posts):
    t=p['t'] or ''
    if not t or not ACT.search(t) or BIO.search(t): continue
    named=M.find(URL.sub(' ',t))
    if not named: continue
    if not in_office(p['d']): skipped['post_out_of_office']+=1; continue
    if p['u'] not in PD: skipped['post_not_reviewed']+=1; UNREV.append((p['d'][:10],p['u'],' ; '.join(sorted(N[i]['name'] for i in named)),t[:400].replace('\n',' '))); continue  # every kept post was read by hand (post_dir.csv)
    dv,note=PD[p['u']]
    if dv=='x': skipped['post_reviewed_dropped']+=1; continue
    src='Truth Social' if 'truthsocial' in p['u'] else 'X/Twitter'
    e=add_ev('post:'+p['u'],date=p['d'],t='P',sub=src,title=t[:220]+('…' if len(t)>220 else ''),url=p['u'],src=p['s'])
    for i in named: LINKS.append((i,e,'n',dv,'medium','Post names the entity; direction hand-assessed from the post text'+(': '+note if note else '')))
# ---------- MRB-11 curated events (Ballard/Checkmate/Miller/Continental timeline, 2024-11 .. 2026-12)
ex=latest('../../timeline2024/export_events_*.csv')
kbyl=collections.defaultdict(list)
for n in N:
    if n['k'] in 'KFD' and 'individual' not in n['sub']: kbyl[loose(n['id'][1:])].append(n['i']); kbyl[loose(n['name'])].append(n['i'])
FRBYD=collections.defaultdict(list)
for k,e in enumerate(EV):
    if e['t']=='E': FRBYD[e['date'][:10]].append((k,set(re.findall(r'[a-z0-9]{3,}',e['title'].lower()))))
FRBYEO={}
for k,e in enumerate(EV):
    m=re.match(r'EO (\d{5}):',e['title']) if e['t']=='E' else None
    if m: FRBYEO[m.group(1)]=k
def frdup(date,title):
    m=re.search(r'\bEO (\d{5})\b',title)
    if m and m.group(1) in FRBYEO: return FRBYEO[m.group(1)]
    w=set(re.findall(r'[a-z0-9]{3,}',re.sub(r'\(EO \d+\)','',title).lower()))
    for k,ws in FRBYD.get(date[:10],[]):
        if w and len(w&ws)/len(w)>=0.7: return k
    return None
for r in csv.DictReader(open(ex)):
    if not r['url']: continue
    T={'post':'P','legislation':'L','policy':'E'}.get(r['type'],'E')
    key=('post:' if T=='P' else 'cur:')+r['url']
    t=r['title_or_post_text']
    if T=='E':
        k=frdup(r['date'],re.sub(r'^\[Biden administration\] ','',t))
        if k is not None: evid[key]=k
    codes,hits=rules.tag(t,r['date']) if T!='P' and r['subtype']!='Introduced' else ({},[])  # posts carry no industry codes (rule matches on posts were mostly noise)
    e=add_ev(key,date=r['date'],t=T,sub=r['subtype'],title=t[:220]+('…' if len(t)>220 else ''),url=r['url'],src='MRB-11 curated timeline '+os.path.basename(ex),codes={c:v[0] for c,v in codes.items()},rule='|'.join(hits))
    for nm in r['linked_clients'].split('; '):
        nm=re.sub(r'\s*\(via [^)]*\)\s*$','',nm).strip()
        for i in set(kbyl.get(loose(nm),[])):
            if T=='P':
                if i not in M.find(URL.sub(' ',t)): skipped['mrb_post_not_named']+=1; continue  # keep curated posts only where the post names the client
                if r['url'] not in PD: skipped['post_not_reviewed']+=1; UNREV.append((r['date'][:10],r['url'],N[i]['name'],t[:400].replace('\n',' '))); continue
                dv,note=PD[r['url']]; cf='medium'
                if dv=='x': continue
            else:
                a=assess(re.sub(r'^\[Biden administration\] ','',t),r['date'],N[i]['name'])
                if a and a[0]=='x': continue
                dv,why=(a if a else ('0','direction not assessed'))
                cf='medium' if a else 'low'
            if T=='P': why='post names the client; direction hand-assessed from the post text'+(': '+note if note else '')
            LINKS.append((i,e,'m',dv,cf,'MRB-11 curated: event concerns this client; '+why))
# ---------- v14: hand-curated Trump-crypto events ('#' in quoted hashtags becomes U+FF03, since pack.py turns '#' into 'No.') (only when CRYPTO_EVENTS is set; links may point at any node kind, incl. T and Y)
CE=os.environ.get('CRYPTO_EVENTS'); CN=os.environ.get('CRYPTO_NODES')
if CE and CN:
    CNODE=json.load(open(CN))['NODE']
    byurl={}
    for k,e in enumerate(EV): byurl.setdefault(e['url'],k)
    for r in csv.DictReader(open(CE)):
        T=r['type']
        e=byurl.get(r['url'])
        if e is None:
            codes,hits=(rules.tag(r['title'],r['date']) if T!='P' else ({},[]))
            e=add_ev(('post:' if T=='P' else 'cur:')+r['url'],date=r['date'],t=T,sub=r['subtype'],title=(r['title'][:220]+('…' if len(r['title'])>220 else '')).replace('#','\uff03'),url=r['url'],
                     src='v14 Trump-crypto curated events '+os.path.basename(CE),codes={c:v[0] for c,v in codes.items()},rule='|'.join(hits))
            byurl[r['url']]=e
        for lk in r['links'].split(';'):
            key,dv=lk.split('=')
            i=int(key[1:]) if key.startswith('#') else CNODE[key]
            LINKS.append((i,e,'m',dv,r['confidence'],'v14 Trump-crypto curated: '+r['note']))
    skipped['crypto_events']=sum(1 for _ in open(CE))-1
with open(f'{OUT}/posts_unreviewed.tsv','w') as f:
    for r in sorted(UNREV): f.write('\t'.join(r)+'\n')
# dedupe links (keep strongest reason)
best={}
pri={'n':0,'m':1,'c':2,'b':3}
for l in LINKS:
    k=(l[0],l[1])
    if k not in best or pri[l[2]]<pri[best[k][2]]: best[k]=l
LINKS=sorted(best.values())
# ---------- write evidence
with open(f'{OUT}/events_full.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['ev','date','type','subtype','title','url','industry_codes_dir','rules','countries_dir','source','built_at'])
    for k,e in enumerate(EV): w.writerow([k,e['date'],e['t'],e['sub'],e['title'],e['url'],' '.join(c+v for c,v in e['codes'].items()),e['rule'],' '.join(c+':'+v for c,v in e['countries'].items()),e['src'],NOW])
with gzip.open(f'{OUT}/links_full.csv.gz','wt',newline='') as f:
    w=csv.writer(f); w.writerow(['node','node_name','node_kind','ev','reason','dir','confidence','note'])
    for l in LINKS: w.writerow([l[0],N[l[0]]['name'],N[l[0]]['k'],l[1],l[2],l[3],l[4],l[5]])
json.dump({'events':len(EV),'links':len(LINKS),'by_type':collections.Counter(e['t'] for e in EV),'by_sub':collections.Counter(e['t']+':'+e['sub'] for e in EV),
  'links_by_reason':collections.Counter(l[2] for l in LINKS),'links_by_dir':collections.Counter(l[2]+l[3] for l in LINKS),'entities_linked':len(set(l[0] for l in LINKS)),
  'entities_with_industry_profile':len(PROF),'fr_skipped':skipped,'fr_text_docs':len(txt),'built_at':NOW,'rows':ROWS},open(f'{OUT}/tl_stats.json','w'),indent=1,default=str)
json.dump({'EV':EV,'LINKS':LINKS,'PROF':PROF},gzip.open(f'{OUT}/tl_build.json.gz','wt'))
print(open(f'{OUT}/tl_stats.json').read())
