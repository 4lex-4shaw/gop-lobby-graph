#!/usr/bin/env python3
"""Pack the timeline dataset (tl_build.json.gz from build_events.py) into the compact text the Page embeds (gzip+base64 there).
usage: pack.py <outdir> [min_bill_lines]  -> <outdir>/tl_pack.txt + pack_stats.json"""
import json,gzip,sys,collections,re,base64,zlib,datetime
import rules
OUT=sys.argv[1]; MINB=int(sys.argv[2]) if len(sys.argv)>2 else 2
d=json.load(gzip.open(f'{OUT}/tl_build.json.gz','rt'))
EV,LINKS,PROF=d['EV'],d['LINKS'],d['PROF']
D0=datetime.date(2009,1,1)
def b36(n):
    s='';n=int(n)
    if n==0: return '0'
    while n: s='0123456789abcdefghijklmnopqrstuvwxyz'[n%36]+s; n//=36
    return s
# drop bill links below threshold (note carries the line count)
def nlines(note):
    m=re.search(r'in (\d+) activity lines',note); return int(m.group(1)) if m else 99
import os
BROADN=int(os.environ.get('BROADN','100000')); BROADMIN=int(os.environ.get('BROADMIN','0'))
TSCALE=float(os.environ.get('TSCALE','1')); DRAWNB=os.environ.get('DRAWNB','')  # rows.txt path: bill links only for drawn nodes
PROFDRAWN=os.environ.get('PROFDRAWN','')
drawn=None
if DRAWNB or PROFDRAWN:
    drawn=set(i for i,r in enumerate(open(DRAWNB or PROFDRAWN).read().split('\n')) if r and r.split('|')[4:5]!=[''] and len(r.split('|'))>4)
bcnt=collections.Counter(l[1] for l in LINKS if l[2]=='b')
def keep(l):
    if l[2]!='b': return True
    n=nlines(l[5])
    if n<MINB: return False
    if bcnt[l[1]]>BROADN and n<BROADMIN: return False
    if DRAWNB and l[0] not in drawn: return False
    return True
L2=[l for l in LINKS if keep(l)]
used=sorted(set(l[1] for l in L2)|{k for k,e in enumerate(EV) if any(v in '+-' for v in e['codes'].values())})
order=sorted(used,key=lambda k:(EV[k]['date'][:10],EV[k]['t'],EV[k]['title']))
newid={k:j for j,k in enumerate(order)}
RULES2=list(rules.RULES)+[('law:'+k,'',None,v[1],v[2],'') for k,v in rules.LANDMARK.items()]+[('ndaa','',None,{'DEF':'+'},'Annual defense authorization: procurement and programs for defense contractors','')]
RAT={r[0]:i for i,r in enumerate(RULES2)}
SUBS=collections.OrderedDict()
def subid(s):
    if s not in SUBS: SUBS[s]=len(SUBS)
    return b36(SUBS[s])
def url(u):
    m=re.match(r'https://www\.congress\.gov/bill/(\d+)th-congress/([a-z-]+)/(\d+)$',u or '')
    if m: return 'c'+m.group(1)+{'house-bill':'h','senate-bill':'s','house-joint-resolution':'j','senate-joint-resolution':'k'}[m.group(2)]+m.group(3)
    m=re.match(r'https://www\.federalregister\.gov/documents/\d{4}/\d\d/\d\d/([0-9A-Za-z-]+)/',u or '')
    if m: return 'f'+m.group(1)
    m=re.match(r'https://truthsocial\.com/@realDonaldTrump/(?:posts/)?(\d+)$',u or '')
    if m: return 't'+m.group(1)
    m=re.match(r'https://(?:x|twitter)\.com/realDonaldTrump/status/(\d+)$',u or '')
    if m: return 'x'+m.group(1)
    return 'u'+(u or '')
def fixmoji(s):
    # archive text that was UTF-8 read as cp1252/latin-1 ("ErdoÄan", "â€œ"): undo when the round trip is clean
    if not re.search('[ÃÂâÄÅ]',s): return s
    for enc in ('cp1252','latin-1'):
        try: return s.encode(enc).decode('utf-8')
        except (UnicodeEncodeError,UnicodeDecodeError): pass
    return s
BILLT=re.compile(r'^(?:Became law(?: \(P\.L\. ([\d-]+)\))?|Vetoed|Passed both chambers|Passed House|Passed Senate): (?:H\.R\.|S\.|H\.J\.Res\.|S\.J\.Res\.) \d+, (.*)$')
evl=[]
for k in order:
    e=EV[k]
    codes=''.join(c+v for c,v in e['codes'].items() if v in '+-')
    rl=e.get('rule') or ''
    rids='.'.join(b36(RAT[r]) for r in rl.split('|') if r in RAT)
    t=re.sub(r'\s+',' ',fixmoji(e['title'])).replace('|','/').replace('#','No.')
    lim=int(os.environ.get('TL_'+e['t'],{'L':110,'E':120,'P':150}[e['t']]))
    bm=BILLT.match(t) if e['t']=='L' and url(e['url']).startswith('c') else None
    pre=''
    if bm: pre='#'+(bm.group(1) or '')+'#'; t=bm.group(2)  # page rebuilds "Became law (P.L. x): H.R. n, " from the sub and the bill code
    if len(t)>lim: t=t[:lim-1].rstrip()+'…'
    t=pre+t
    evl.append('|'.join([b36((datetime.date.fromisoformat(e['date'][:10])-D0).days),e['t']+subid(e['sub']),t,url(e['url']),codes,rids]))
FL={('n','+'):'A',('n','-'):'B',('n','0'):'C',('m','+'):'D',('m','-'):'E',('m','0'):'F',('c','+'):'G',('c','-'):'H'}
per=collections.defaultdict(list); WHY=collections.OrderedDict(); notes=[]
for l in L2:
    node,ev,rs,dv,cf,note=l
    j=newid[ev]
    if rs=='b': per[node].append((j,''))
    else:
        per[node].append((j,FL[(rs,dv)]))
        w=note.split('; ',1)[1] if '; ' in note else note
        w=(cf[0])+w
        if w not in WHY: WHY[w]=len(WHY)
        notes.append((node,j,WHY[w]))
lk=[]
for node in sorted(per):
    xs=sorted(set(per[node])); prev=0; parts=[]
    for j,f in xs: parts.append(b36(j-prev)+f); prev=j
    lk.append(b36(node)+':'+','.join(parts))
nt=[b36(n)+'.'+b36(j)+'.'+b36(w) for n,j,w in sorted(notes)]
codes_used=set()
for e in EV:
    for c,v in e['codes'].items():
        if v in '+-': codes_used.add(c)
NOIND={'ENV','CAW','LBR','IMM','EDU','FIR','GOV'}  # same as TL_NOIND on the page
ROWS=os.environ.get('ROWS')
pok=None
if ROWS:
    NP=re.compile(r'501\(c\)\((3|4|5)\)|\b527\b|labor union|political organization',re.I)
    pok=set()
    for i,r in enumerate(open(ROWS).read().split('\n')):
        a=r.split('|')
        if len(a)>3 and a[0] in 'KFBD' and a[0] and not NP.search(a[3]): pok.add(i)
PROFMIN=float(os.environ.get('PROFMIN','0'))
if PROFMIN and pok is not None:
    mon=json.load(open(os.environ['MONEY']))
    pok={i for i in pok if mon.get(str(i),0)>=PROFMIN}
codes_used-=NOIND
PC=sorted(codes_used); PCI={c:b36(i) for i,c in enumerate(PC)}
pr=[','.join(PC)]; prev=0
for node in sorted(int(x) for x in PROF):
    if PROFDRAWN and node not in drawn: continue
    if pok is not None and node not in pok: continue
    cs=[c for c in PROF[str(node)] if c in codes_used]
    if cs: pr.append(b36(node-prev)+':'+''.join(PCI[c] for c in cs)); prev=node
rat=[r[4] for r in RULES2]
secs=['tl1|'+datetime.datetime.now().astimezone().isoformat()[:16],'\n'.join(SUBS.keys()),'\n'.join(rat),'\n'.join(WHY.keys()),'\n'.join(evl),'\n'.join(lk),'\n'.join(nt),'\n'.join(pr)]
txt='\n~\n'.join(secs)
open(f'{OUT}/tl_pack.txt','w').write(txt)
raw=txt.encode(); gz=gzip.compress(raw,9)
st={'min_bill_lines':MINB,'profmin':PROFMIN,'title_limits':{k:int(os.environ.get('TL_'+k,v)) for k,v in {'L':110,'E':120,'P':150}.items()},'broad_n':BROADN if BROADMIN else None,'broad_min':BROADMIN or None,'built':secs[0].split('|')[1],'events':len(evl),'links':len(L2),'bill_links':sum(1 for l in L2 if l[2]=='b'),'entities':len(per),'profiles':len(pr)-1,
    'raw_bytes':len(raw),'gz_bytes':len(gz),'b64_bytes':len(base64.b64encode(gz)),'section_gz':[len(gzip.compress(s.encode(),9)) for s in secs],
    'events_by_type':collections.Counter(e[e.index('|')+1] for e in evl)}
json.dump(st,open(f'{OUT}/pack_stats.json','w'),indent=1); print(st)
