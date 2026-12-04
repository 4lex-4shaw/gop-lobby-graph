"""rescan_emit.py N: print JSON list of the next N re-scan items {qid, query, start_time(UTC Z)} from rescan_queue.json pos."""
import json,sys,datetime
B='/workspace/gop-lobby-graph/full/x_all/'
Q=json.load(open(B+'queue.json')); R=json.load(open(B+'rescan_queue.json')); BL={b['id']:b for b in Q['blocks']}
def q(bid,need):
  b=BL[bid]; cid=need.split(':')[0]; ch=Q['chunks'][cid]
  names=b['halves']['ab'.index(need.split(':')[1])] if ':' in need else b['names']
  nm='('+' OR '.join(f'"{x}"' for x in names)+')'
  s=f"list:{ch['list_id']} {nm} -is:retweet" if ch.get('type')=='list' else '('+' OR '.join('from:'+h for h in ch['handles'])+') '+nm+' -is:retweet'
  assert len(s)<=1024; return s
N=int(sys.argv[1]); out=[]
for qid in R['order'][R['pos']:R['pos']+N]:
  bid,need=qid.split('.',1)
  t=datetime.datetime.fromisoformat(R['q'][qid]['last_scanned']).astimezone(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
  out.append({'qid':qid,'query':q(bid,need),'start_time':t})
open(B+'req/rescan_next.jsonl','w').write(''.join(json.dumps(o)+chr(10) for o in out)); print(len(out))
