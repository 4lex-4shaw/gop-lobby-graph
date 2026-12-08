"""Timeline check for the v14 crypto events (2026-12-08 ET)."""
import os, threading, http.server, socketserver, functools, json, re
from playwright.sync_api import sync_playwright
root = os.path.dirname(os.path.abspath(__file__))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=root)); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
out = {"errs": []}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1400, "height": 1000})
    pg.on("pageerror", lambda e: out["errs"].append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/index.html"); pg.wait_for_selector("svg circle", timeout=120000)
    pg.locator("select[data-label='Time window (ties and money)']").select_option("all"); pg.wait_for_timeout(400)
    inp = pg.locator("input[placeholder^='e.g. Ballard']")
    for q in ["World Liberty Financial", "$TRUMP memecoin", "Binance Holdings", "Justin Sun (Blue Anthem", "USD1 stablecoin"]:
        inp.fill(q); inp.press("Enter"); pg.wait_for_timeout(800)
        pg.locator("button", has_text="Show policy timeline").first.click(); pg.wait_for_timeout(1500)
        rows = pg.evaluate("(() => { const h = Array.from(document.querySelectorAll('h2,h3')).find(h => h.textContent === 'Policy timeline'); return h ? Array.from(h.parentElement.querySelectorAll('tr')).map(r=>Array.from(r.children).map(c=>c.textContent).join(' | ').slice(0,230)) : null; })()")
        out[q] = rows[:24] if rows else rows
        pg.locator("button", has_text="Hide policy timeline").first.click(); pg.wait_for_timeout(300)
        out.setdefault("input_count", []).append(pg.locator("input[placeholder^='e.g. Ballard']").count())
        if pg.locator("button", has_text=re.compile("^Clear")).count(): pg.locator("button", has_text=re.compile("^Clear")).first.click(); pg.wait_for_timeout(300)
    b.close()
print(json.dumps(out, indent=1, ensure_ascii=False))
