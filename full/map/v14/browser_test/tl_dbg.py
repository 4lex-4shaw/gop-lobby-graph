import os, sys, threading, http.server, socketserver, functools, json
from playwright.sync_api import sync_playwright
root = os.path.dirname(os.path.abspath(__file__))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=root)); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
errs = []
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1400, "height": 1000})
    pg.on("pageerror", lambda e: errs.append(str(e)[:400])); pg.on("console", lambda m: errs.append("console:" + m.text[:300]) if m.type == "error" else None)
    pg.goto(f"http://127.0.0.1:{port}/" + sys.argv[1]); pg.wait_for_selector("svg circle", timeout=120000)
    pg.locator("button", has_text="Show policy timeline").first.click(); pg.wait_for_timeout(3000)
    print(errs[:5], len(pg.evaluate("document.body.innerText")), pg.locator("button", has_text="Hide policy timeline").count())
    b.close()
