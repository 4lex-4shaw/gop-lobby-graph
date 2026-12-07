import re,json,time,urllib.request,datetime,html,sys
TS=datetime.datetime.now().strftime('%Y%m%d_%H%M')
out=open(f'raw/trumpstruth_crawl_{TS}.jsonl','w');seen=set();page=1;url='https://www.trumpstruth.org/?sort=desc&per_page=100'
while True:
    for i in range(5):
        try: h=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read().decode();break
        except Exception as e: print('retry',e,file=sys.stderr);time.sleep(10)
    blocks=h.split('<div class="status" data-status-url="')[1:]; mind='9999'; new=0
    for b in blocks:
        sid=b[:b.find('"')]
        if sid in seen: continue
        seen.add(sid);new+=1
        dt=re.search(r'<time datetime="([^"]+)"',b); ts=re.search(r'href="(https://truthsocial.com/[^"]+)"',b)
        c=re.search(r'<div class="status__content"[^>]*>(.*?)</div>',b,re.S)
        txt=html.unescape(re.sub(r'<[^>]+>',' ',c.group(1))).strip() if c else ''
        txt=re.sub(r'\s+',' ',txt)
        d=dt.group(1) if dt else ''
        mind=min(mind,d) if d else mind
        out.write(json.dumps({'trumpstruth_url':sid,'created_at':d,'url':ts.group(1) if ts else None,'content':txt,'_pulled_at':datetime.datetime.now().astimezone().isoformat(),'_page':page})+'\n')
    out.flush(); print(page,new,mind,flush=True)
    if new==0 or mind<'2026-12-02': break
    m=None
    for cu in re.findall(r'href="(https://www.trumpstruth.org\?sort=desc&amp;per_page=100&amp;cursor=([^"]+))"',h):
        import base64
        try: dec=base64.b64decode(cu[1]+'==').decode()
        except Exception: continue
        if '"_pointsToNextItems":true' in dec: m=cu
    if not m: break
    url=html.unescape(m[0]); page+=1; time.sleep(1.5)
