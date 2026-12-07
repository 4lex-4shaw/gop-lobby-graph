#!/usr/bin/env python3
"""Keep up to 2 ld2 and 1 ld203 year-crawls running for 2009-2022. Do not restart done years."""
import os,sys,time,subprocess,datetime
SCRIPT='/workspace/gop-lobby-graph/full/hist2009/scripts/crawl_lda_year.py'
LOG='/workspace/gop-lobby-graph/full/hist2009/logs'
YEARS=list(range(2009,2023))
os.makedirs(LOG,exist_ok=True)
# pids we started
running={'ld2':{}, 'ld203':{}}  # year->Popen
LIMIT={'ld2':2,'ld203':1}

def done(kind,y):
    return os.path.exists(f'/workspace/gop-lobby-graph/full/hist2009/{kind}/raw/{kind}_{y}.done')

def start(kind,y):
    log=open(os.path.join(LOG,f'{kind}_{y}.log'),'a')
    p=subprocess.Popen([sys.executable,'-u',SCRIPT,kind,str(y)],stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
    running[kind][y]=p
    print(datetime.datetime.now().astimezone().isoformat(timespec='seconds'), 'start',kind,y,'pid',p.pid, flush=True)

# adopt already-running years
for kind in ('ld2','ld203'):
    for y in YEARS:
        nxt=f'/workspace/gop-lobby-graph/full/hist2009/{kind}/raw/{kind}_{y}.next'
        don=f'/workspace/gop-lobby-graph/full/hist2009/{kind}/raw/{kind}_{y}.done'
        if os.path.exists(nxt) and not os.path.exists(don):
            # process may already be running; don't double-start. Check pid by pgrep later.
            pass

def alive(p):
    return p.poll() is None

# detect existing python crawls
import os as _os
def already_running_years():
    found={'ld2':set(),'ld203':set()}
    try:
        out=subprocess.check_output(['ps','-eo','args='],text=True)
    except Exception:
        return found
    for line in out.splitlines():
        if 'crawl_lda_year.py' not in line: continue
        parts=line.split()
        try:
            i=next(i for i,p in enumerate(parts) if p.endswith('crawl_lda_year.py'))
            kind,y=parts[i+1],int(parts[i+2])
            found[kind].add(y)
        except Exception:
            pass
    return found

# main loop
while True:
    live=already_running_years()
    # reap our popens
    for kind in running:
        for y,p in list(running[kind].items()):
            if not alive(p):
                print(datetime.datetime.now().astimezone().isoformat(timespec='seconds'), 'exit',kind,y,'code',p.returncode, flush=True)
                del running[kind][y]
    for kind,lim in LIMIT.items():
        active=set(running[kind]) | live[kind]
        need=lim-len(active)
        if need<=0: continue
        for y in YEARS:
            if need<=0: break
            if done(kind,y) or y in active: continue
            start(kind,y); need-=1
    # finished?
    if all(done(k,y) for k in ('ld2','ld203') for y in YEARS) and not any(running[k] for k in running):
        print('ALL DONE', flush=True); break
    time.sleep(30)
