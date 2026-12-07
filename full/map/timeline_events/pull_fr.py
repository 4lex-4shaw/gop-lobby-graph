"""Federal Register presidential documents (all types), signed 2009-01-01..today. Append-only: writes raw/fr_presdocs_meta_<TS>.jsonl.gz
then raw/fr_presdocs_text_<TS>.jsonl.gz (full text for non-ceremonial docs). Keyless public API."""
import json,urllib.request,time,datetime,sys,gzip,re
TS=datetime.datetime.now().strftime('%Y%m%d_%H%M')
def get(u,js=True):
    for i in range(6):
        try:
            r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-script (public data)'}),timeout=90).read()
            return json.loads(r) if js else r.decode('utf-8','replace')
        except Exception as e: print('retry',u[:120],e,file=sys.stderr,flush=True); time.sleep(5*(i+1))
    return None
F='&'.join('fields[]='+f for f in ['document_number','title','signing_date','publication_date','html_url','raw_text_url','subtype','executive_order_number','proclamation_number','abstract','president','citation','presidential_document_number'])
docs=[]
for y in range(2009,2027):
    url=f'https://www.federalregister.gov/api/v1/documents.json?conditions[type][]=PRESDOCU&conditions[signing_date][gte]={y}-01-01&conditions[signing_date][lte]={y}-12-31&per_page=1000&order=oldest&{F}'
    n=0
    while url:
        d=get(url)
        if d is None: print('FAILED',y,file=sys.stderr); break
        for x in d.get('results',[]): x['_pulled_at']=datetime.datetime.now().astimezone().isoformat(); docs.append(x); n+=1
        url=d.get('next_page_url')
    print(y,n,flush=True)
with gzip.open(f'raw/fr_presdocs_meta_{TS}.jsonl.gz','wt') as o:
    for x in docs: o.write(json.dumps(x)+'\n')
CER=re.compile(r'\b(Day|Week|Month|Anniversary|Remembrance|Observance|Honoring|Death of|Memorial|Mourning|Flag|Thanksgiving|Heritage|Awareness|Appreciation|Prayer|Commemorat)\b',re.I)
with gzip.open(f'raw/fr_presdocs_text_{TS}.jsonl.gz','wt') as o:
    for i,x in enumerate(docs):
        if x.get('subtype')=='Proclamation' and CER.search(x.get('title') or '') and not re.search(r'tariff|import|trade|duty|steel|aluminum|monument|lumber',x.get('title') or '',re.I): continue
        if not x.get('raw_text_url'): continue
        t=get(x['raw_text_url'],js=False)
        o.write(json.dumps({'document_number':x['document_number'],'text':t,'_pulled_at':datetime.datetime.now().astimezone().isoformat()})+'\n')
        if i%200==0: print('text',i,len(docs),flush=True)
        time.sleep(0.1)
print('done',len(docs))
