"""Headless check of page_v9 (map v12) under a CSP with no 'unsafe-eval' (2026-12-07 ET)."""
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
    cnt = lambda: pg.evaluate("[document.querySelectorAll('svg circle').length, document.querySelectorAll('svg line, svg path').length, Array.from(document.querySelectorAll('svg line')).filter(l => (+l.getAttribute('x1') === 0 && +l.getAttribute('y1') === 0) || (+l.getAttribute('x2') === 0 && +l.getAttribute('y2') === 0)).length]")  # third = lines anchored at unplaced (0,0) nodes; must be 0
    val = lambda lab: pg.locator(f"select[data-label='{lab}']").input_value()
    out["default_window"] = [val("Time window (ties and money)"), val("From"), val("To")]
    out["default_lobbyist_display"] = val("Lobbyist display")
    out["default_circles_lines"] = cnt()
    kt = lambda: pg.evaluate("[Array.from(document.querySelectorAll('svg title')).filter(t=>t.textContent.endsWith('(Trump-controlled or Trump-directed vehicle)')).length, Array.from(document.querySelectorAll('svg title')).filter(t=>t.textContent.endsWith('(Donor to a Trump vehicle)')).length]")
    out["default_trump_nodes_donor_nodes"] = kt()
    props = lambda: pg.evaluate("Array.from(document.querySelectorAll('[data-k=Properties] li')).map(l=>l.textContent)")
    inp = pg.locator("input[placeholder^='e.g. Ballard']")
    res = {}
    for q in ["Covington & Burling", "Republican Governors Association", "Congressional Leadership Fund", "Caitlin Koury", "Board of Peace", "Trump Presidential Library", "Trump Vance Inaugural", "ballroom", "Freedom 250", "Kennedy Center", "Securing American Greatness", "SB Group US", "Save America", "Embassy of the United Arab Emirates"]:
        inp.fill(q); inp.press("Enter"); pg.wait_for_timeout(500)
        out.setdefault("trump_titles_on_select", {})[q] = kt()
        res[q] = [x[:160] for x in props() if x.startswith(("Party lean", "Lean", "Type", "Firm or employer", "Lean evidence", "Gifts to Trump", "Donor disclosure", "Money received", "Gave to"))][:6] + [cnt()]
        out.setdefault("sphere_heads", []).append(pg.evaluate("Array.from(document.querySelectorAll('h3')).map(h=>h.textContent).filter(t=>t.startsWith('Sphere') || t.startsWith('Combined'))")[:2])
        pg.locator("button", has_text=re.compile("^Clear")).first.click() if pg.locator("button", has_text=re.compile("^Clear")).count() else None
        pg.wait_for_timeout(200)
    out["details"] = res
    out["baseline_circles_lines"] = cnt()
    # multi-select via Enter-to-add (group by firm default)
    for q in ["Ballard Partners", "Susie Wiles", "Tony Fabrizio"]:
        inp.fill(q); inp.press("Enter"); pg.wait_for_timeout(500)
    out["multi_heads"] = pg.evaluate("Array.from(document.querySelectorAll('h3')).map(h=>h.textContent).filter(t=>t.startsWith('Combined') || t.startsWith('Shared'))")
    out["multi_svg_shared_labels"] = pg.evaluate("Array.from(document.querySelectorAll('svg text')).map(t=>t.textContent).filter(t=>t.includes('◆'))")[:8]
    out["multi_circles_lines"] = cnt()
    out["firm_mode_circles_lines"] = cnt()
    ld = pg.locator("select[data-label='Lobbyist display']"); ld.select_option("people"); pg.wait_for_timeout(500)
    out["people_mode_circles_lines"] = cnt()
    ld.select_option("firms"); pg.wait_for_timeout(300)
    pg.locator("select[data-label='Time window (ties and money)']").select_option("all"); pg.wait_for_timeout(400)
    out["all_time_window"] = [val("From"), val("To")]; out["all_time_circles_lines"] = cnt(); out["all_time_trump_nodes_donor_nodes"] = kt()
    out["lean_section"] = pg.evaluate("(() => { const h = Array.from(document.querySelectorAll('h3')).find(h => h.textContent === 'How party lean is derived'); return h ? h.parentElement.textContent.slice(0, 600) : null; })()")
    out["lean_table_rows"] = pg.evaluate("(() => { const h = Array.from(document.querySelectorAll('h3')).find(h => h.textContent === 'How party lean is derived'); return h ? Array.from(h.parentElement.querySelectorAll('tr')).map(r=>r.textContent).slice(0,16) : null; })()")
    out["trump_section"] = pg.evaluate("(() => { const h = Array.from(document.querySelectorAll('h3')).find(h => h.textContent === 'Trump-controlled nonprofits and vehicles'); return h ? [h.parentElement.querySelectorAll('tr').length, h.parentElement.textContent.slice(0, 900)] : null; })()")
    out["csp"] = pg.evaluate("window.__csp || []"); out["errs"] = pg.evaluate("window.__errs || []")
    pg.screenshot(path=os.path.join(root, "shot_v12.png"))
    b.close()
print(json.dumps(out, indent=1, ensure_ascii=False))
