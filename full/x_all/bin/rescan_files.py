"""rescan_files.py qid=assetfile ... (added 2026-12-31): build a rescan bundle from per-call MCP result files
(line1 = JSON result, last line = 'X reads left ... N of 1000 today'), using req/rescan_next.jsonl for query/start_time,
write req/rescan_bundle_<ms>.json and run rescan_ingest.py on it."""
import sys,os,json,re,datetime,subprocess,time
B='/workspace/gop-lobby-graph/full/x_all/'
NX={json.loads(l)['qid']:json.loads(l) for l in open(B+'req/rescan_next.jsonl')}
ET=datetime.timezone(datetime.timedelta(hours=-5))
bun=[]
for a in sys.argv[1:]:
  qid,f=a.split('=',1); lines=open(f).read().splitlines()
  try: res=json.loads(lines[0])
  except Exception: res={'_unparsed':'\n'.join(lines)[:3000]}
  m=re.search(r'(\d+) of \d+ today',lines[-1]); left=int(m.group(1)) if m else ''
  ca=datetime.datetime.fromtimestamp(os.path.getmtime(f),ET).isoformat(timespec='seconds')
  bun.append(dict(qid=qid,query=NX[qid]['query'],start_time=NX[qid]['start_time'],page=1,called_at=ca,est_left=left,result=res))
p=B+f'req/rescan_bundle_{int(time.time()*1000)}.json'; json.dump(bun,open(p,'w'))
subprocess.run(['python3',B+'bin/rescan_ingest.py',p],check=True)
