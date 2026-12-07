"""Client->bill citations and client issue-code profiles from every LD-2/LD-1 filing 2009-2026 on disk
(hist2009/ld2/raw/ld2_YYYY.jsonl.gz + ld2/raw/ld2full_*.jsonl.gz). Bill regex is the one in ld2/build_ld2.py, extended to 111th-119th.
Writes evidence/ld2_links_<TS>.json.gz."""
import json,gzip,re,glob,collections,datetime,sys
from multiprocessing import Pool
TS=datetime.datetime.now().strftime('%Y%m%d_%H%M')
BILL=re.compile(r"(?<![A-Za-z0-9])(H\.?\s?R\.?|S\.?|H\.?\s?RES\.?|S\.?\s?RES\.?|H\.?\s?J\.?\s?RES\.?|S\.?\s?J\.?\s?RES\.?|H\.?\s?CON\.?\s?RES\.?|S\.?\s?CON\.?\s?RES\.?)\s?(?:NO\.?\s?)?(\d{1,5})(?![\d,]*\s?(?:%|PERCENT|MILLION|BILLION))\b",re.I)
CONG=re.compile(r"\b(11\d)(?:TH)?\s+CONGRESS",re.I)
def btype(s):
  s=re.sub(r'[^A-Z]','',s.upper()); return {'HR':'hr','S':'s','HRES':'hres','SRES':'sres','HJRES':'hjres','SJRES':'sjres','HCONRES':'hconres','SCONRES':'sconres'}.get(s)
def bills_in(T,year):
  out=set(); T=T or ''
  cm=CONG.findall(T); cg=(year-1789)//2+1
  if len(set(cm))==1 and 111<=int(cm[0])<=119: cg=int(cm[0])
  for m in BILL.finditer(T):
    ty=btype(m.group(1)); n=int(m.group(2))
    if ty not in ('hr','s','hjres','sjres') or n==0: continue
    if ty=='s' and re.search(r'U\.?$',T[max(0,m.start()-2):m.start()].upper()): continue
    if ty=='s' and not re.match(r'S\.\s?\d|S\s\d|S\d',m.group(0).upper()): continue
    out.add(f'{ty}{n}-{cg}')
  return out
PQ={'first_quarter':1,'second_quarter':2,'third_quarter':3,'fourth_quarter':4,'mid_year':1,'year_end':3}
def work(fn):
  C=collections.defaultdict(lambda:{'nm':'','iss':collections.Counter(),'b':{}})
  R=collections.defaultdict(dict); seen=set(); n=0
  for line in gzip.open(fn,'rt'):
    try: d=json.loads(line); d=d.get('raw',d)
    except Exception: continue
    if 'uuid' in d and 'acts' in d:
      d={'filing_uuid':d['uuid'],'filing_year':d.get('y'),'filing_period':d.get('p'),'client':{'name':d.get('cn')},'registrant':{'id':d.get('rid')},
         'lobbying_activities':[{'general_issue_code':a.get('i'),'description':a.get('d')} for a in d.get('acts') or []]}
    u=d.get('filing_uuid')
    if u in seen: continue
    seen.add(u); n+=1
    y=d.get('filing_year') or 0
    if not (2009<=y<=2026): continue
    q=PQ.get(d.get('filing_period'),1); yq=y*10+q
    cl=(d.get('client') or {}).get('name') or ''; rid=str((d.get('registrant') or {}).get('id') or '')
    rec=C[cl]; rec['nm']=cl
    for a in d.get('lobbying_activities') or []:
      c=a.get('general_issue_code')
      if c: rec['iss'][c]+=1
      for b in bills_in(a.get('description'),y):
        v=rec['b'].get(b)
        rec['b'][b]=[min(v[0],yq),max(v[1],yq),v[2]+1] if v else [yq,yq,1]
        w=R[rid].get(b); R[rid][b]=[min(w[0],yq),max(w[1],yq),w[2]+1] if w else [yq,yq,1]
  return fn,n,{k:{'iss':dict(v['iss']),'b':v['b']} for k,v in C.items()},dict(R)
if __name__=='__main__':
  fs=sorted(glob.glob('../../hist2009/ld2/raw/ld2_*.jsonl.gz'))+sorted(glob.glob('../../ld2/raw/ld2full_*.jsonl.gz'))
  C={};R={}
  with Pool(6) as p:
    for fn,n,c,r in p.imap_unordered(work,fs):
      print(fn,n,len(c),flush=True)
      for k,v in c.items():
        t=C.setdefault(k,{'iss':collections.Counter(),'b':{}}); t['iss'].update(v['iss'])
        for b,x in v['b'].items():
          w=t['b'].get(b); t['b'][b]=[min(w[0],x[0]),max(w[1],x[1]),w[2]+x[2]] if w else x
      for k,v in r.items():
        t=R.setdefault(k,{})
        for b,x in v.items():
          w=t.get(b); t[b]=[min(w[0],x[0]),max(w[1],x[1]),w[2]+x[2]] if w else x
  json.dump({'built_at':datetime.datetime.now().astimezone().isoformat(),'files':fs,'clients':{k:{'iss':dict(v['iss']),'b':v['b']} for k,v in C.items()},'registrants':R},gzip.open(f'evidence/ld2_links_{TS}.json.gz','wt'))
  print('done',len(C),len(R))
