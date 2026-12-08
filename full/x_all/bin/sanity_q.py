import json,sys
B='/workspace/gop-lobby-graph/full/x_all/'
Q=json.load(open(B+'queue.json')); BL={b['id']:b for b in Q['blocks']}
bid,need=sys.argv[1].split('.',1); b=BL[bid]; cid=need.split(':')[0]; ch=Q['chunks'][cid]
names=b['halves']['ab'.index(need.split(':')[1])] if ':' in need else b['names']
nm='('+' OR '.join(f'"{x}"' for x in names)+')'
print(f"list:{ch['list_id']} {nm} -is:retweet" if ch.get('type')=='list' else '('+' OR '.join('from:'+h for h in ch['handles'])+') '+nm+' -is:retweet')
