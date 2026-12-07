#!/usr/bin/env python3
"""ids.json for a graph whose rows extend an earlier graph: use <graph>/ids.json when present, else the earlier ids plus kind+name for appended rows.
usage: make_ids.py <graph_out_dir> <earlier_ids.json> <dest.json>"""
import sys,json,os
g,prev,dest=sys.argv[1:4]
rows=open(f'{g}/rows.txt').read().split('\n')
if rows and rows[-1]=='': rows=rows[:-1]
if os.path.exists(f'{g}/ids.json'):
    ids=json.load(open(f'{g}/ids.json'))
else:
    ids=json.load(open(prev))
    old=open(os.path.join(os.path.dirname(prev),'rows.txt')).read().split('\n')
    for i in range(min(len(ids),len(rows))): assert rows[i].split('|')[:2]==old[i].split('|')[:2],i
    ids=ids[:len(rows)]+[r.split('|')[0]+r.split('|')[1] for r in rows[len(ids):]]
assert len(ids)==len(rows)
json.dump(ids,open(dest,'w')); print(len(ids))
