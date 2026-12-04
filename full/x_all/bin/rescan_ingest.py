"""rescan_ingest.py <bundle.json>: ingest a TS-SDK re-scan batch [{qid, page, called_at, start_time, result, est_left}] (added 2026-12-03).
qid is the base queue qid (e.g. K12.O7:a); calls/hits are logged as <qid>.r<cycle>[.p<page>].
Appends to x_calls_all.csv + raw/ (append-only), hits_raw.jsonl (append-only); updates rescan_queue.json per-qid last_scanned/newest_id
(only after page 1 of that qid is ingested) and advances pos. Does not touch state.json done{} of the first pass."""
import sys,os,json,csv
sys.path.insert(0,os.path.dirname(__file__)); import xlog
B=xlog.BASE
Q=json.load(open(B+'queue.json')); BL={b['id']:b for b in Q['blocks']}
R=json.load(open(B+'rescan_queue.json'))
MH={r['handle'].lower():r for r in csv.DictReader(open(B+'member_handles_all_party.csv'))}
bun=json.load(open(sys.argv[1])); cyc=R['cycle']; nposts=0; nmh=0; errs=0
for it in bun:
  base=it['qid']; pg=it.get('page',1); rid=f"{base}.r{cyc}"+(f".p{pg}" if pg>1 else '')
  j=it['result'] if isinstance(it['result'],dict) else {'_unparsed':str(it['result'])[:3000]}
  bid,cid=base.split('.')[0],base.split('.')[1]; b=BL[bid]; cid0=cid.split(':')[0]; ch=Q['chunks'][cid0]
  summ=(f"rescan {rid}: " + (f"list:{ch['list_id']} ({len(ch['handles'])} probed on-list member handles)" if ch.get('type')=='list' else f"{len(ch['handles'])} member handles")
        + f" x {len(b['names'])} name strings ({len(b['persons'])} persons); start_time={it['start_time']}")
  err=None
  if 'data' not in j and 'meta' not in j: err=(j.get('title') or j.get('detail') or str(j)[:200])
  xlog.log_call('search_posts_all',rid,summ,j,None,'',None,('ERROR '+err) if err else f"est_reads_left_run={it.get('est_left','')}")
  if err:
    errs+=1; R.setdefault('errors',[]).append({'qid':rid,'at':xlog.now(),'err':err}); continue
  U={u['id']:u.get('username','') for u in (j.get('includes') or {}).get('users',[])}
  MD={m['media_key']:m for m in (j.get('includes') or {}).get('media',[])}
  for p in j.get('data',[]) or []:
    np=p.get('note_post') or p.get('note_tweet'); txt=p.get('text','')+' '+(np.get('text','') if isinstance(np,dict) else '')
    alts=[MD.get(mk,{}).get('alt_text') or '' for mk in (p.get('attachments') or {}).get('media_keys',[])]
    types=[MD.get(mk,{}).get('type','') for mk in (p.get('attachments') or {}).get('media_keys',[])]
    hay=(txt+' '+' '.join(alts)).lower(); matched=[s for s in b['names'] if s.lower() in hay]
    au=U.get(p.get('author_id'),''); mrow=MH.get(au.lower())
    ments=[m.get('username') for m in ((p.get('entities') or {}).get('mentions') or [])]
    rec=dict(found_at=xlog.now(),qid=rid,member_author=bool(mrow),member_bioguide=(mrow or {}).get('bioguide',''),post_id=p['id'],url=f"https://x.com/{au or 'i'}/status/{p['id']}",author=au,created_at=p.get('created_at'),
             conversation_id=p.get('conversation_id'),media=types,alt_text=[x for x in alts if x],matched=matched,mentions=ments,referenced=p.get('referenced_tweets') or p.get('referenced_posts'),text=txt.strip())
    open(B+'hits_raw.jsonl','a').write(json.dumps(rec)+'\n'); nposts+=1
    if mrow and matched: nmh+=1
  if pg==1:
    e=R['q'][base]; e['prev_scanned']=e['last_scanned']; e['last_scanned']=it['called_at']; e['scans']=e.get('scans',0)+1; e['last_cycle']=cyc
    nid=(j.get('meta') or {}).get('newest_id')
    if nid: e['newest_id']=nid
    i=R['order'].index(base)
    if i+1>R['pos']: R['pos']=i+1
nt_left=[it['qid'] for it in bun if (it['result'] or {}).get('meta',{}).get('next_token')]
if R['pos']>=len(R['order']):
  R['cycles'].append({'cycle':cyc,'started_at':R['cycle_started_at'],'completed_at':xlog.now(),'queries':len(R['order'])})
  R['cycle']=cyc+1; R['cycle_started_at']=xlog.now(); R['pos']=0; print('CYCLE COMPLETE',cyc)
R['updated_at']=xlog.now()
json.dump(R,open(B+'rescan_queue.json.tmp','w')); os.replace(B+'rescan_queue.json.tmp',B+'rescan_queue.json')
print(f'ingested {len(bun)} calls, posts {nposts}, member-author name-match hits {nmh}, errors {errs}, pos {R["pos"]}/{len(R["order"])}, unpaged next_tokens {nt_left}')
