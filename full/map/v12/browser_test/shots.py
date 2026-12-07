import os, threading, http.server, socketserver, functools
from playwright.sync_api import sync_playwright
root = os.path.dirname(os.path.abspath(__file__))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=root)); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1400, "height": 1000})
    pg.goto(f"http://127.0.0.1:{port}/index.html"); pg.wait_for_selector("svg circle", timeout=120000)
    svg = pg.locator("svg[style*=grab]").first
    svg.screenshot(path=os.path.join(root, "shot_v12_default.png"))
    inp = pg.locator("input[placeholder^='e.g. Ballard']")
    for q, f in [("Trump Presidential Library", "shot_v12_library.png"), ("Board of Peace", "shot_v12_bop.png")]:
        inp.fill(q); inp.press("Enter"); pg.wait_for_timeout(600)
        svg.screenshot(path=os.path.join(root, f))
        c = pg.locator("button", has_text="Clear")
        if c.count(): c.first.click(); pg.wait_for_timeout(300)
    b.close()
