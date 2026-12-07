import time, threading, http.server, socketserver, functools, os, json
from playwright.sync_api import sync_playwright
root=os.path.dirname(os.path.abspath(__file__))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),functools.partial(Q,directory=root)); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
r={}; errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1400,"height":1000})
    pg.on("pageerror",lambda e: errs.append(str(e))); pg.on("console",lambda m: errs.append(m.text) if m.type=="error" else None)
    t=time.time(); pg.goto(f"http://127.0.0.1:{port}/index.html"); pg.wait_for_selector("svg circle"); r["load"]=time.time()-t
    def act(name,f):
        t=time.time(); f(); pg.evaluate("new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))"); r[name]=round(time.time()-t,2)
    ld=pg.locator("select[data-label='Lobbyist display']"); tw=pg.locator("select[data-label='Time window (ties and money)']")
    act("firms_all", lambda: ld.select_option("firms"))
    act("firms_y09", lambda: tw.select_option("y09"))
    r["firms_y09_counts"]=pg.evaluate("[document.querySelectorAll('svg circle').length, document.querySelectorAll('svg line, svg path').length]")
    act("firms_y18", lambda: tw.select_option("y18"))
    act("people_all", lambda: (ld.select_option("people"), tw.select_option("all")))
    inp=pg.locator("input[placeholder^='e.g. Ballard']")
    for q in ["Ballard Partners","Brian Ballard","Akin","Holland & Knight","National Association of Realtors"]:
        act("add_"+q, lambda: (inp.fill(q), inp.press("Enter")))
    act("5sel_firms", lambda: ld.select_option("firms"))
    act("5sel_y09", lambda: tw.select_option("y09"))
    r["chips_text"]=pg.evaluate("document.body.innerText.match(/Shared by 2 or more selections \\((\\d+)\\)/)?.[0] || ''")
    pg.screenshot(path=os.path.join(root,"shot_perf.png")); b.close()
r["errors"]=errs
print(json.dumps(r,indent=1))
