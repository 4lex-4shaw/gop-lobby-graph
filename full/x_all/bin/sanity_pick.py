import json,re,sys
sys.argv=['x','0']
B='/workspace/gop-lobby-graph/full/x_all/'
Q=json.load(open(B+'queue.json')); BL={b['id']:b for b in Q['blocks']}
R=json.load(open(B+'rescan_queue.json'))
best=None
for l in open(B+'hits_raw.jsonl'):
  h=json.loads(l)
  if not h.get('member_author') or not h.get('matched'): continue
  base=re.sub(r'\.(r\d+|p\d+).*$','',h['qid'])
  if base in R['q'] and not base.startswith('L') and (h.get('created_at') or '')>'2026-11-01': best=(base,h['created_at'],h['post_id'])
print(json.dumps(best))
