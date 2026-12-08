"""Headless check of page_v11 (map v14) under a CSP with no 'unsafe-eval' (2026-12-08 ET). Run after bun build (see v12/browser_test/README.md)."""
import sys, json, time, threading, http.server, socketserver, functools, os, re
from playwright.sync_api import sync_playwright
root = os.path.dirname(os.path.abspath(__file__))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=root)); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
out = {"console_errors": [], "pageerrors": []}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1400, "height": 1000})
    pg.on("console", lambda m: out["console_errors"].append(m.text[:300]) if m.type in ("error", "warning") else None)
    pg.on("pageerror", lambda e: out["pageerrors"].append(str(e)))
    pg.add_init_script("document.addEventListener('securitypolicyviolation', e => { (window.__csp = window.__csp || []).push(e.violatedDirective + ' ' + e.blockedURI); });")
    t0 = time.time(); pg.goto(f"http://127.0.0.1:{port}/index.html"); pg.wait_for_selector("svg circle", timeout=120000); out["load_s"] = round(time.time() - t0, 2)
    cnt = lambda: pg.evaluate("[document.querySelectorAll('svg circle').length, document.querySelectorAll('svg line, svg path').length, Array.from(document.querySelectorAll('svg line')).filter(l => (+l.getAttribute('x1') === 0 && +l.getAttribute('y1') === 0) || (+l.getAttribute('x2') === 0 && +l.getAttribute('y2') === 0)).length]")
    kt = lambda: pg.evaluate("[Array.from(document.querySelectorAll('svg title')).filter(t=>t.textContent.endsWith('(Trump-controlled or Trump-directed vehicle)')).length, Array.from(document.querySelectorAll('svg title')).filter(t=>t.textContent.endsWith('(Investor, partner or insider in a Trump crypto venture)')).length]")
    out["default_circles_lines"] = cnt(); out["default_T_Y_titles"] = kt()
    props = lambda: pg.evaluate("Array.from(document.querySelectorAll('[data-k=Properties] li')).map(l=>l.textContent)")
    body = lambda: pg.evaluate("document.body.innerText")
    inp = pg.locator("input[placeholder^='e.g. Ballard']")
    res = {}
    for q in ["World Liberty Financial", "$TRUMP memecoin", "$MELANIA memecoin", "Justin Sun (Blue Anthem", "ALT5 Sigma", "MGX (Abu Dhabi)", "Kelsier Ventures", "Binance Holdings", "Donald J. Trump", "DT Marks DEFI", "CIC Digital"]:
        inp.fill(q); inp.press("Enter"); pg.wait_for_timeout(600)
        tx = body()
        res[q] = {"props": [x[:200] for x in props()][:7], "counts": cnt(), "T_Y": kt(),
                  "has_crypto_text": [s for s in ["Money in", "Control", "Disclosure", "WLFI", "USD1", "OGE", "alleg"] if s in tx]}
        if pg.locator("button", has_text=re.compile("^Clear")).count(): pg.locator("button", has_text=re.compile("^Clear")).first.click()
        pg.wait_for_timeout(200)
    out["details"] = res
    pg.locator("select[data-label='Time window (ties and money)']").select_option("all"); pg.wait_for_timeout(400)
    out["all_time_circles_lines"] = cnt(); out["all_time_T_Y"] = kt()
    bt = pg.locator("button", has_text=re.compile("^Trump crypto$"))
    out["preset_button"] = bt.count()
    if bt.count(): bt.first.click(); pg.wait_for_timeout(600); out["preset_crypto_circles_lines"] = cnt(); out["preset_crypto_T_Y"] = kt()
    out["legend_has_family"] = "Trump crypto ventures" in body()
    out["crypto_section"] = pg.evaluate("(() => { const h = Array.from(document.querySelectorAll('h3,h2')).find(h => h.textContent === 'Trump crypto ventures'); return h ? [h.parentElement.querySelectorAll('tr').length, h.parentElement.textContent.slice(0, 1500)] : null; })()")
    out["toc_crypto"] = pg.evaluate("Array.from(document.querySelectorAll('a,button,li')).filter(e=>e.textContent==='Trump crypto ventures').length")
    out["csp"] = pg.evaluate("window.__csp || []"); out["errs"] = pg.evaluate("window.__errs || []")
    pg.screenshot(path=os.path.join(root, "shot_v14.png"))
    b.close()
print(json.dumps(out, indent=1, ensure_ascii=False))
