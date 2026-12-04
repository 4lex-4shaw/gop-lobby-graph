"""newmember_ingest.py <feed.json>: ingest a full-feed backfill of newly added member handles (added 2026-12-03).
Logs every page to x_calls_all.csv/raw (append-only). Matches each post's text/note/alt text against the name strings of ALL queue blocks
(case-insensitive substring, same as ingest.py) minus generic institutional strings (job-title parsing artifacts such as 'Justice Department'),
and appends one hits_raw.jsonl record per matched block with qid <block>.MNEW.r<cycle>."""
import sys,os,json,csv,re
sys.path.insert(0,os.path.dirname(__file__)); import xlog
B=xlog.BASE
GEN=re.compile(r'\b(department|office|committee|house|senate|congress|agency|council|bureau|administration|association|foundation|institute|university|county|city|state|national|federal|commission|group|company|inc|llc)\b',re.I)
Q=json.load(open(B+'queue.json')); R=json.load(open(B+'rescan_queue.json'))
MH={r['handle'].lower():r for r in csv.DictReader(open(B+'member_handles_all_party.csv'))}
F=json.load(open(sys.argv[1])); cyc=R['cycle']
TOK=re.compile(r"[a-z][a-z'\.-]*")
def norm(x): return ' '.join(TOK.findall(x.lower()))
NM={}
for b in Q['blocks']:
  for s in b['names']:
    if len(s)>=7 and ' ' in s and not GEN.search(s): NM.setdefault(norm(s),[]).append((b['id'],s))
LOGGED={l.split(',')[3] for l in open(B+'x_calls_all.csv')}
nh=0; newest=None
for pg in F['pages']:
  j=pg['result']; rid=f"MNEW.feed.r{cyc}.p{pg['page']}"
  if rid not in LOGGED: xlog.log_call('search_posts_all',rid,f"new-member feed backfill: {F['query']} start_time={F['start_time']} page {pg['page']}",j,None,'',None,'')
  if pg['page']==1: newest=(j.get('meta') or {}).get('newest_id')
  U={u['id']:u.get('username','') for u in (j.get('includes') or {}).get('users',[])}
  MD={m['media_key']:m for m in (j.get('includes') or {}).get('media',[])}
  for p in j.get('data',[]) or []:
    np=p.get('note_post') or p.get('note_tweet'); txt=p.get('text','')+' '+(np.get('text','') if isinstance(np,dict) else '')
    alts=[MD.get(mk,{}).get('alt_text') or '' for mk in (p.get('attachments') or {}).get('media_keys',[])]
    types=[MD.get(mk,{}).get('type','') for mk in (p.get('attachments') or {}).get('media_keys',[])]
    hay=(txt+' '+' '.join(alts)).lower(); au=U.get(p.get('author_id'),''); mrow=MH.get(au.lower())
    byb={}
    tk=norm(hay).split()
    grams={' '.join(tk[i:i+n]) for n in (2,3,4) for i in range(len(tk)-n+1)}
    for g in grams:
      for bid,s in NM.get(g,[]): byb.setdefault(bid,[]).append(s)
    ments=[m.get('username') for m in ((p.get('entities') or {}).get('mentions') or [])]
    for bid,matched in byb.items():
      rec=dict(found_at=xlog.now(),qid=f"{bid}.MNEW.r{cyc}",member_author=bool(mrow),member_bioguide=(mrow or {}).get('bioguide',''),post_id=p['id'],url=f"https://x.com/{au or 'i'}/status/{p['id']}",author=au,created_at=p.get('created_at'),
               conversation_id=p.get('conversation_id'),media=types,alt_text=[x for x in alts if x],matched=matched,mentions=ments,text=txt.strip())
      open(B+'hits_raw.jsonl','a').write(json.dumps(rec)+'\n'); nh+=1
      print('HIT',bid,'@'+au,p.get('created_at','')[:10],rec['url'],matched,'::',txt.strip().replace('\n',' ')[:300])
R.setdefault('member_feeds',{})
for h in ('DarlineGrahamSC','reptedford','MarkTedfordOK'):
  R['member_feeds'][h]={'added_at':xlog.now(),'last_scanned':F['called_at'],'newest_id':newest,'query_group':'MNEW'}
R['member_feeds_query']=F['query']
json.dump(R,open(B+'rescan_queue.json.tmp','w')); os.replace(B+'rescan_queue.json.tmp',B+'rescan_queue.json')
print('pages',len(F['pages']),'hits',nh)
