import json,gzip,glob,collections,re,sys,datetime
from entmap import load_rows
from namematch import Matcher
rows,ids=sys.argv[1],sys.argv[2]
TS=datetime.datetime.now().strftime('%Y%m%d_%H%M')
N=load_rows(rows,ids)
posts=[json.loads(l) for l in gzip.open(sorted(glob.glob('evidence/posts_all_*'))[-1],'rt')]
meta={}
for l in gzip.open(sorted(glob.glob('raw/fr_presdocs_meta_*'))[-1],'rt'):
    d=json.loads(l); meta[d['document_number']]=d
txt={}
for f in glob.glob('raw/fr_presdocs_text_*.jsonl*'):
    op=gzip.open if f.endswith('.gz') else open
    try:
        for l in op(f,'rt'):
            try: d=json.loads(l)
            except Exception: continue
            if d.get('text'): txt[d['document_number']]=d['text']
    except EOFError: pass
lc=collections.Counter()
for p in posts:
    for w in re.findall(r'\b[a-z]{5,}\b',p['t']): lc[w]+=1
for t in txt.values():
    for w in re.findall(r'\b[a-z]{5,}\b',t): lc[w]+=1
common={w for w,c in lc.items() if c>=3}
ents=[(n['i'],n['name'],n['k']) for n in N if n['k'] in 'KFNSBRVPL']
pt=set()
for n in N:
    if n['k'] in 'MLP': pt.update(t.upper() for t in re.findall(r"[A-Za-z']+",n['name']))
low=' '.join(p['t'] for p in posts if p['t'])
M=Matcher(ents,common,frozenset(pt))
pm=[]
for j,p in enumerate(posts):
    h=M.find(p['t'])
    if h: pm.append({'post':j,'d':p['d'],'u':p['u'],'nodes':sorted(h)})
fm=[]
for dn,d in meta.items():
    s=(d.get('title') or '')+' \n '+(d.get('abstract') or '')+' \n '+txt.get(dn,'')
    h=M.find(s)
    if h: fm.append({'doc':dn,'d':d.get('signing_date'),'nodes':sorted(h),'title':d.get('title')})
json.dump({'built_at':datetime.datetime.now().astimezone().isoformat(),'rows':rows,'posts':pm,'fr':fm,'fr_text_n':len(txt)},gzip.open(f'evidence/name_matches_{TS}.json.gz','wt'))
nc=collections.Counter(i for m in pm for i in m['nodes']); fc=collections.Counter(i for m in fm for i in m['nodes'])
print('posts with match',len(pm),'fr docs with match',len(fm),'fr texts',len(txt))
print('top post entities',[(N[i]['name'],N[i]['k'],c) for i,c in nc.most_common(60)])
print('top fr entities',[(N[i]['name'],N[i]['k'],c) for i,c in fc.most_common(60)])
