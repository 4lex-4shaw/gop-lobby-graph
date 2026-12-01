#!/usr/bin/env python3
"""Append-only downloads for the outside-money completeness milestone. Never overwrites an existing file."""
import os,sys,time,hashlib,datetime,urllib.request,json

UA='gop-lobby-graph research (public data)'
MAN='/workspace/gop-lobby-graph/full/outside_money/raw/FETCH_MANIFEST.jsonl'
NOW=datetime.datetime.now().astimezone().isoformat(timespec='seconds')

jobs=[]
# itoth 2024/2026 (missing from earlier build)
BULK='/workspace/gop-lobby-graph/full/money_all/raw/fec_bulk'
for y in (2024,2026):
    yy=str(y)[2:]
    jobs.append((f'https://www.fec.gov/files/bulk-downloads/{y}/oth{yy}.zip', f'{BULK}/oth{yy}.zip', f'oth{yy}'))
# historical + current IE CSVs (2024/2026 already live in outside_money/raw/; still archive a dated copy only if missing)
IEH='/workspace/gop-lobby-graph/full/outside_money/raw/ie_hist'
for y in range(2010,2027,2):
    url=f'https://www.fec.gov/files/bulk-downloads/{y}/independent_expenditure_{y}.csv'
    dest=f'{IEH}/independent_expenditure_{y}.csv'
    jobs.append((url,dest,f'ie{y}'))

def fetch(url, dest, tag):
    if os.path.exists(dest) and os.path.getsize(dest)>0:
        rec=dict(tag=tag,url=url,dest=dest,status='already_present',bytes=os.path.getsize(dest),at=NOW)
        print('skip',tag,rec['bytes'],flush=True)
        with open(MAN,'a') as f: f.write(json.dumps(rec)+'\n')
        return rec
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    tmp=dest+'.part'
    req=urllib.request.Request(url, headers={'User-Agent':UA})
    t0=time.time()
    h=hashlib.sha256(); n=0
    with urllib.request.urlopen(req, timeout=600) as r, open(tmp,'wb') as out:
        while True:
            b=r.read(1<<20)
            if not b: break
            out.write(b); h.update(b); n+=len(b)
    os.rename(tmp,dest)
    rec=dict(tag=tag,url=url,dest=dest,status='downloaded',bytes=n,sha256=h.hexdigest(),seconds=round(time.time()-t0,1),at=datetime.datetime.now().astimezone().isoformat(timespec='seconds'))
    print('got',tag,n,rec['seconds'],'s',flush=True)
    with open(MAN,'a') as f: f.write(json.dumps(rec)+'\n')
    return rec

for url,dest,tag in jobs:
    for i in range(4):
        try:
            fetch(url,dest,tag); break
        except Exception as e:
            print('err',tag,i,e,flush=True); time.sleep(15*(i+1))
    else:
        print('FAILED',tag,flush=True); sys.exit(1)
print('ALL FETCHES DONE',flush=True)
