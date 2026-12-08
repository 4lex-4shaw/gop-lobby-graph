#!/usr/bin/env python3
"""Fetch EDGAR documents listed in EFTS result files and print keyword-context snippets.
usage: sec_fetch.py <kw-regex> <id> [<id> ...]   (id = accession:filename as returned by EFTS; cik looked up from the EFTS json)
Raw docs are saved gzipped to raw/sec/<accession>_<file>.gz (append-only)."""
import sys,os,re,json,glob,gzip,time,html,urllib.request
HERE=os.path.dirname(os.path.abspath(__file__))
UA={'User-Agent':'Alex Forshaw research fv5z2nvm@mail.grokbot.com'}
CIK={}
for f in glob.glob(f'{HERE}/raw/efts*.json'):
    for x in json.load(open(f)).get('hits',{}).get('hits',[]): CIK[x['_id']]=x['_source']['ciks'][0]
kw=re.compile(sys.argv[1],re.I)
def text(b):
    t=b.decode('utf-8','replace'); t=re.sub(r'(?is)<(script|style).*?</\1>',' ',t); t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(t); return re.sub(r'\s+',' ',t)
for i in sys.argv[2:]:
    acc,fn=i.split(':'); cik=CIK.get(i) or sys.exit('no cik '+i)
    p=f'{HERE}/raw/sec/{acc}_{fn}.gz'
    if not os.path.exists(p):
        u=f'https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace("-","")}/{fn}'
        b=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read(); gzip.open(p,'wb').write(b); time.sleep(0.25)
    t=text(gzip.open(p).read())
    print('=====',i,'cik',cik,len(t))
    last=-1000
    for m in kw.finditer(t):
        if m.start()-last<500: continue
        last=m.start(); print('  …'+t[max(0,m.start()-350):m.end()+450]+'…')
