import sys, json, time, threading, http.server, socketserver, functools, os
from playwright.sync_api import sync_playwright
root = os.path.dirname(os.path.abspath(__file__))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=root)); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
out = {"console_errors": [], "csp": [], "pageerrors": []}
sels_q = sys.argv[1:]  # optional search terms to add as chips
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1400, "height": 1000})
    pg.on("console", lambda m: out["console_errors"].append(m.text[:300]) if m.type in ("error","warning") else None)
    pg.on("pageerror", lambda e: out["pageerrors"].append(str(e)))
    pg.add_init_script("document.addEventListener('securitypolicyviolation', e => { (window.__csp = window.__csp || []).push(e.violatedDirective + ' ' + e.blockedURI); });")
    t0 = time.time()
    pg.goto(f"http://127.0.0.1:{port}/index.html")
    pg.wait_for_selector("svg circle", timeout=120000)
    out["load_s"] = round(time.time() - t0, 2)
    cnt = lambda: pg.evaluate("[document.querySelectorAll('svg circle').length, document.querySelectorAll('svg line, svg path').length]")
    out["all_time_circles_lines"] = cnt()
    sel = pg.locator("select[data-label='Time window (ties and money)']")
    t1 = time.time(); sel.select_option("y09"); pg.wait_for_timeout(300)
    out["y09_s"] = round(time.time() - t1, 2)
    out["y09_from_to"] = [pg.locator("select[data-label='From']").input_value(), pg.locator("select[data-label='To']").input_value()]
    out["y09_circles_lines"] = cnt()
    pg.locator("select[data-label='From']").select_option("2009-01"); pg.locator("select[data-label='To']").select_option("2026-12") if pg.locator("select[data-label='To'] option[value='2026-12']").count() else None
    sel.select_option("all"); pg.wait_for_timeout(200)
    for q in sels_q:
        inp = pg.locator("input[placeholder^='e.g. Ballard']")
        inp.fill(q); inp.press("Enter"); pg.wait_for_timeout(400)
    if os.environ.get("FIRMTOGGLE"):
        ld = pg.locator("select[data-label='Lobbyist display']")
        ld.select_option("firms"); pg.wait_for_timeout(400)
        out["firm_strip"] = pg.evaluate("Array.from(document.querySelectorAll('span')).map(s=>s.textContent).filter(t=>t && t.startsWith('Shared by 2 or more'))[0] || ''")[:1500]
        out["firm_svg"] = pg.evaluate("Array.from(document.querySelectorAll('svg text')).map(t=>t.textContent).filter(t=>t.includes('◆'))")
        ld.select_option("people"); pg.wait_for_timeout(400)
    if sels_q:
        out["strip"] = pg.evaluate("Array.from(document.querySelectorAll('span')).map(s=>s.textContent).filter(t=>t && t.startsWith('Shared by 2 or more'))[0] || ''")[:1500]
        out["svg_labels"] = pg.evaluate("Array.from(document.querySelectorAll('svg text')).map(t=>t.textContent).filter(t=>t.includes('◆'))")
    out["csp"] = pg.evaluate("window.__csp || []")
    pg.screenshot(path=os.path.join(root, "shot.png"))
    b.close()
print(json.dumps(out, indent=1, ensure_ascii=False))
