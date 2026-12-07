"""Unify Trump posts: Twitter archive 2009-2021 (MarkHershey/CompleteTrumpTweetsArchive CSVs pulled here), Truth Social archive JSON and
trumpstruth.org crawls (timeline2024/raw and raw/ here). Dedup by URL/id. Writes evidence/posts_all_<TS>.jsonl.gz."""
import csv,json,glob,gzip,datetime,re,html,io
TS=datetime.datetime.now().strftime('%Y%m%d_%H%M')
P={}
def add(date,url,text,src):
    if not url or not date: return
    k=re.sub(r'^https?://(www\.)?','',url).rstrip('/')
    k=re.sub(r'twitter\.com/realDonaldTrump/status/','x.com/realDonaldTrump/status/',k)
    if k in P and len(P[k]['t'])>=len(text or ''): return
    P[k]={'d':date,'u':url,'t':text or '','s':src}
for f in sorted(glob.glob('raw/tweets/*.csv')):
    raw=open(f,'rb').read().decode('utf-8','replace')
    for r in csv.reader(io.StringIO(raw)):
        if len(r)<4 or r[0].strip()=='ID': continue
        t=r[1].strip(); u=r[2].strip(); x=r[3].strip()
        try: d=datetime.datetime.strptime(t,'%Y-%m-%d %H:%M').strftime('%Y-%m-%d')
        except Exception: continue
        add(d,u.replace('twitter.com','x.com'),x,'twitter_archive')
for f in glob.glob('../../timeline2024/raw/truth_archive_*.json'):
    for p in json.load(open(f)):
        txt=html.unescape(re.sub(r'<[^>]+>',' ',p.get('content') or ''))
        add((p.get('created_at') or '')[:10],f"https://truthsocial.com/@realDonaldTrump/{p['id']}",re.sub(r'\s+',' ',txt).strip(),'truth_archive')
for f in sorted(glob.glob('../../timeline2024/raw/trumpstruth_*.jsonl'))+sorted(glob.glob('raw/trumpstruth_*.jsonl')):
    for l in open(f):
        try: p=json.loads(l)
        except Exception: continue
        add((p.get('created_at') or '')[:10],p.get('url') or p.get('trumpstruth_url'),p.get('content'),'trumpstruth')
with gzip.open(f'evidence/posts_all_{TS}.jsonl.gz','wt') as o:
    for k,v in sorted(P.items(),key=lambda kv: kv[1]['d']): o.write(json.dumps(v)+'\n')
import collections
print(len(P),collections.Counter(v['s'] for v in P.values()),collections.Counter(v['d'][:4] for v in P.values()))
