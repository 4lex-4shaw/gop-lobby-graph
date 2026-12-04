"""rescan_build.py: create/extend x_all/rescan_queue.json (persistent re-scan queue, added 2026-12-03).
Order (priority): all L0 list queries (one per name block; the list holds every member handle of both parties) in block order
(blocks are already ordered by tier / attributable income, highest first), then every off-list chunk query block by block (long tail).
Per qid: last_scanned (ET ISO with offset) and newest_id. Seeded from state.json done[qid].at (first full pass, finished 2026-12-02);
if a qid has no recorded date, falls back to queue.json start_time (original X-layer window start).
Never rewrites existing per-qid entries; only adds missing qids. Keeps a .prev_ copy before changing the file."""
import json,os,shutil,datetime
B='/workspace/gop-lobby-graph/full/x_all/'
Q=json.load(open(B+'queue.json')); S=json.load(open(B+'state.json'))
P=B+'rescan_queue.json'
now=datetime.datetime.now().astimezone().isoformat(timespec='seconds')
if os.path.exists(P):
  R=json.load(open(P)); shutil.copy(P,B+'rescan_queue.prev_'+datetime.datetime.now().strftime('%Y%m%d_%H%M')+'.json')
else:
  R={'created_at':now,'cycle':1,'cycle_started_at':now,'pos':0,'order':[],'q':{},'cycles':[],
     'notes':'Re-scan queue. Each query is re-run with start_time = its last_scanned time (UTC) so only newer posts are fetched. Hits are logged with qid suffix .r<cycle>.'}
order=[]
for b in Q['blocks']:
  if 'L0' in b['need']: order.append(b['id']+'.L0')
for b in Q['blocks']:
  for c in b['need']:
    if c!='L0': order.append(b['id']+'.'+c)
added=0
for qid in order:
  if qid not in R['q']:
    d=S['done'].get(qid)
    # latest page time for that qid (p2.. follow-ups ran later but cover older posts; base time is the first page time)
    R['q'][qid]={'last_scanned':d['at'] if d else Q['start_time'],'newest_id':None,'seed':'state.done' if d else 'queue.start_time','scans':0}
    added+=1
R['order']=order
R['updated_at']=now
json.dump(R,open(P+'.tmp','w')); os.replace(P+'.tmp',P)
print('order',len(order),'added',added,'cycle',R['cycle'],'pos',R['pos'],'L0',sum(1 for o in order if o.endswith('.L0')))
