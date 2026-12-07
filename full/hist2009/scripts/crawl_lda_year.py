#!/usr/bin/env python3
"""Resumable LDA crawl by filing_year (all types). Append-only jsonl.gz with fetch timestamp 'f'."""
import json,sys,time,urllib.request,urllib.parse,datetime,os,gzip
kind,year=sys.argv[1],sys.argv[2]  # kind = ld2|ld203
year=int(year)
UA='gop-lobby-graph research (public data)'
if kind=='ld2':
    root='/workspace/gop-lobby-graph/full/hist2009/ld2/raw'
    endpoint='https://lda.gov/api/v1/filings/'
    params={'filing_year':year,'page_size':25,'ordering':'dt_posted'}
elif kind=='ld203':
    root='/workspace/gop-lobby-graph/full/hist2009/ld203/raw'
    endpoint='https://lda.gov/api/v1/contributions/'
    params={'filing_year':year,'page_size':25,'ordering':'dt_posted'}
else:
    sys.exit('kind must be ld2 or ld203')
os.makedirs(root, exist_ok=True)
base=os.path.join(root,f'{kind}_{year}')
state=base+'.next'; donef=base+'.done'; lockf=base+'.lock'
if os.path.exists(donef):
    print('already done',kind,year,file=sys.stderr); sys.exit(0)
import fcntl
_lock=open(lockf,'w')
try:
    fcntl.flock(_lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
except BlockingIOError:
    print('already running',kind,year,file=sys.stderr); sys.exit(0)
_lock.write(str(os.getpid())); _lock.flush()
u=open(state).read().strip() if os.path.exists(state) else ''
if not u:
    u=endpoint+'?'+urllib.parse.urlencode(params)
n=0
while u:
    for i in range(12):
        try:
            req=urllib.request.Request(u,headers={'Accept':'application/json','User-Agent':UA})
            d=json.load(urllib.request.urlopen(req,timeout=90)); break
        except Exception as e:
            print('err',kind,year,i,e,file=sys.stderr,flush=True); time.sleep(15*(i+1))
    else:
        sys.exit(1)
    now=datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    buf=[]
    for r in d.get('results') or []:
        rec={'f':now,'raw':r}
        buf.append(json.dumps(rec,separators=(',',':'),ensure_ascii=False))
    if buf:
        with gzip.open(base+'.jsonl.gz','at') as out:
            out.write('\n'.join(buf)+'\n')
        n+=len(buf)
    u=d.get('next') or ''
    open(state,'w').write(u)
    if n and n%500==0:
        print(kind,year,'got',n,'next',bool(u),flush=True)
    time.sleep(0.5)
open(donef,'w').write(datetime.datetime.now().astimezone().isoformat(timespec='seconds')+f' n={n}\n')
print('done',kind,year,'n',n,file=sys.stderr,flush=True)
