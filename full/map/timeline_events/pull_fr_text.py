"""Full text for FR presidential docs listed in a meta file (skips ceremonial proclamations). Resumable, append-only per run."""
import json,urllib.request,time,datetime,sys,gzip,re,glob,os
meta=sorted(glob.glob('raw/fr_presdocs_meta_*.jsonl.gz'))[-1]
docs=[json.loads(l) for l in gzip.open(meta,'rt')]
have=set()
for f in glob.glob('raw/fr_presdocs_text_*.jsonl*'):
    op=gzip.open if f.endswith('.gz') else open
    try:
        for l in op(f,'rt'):
            try:
                d=json.loads(l)
                if d.get('text'): have.add(d['document_number'])
            except Exception: pass
    except Exception: pass
TS=datetime.datetime.now().strftime('%Y%m%d_%H%M')
CER=re.compile(r'\b(Day|Week|Month|Anniversary|Remembrance|Observance|Honoring|Death of|Memorial|Mourning|Flag|Thanksgiving|Heritage|Awareness|Appreciation|Prayer|Commemorat)\b',re.I)
o=open(f'raw/fr_presdocs_text_{TS}.jsonl','a')
n=0
for i,x in enumerate(docs):
    if x['document_number'] in have or not x.get('raw_text_url'): continue
    if x.get('subtype')=='Proclamation' and CER.search(x.get('title') or '') and not re.search(r'tariff|import|trade|duty|steel|aluminum|monument|lumber',x.get('title') or '',re.I): continue
    t=None
    for k in range(8):
        try:
            t=urllib.request.urlopen(urllib.request.Request(x['raw_text_url'],headers={'User-Agent':'research-script (public data)'}),timeout=90).read().decode('utf-8','replace'); break
        except Exception as e:
            time.sleep(15*(k+1))
    o.write(json.dumps({'document_number':x['document_number'],'text':t,'_pulled_at':datetime.datetime.now().astimezone().isoformat()})+'\n'); o.flush()
    n+=1
    if n%100==0: print('text',i,len(docs),flush=True)
    time.sleep(0.8)
print('done',n)
