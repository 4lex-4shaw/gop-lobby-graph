"""GovInfo BILLSTATUS bulk zips (keyless), congresses 111-119, types hr/s/hjres/sjres. Downloads to raw/billstatus_<TS>/ then parses
every bill that passed at least one chamber into raw/bills_passed_<TS>.jsonl.gz (append-only, timestamped)."""
import urllib.request,zipfile,io,os,json,gzip,datetime,re,sys,time
import xml.etree.ElementTree as ET
TS=datetime.datetime.now().strftime('%Y%m%d_%H%M')
D=f'raw/billstatus_{TS}'; os.makedirs(D,exist_ok=True)
out=gzip.open(f'raw/bills_passed_{TS}.jsonl.gz','wt')
def tx(e,p):
    x=e.find(p); return (x.text or '').strip() if x is not None and x.text else ''
tot=0
for c in range(111,120):
    for t in ['hr','s','hjres','sjres']:
        u=f'https://www.govinfo.gov/bulkdata/BILLSTATUS/{c}/{t}/BILLSTATUS-{c}-{t}.zip'
        fn=f'{D}/BILLSTATUS-{c}-{t}.zip'
        for k in range(5):
            try:
                urllib.request.urlretrieve(u,fn); break
            except Exception as ex: print('retry',u,ex,file=sys.stderr,flush=True); time.sleep(10)
        z=zipfile.ZipFile(fn); n=0
        for nm in z.namelist():
            if not nm.endswith('.xml'): continue
            r=ET.fromstring(z.read(nm)); b=r.find('bill')
            if b is None: continue
            acts=[]
            for it in b.findall('actions/item'):
                acts.append((tx(it,'actionDate'),tx(it,'type'),tx(it,'text'),tx(it,'actionCode')))
            def first(pred):
                ds=sorted(a[0] for a in acts if pred(a)); return ds[0] if ds else ''
            ph=first(lambda a: re.match(r'(Passed|On passage Passed|Passed/agreed to) ?(/agreed to )?in House|.*Passed/agreed to in House',a[2]) is not None or a[3] in ('H38310','8000'))
            ps=first(lambda a: 'Passed/agreed to in Senate' in a[2] or a[3]=='17000')
            law=first(lambda a: a[1]=='BecameLaw' or a[2].startswith('Became Public Law') or a[3] in ('36000','E40000'))
            veto=first(lambda a: a[1]=='Veto' or 'Vetoed by President' in a[2] or a[3]=='31000')
            laws=[tx(l,'number') for l in b.findall('laws/item')]
            if not (ph or ps or law or laws): continue
            num=tx(b,'number') or tx(b,'billNumber'); typ=(tx(b,'type') or tx(b,'billType')).lower()
            title=tx(b,'title')
            rec={'bill_id':f'{typ}{num}-{c}','congress':c,'type':typ,'number':num,'title':title,'policy_area':tx(b,'policyArea/name'),
                 'introduced':tx(b,'introducedDate'),'passed_house':ph,'passed_senate':ps,'became_law':law,'vetoed':veto,'laws':laws,
                 'subjects':[tx(s,'name') for s in b.findall('subjects/legislativeSubjects/item')][:12],
                 'sponsor':tx(b,'sponsors/item/fullName'),'source_zip':u,'_pulled_at':datetime.datetime.now().astimezone().isoformat()}
            out.write(json.dumps(rec)+'\n'); n+=1
        tot+=n; print(c,t,n,flush=True)
out.close(); print('done',tot)
