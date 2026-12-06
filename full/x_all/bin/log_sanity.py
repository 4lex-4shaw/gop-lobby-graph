import sys,os,json
sys.path.insert(0,os.path.dirname(__file__)); import xlog
d=json.load(open(sys.argv[1]))
xlog.log_call('search_posts_all',d['qid']+'.sanity','pipeline sanity check: same query, start_time=2025-06-01 (not a rescan; results not ingested as hits)',d['result'],None,'',None,'est_reads_left_run=10')
print('logged')
