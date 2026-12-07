"""Headless check of the policy timeline (map v13) under a CSP with no 'unsafe-eval'. usage: python3 test_tl.py [shot.png]"""
import sys, json, time, threading, http.server, socketserver, functools, os, re
from playwright.sync_api import sync_playwright
root = os.path.dirname(os.path.abspath(__file__))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=root)); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
out = {"console_errors": [], "pageerrors": []}
CASES = [s for s in os.environ.get("TL_CASES", "").split(";") if s]
SEC = "(() => { const h = Array.from(document.querySelectorAll('h3')).find(h => h.textContent === 'Policy timeline'); return h ? h.parentElement : null; })()"
def tables(pg):
    return pg.evaluate(f"(() => {{ const s = {SEC}; return s ? Array.from(s.querySelectorAll('table')).map(t => Array.from(t.querySelectorAll('tr')).map(r => Array.from(r.children).map(c => c.textContent))) : null; }})()")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1400, "height": 1000})
    pg.on("console", lambda m: out["console_errors"].append(m.text[:300]) if m.type in ("error", "warning") else None)
    pg.on("pageerror", lambda e: out["pageerrors"].append(str(e)))
    pg.add_init_script("document.addEventListener('securitypolicyviolation', e => { (window.__csp = window.__csp || []).push(e.violatedDirective + ' ' + e.blockedURI); });")
    t0 = time.time(); pg.goto(f"http://127.0.0.1:{port}/index.html"); pg.wait_for_selector("svg circle", timeout=120000); out["load_s"] = round(time.time() - t0, 2)
    val = lambda lab: pg.locator(f"select[data-label='{lab}']").input_value()
    out["default_window"] = [val("Time window (ties and money)"), val("From"), val("To")]
    btn = pg.locator("button", has_text=re.compile("^(Show|Hide) policy timeline$"))
    out["button_present"] = btn.count()
    out["before_click_tables"] = tables(pg)
    out["before_click_controls"] = pg.evaluate(f"(() => {{ const s = {SEC}; return s ? s.querySelectorAll('input,select,[data-k=Segmented]').length : -1; }})()")
    inp = pg.locator("input[placeholder^='e.g. Ballard']")
    for q in ["Ballard Partners", "Binance"]:
        inp.fill(q); inp.press("Enter"); pg.wait_for_timeout(500)
    t1 = time.time(); btn.click(); pg.wait_for_timeout(300); out["click_s"] = round(time.time() - t1, 2)
    T = tables(pg)
    out["sel_summary"] = T[0] if T else None
    out["sel_rows_n"] = len(T[1]) if T and len(T) > 1 else 0
    out["sel_rows_sample"] = [r for r in (T[1] if T and len(T) > 1 else []) if r[2] != "Payment"][:12]
    out["sel_pay_sample"] = [r for r in (T[1] if T and len(T) > 1 else []) if r[2] == "Payment"][:4]
    out["highlighted"] = sum(1 for r in (T[1] if T and len(T) > 1 else []) if r[2] != "Payment" and r[7] not in ("—", ""))
    # window respected: 2025-01..2025-06
    ws = pg.locator("select[data-label='Time window (ties and money)']")
    opts = pg.evaluate("Array.from(document.querySelector(\"select[data-label='Time window (ties and money)']\").options).map(o=>o.value)")
    out["window_opts"] = opts
    if "custom" in opts: ws.select_option("custom"); pg.wait_for_timeout(200)
    pg.locator("select[data-label='From']").select_option("2025-01"); pg.wait_for_timeout(200)
    pg.locator("select[data-label='To']").select_option("2025-06"); pg.wait_for_timeout(500)
    T = tables(pg); rows = T[1] if T and len(T) > 1 else []
    ds = [r[0] for r in rows if r[2] != "Payment"]
    out["win_rows_n"] = len(rows); out["win_dates_minmax"] = [min(ds), max(ds)] if ds else None
    out["win_out_of_range"] = [d for d in ds if not ("2025-01" <= d[:7] <= "2025-06")][:5]
    out["win_summary"] = T[0] if T else None
    # type filter + favorable only
    sec = pg.locator("h3", has_text=re.compile("^Policy timeline$")).locator("xpath=..")
    sec.locator("[data-k=Segmented] button[data-v=E]").click(); pg.wait_for_timeout(300)
    T = tables(pg); rows = T[1] if T and len(T) > 1 else []
    out["exec_only_types"] = sorted(set(r[2].split(" · ")[0] for r in rows))
    sec.locator("input[data-label='Favorable only']").check(); pg.wait_for_timeout(300)
    T = tables(pg); rows = T[1] if T and len(T) > 1 else []
    out["fav_dirs"] = sorted(set(r[4] for r in rows if r[2] != "Payment"))
    sec.locator("[data-k=Segmented] button[data-v=all]").click(); sec.locator("input[data-label='Favorable only']").uncheck()
    pg.locator("select[data-label='From']").select_option("2009-01"); pg.wait_for_timeout(200)
    pg.locator("select[data-label='To']").select_option("2026-12"); pg.wait_for_timeout(500)
    T = tables(pg); out["long_summary"] = T[0] if T else None; out["long_rows_n"] = len(T[1]) if T and len(T) > 1 else 0
    # lag change
    sec.locator("input[data-k=Input]").fill("3"); pg.wait_for_timeout(400)
    T = tables(pg); out["lag3_summary"] = T[0] if T else None
    # nothing selected: all visible
    pg.locator("button", has_text=re.compile("^Clear")).first.click() if pg.locator("button", has_text=re.compile("^Clear")).count() else None
    pg.wait_for_timeout(600)
    T = tables(pg); out["auto_summary_n"] = len(T[0]) if T else 0; out["auto_summary_head"] = (T[0][:6] if T else None); out["auto_rows_n"] = len(T[1]) if T and len(T) > 1 else 0
    out["intro"] = pg.evaluate(f"(() => {{ const s = {SEC}; return s ? Array.from(s.querySelectorAll('[data-k=Text]')).map(t=>t.textContent.slice(0,300)) : null; }})()")
    out["links_sample"] = pg.evaluate(f"(() => {{ const s = {SEC}; return s ? Array.from(s.querySelectorAll('a')).slice(0,6).map(a=>a.href) : null; }})()")
    # cases: one entity at a time, full window, favorable named/curated/bill events with a payment in the prior 12 months
    sec.locator("input[data-k=Input]").fill("12"); pg.wait_for_timeout(200)
    sec.locator("input[data-label='Favorable only']").check(); pg.wait_for_timeout(200)
    cases = {}
    for q in CASES:
        pg.locator("button", has_text=re.compile("^Clear")).first.click() if pg.locator("button", has_text=re.compile("^Clear")).count() else None
        inp.fill(q); inp.press("Enter"); pg.wait_for_timeout(500)
        T = tables(pg)
        if not T: cases[q] = None; continue
        rows = T[1] if len(T) > 1 else []
        cases[q] = {"summary": T[0], "fav_named_paid": [r for r in rows if r[2] != "Payment" and not r[5].startswith("Industry") and r[7] not in ("—", "")][:8]}
    out["cases"] = cases
    out["last_case_links"] = pg.evaluate("(() => { const h = Array.from(document.querySelectorAll('h3')).find(h => h.textContent === 'Policy timeline'); if (!h) return null; return Array.from(h.parentElement.querySelectorAll('tr')).map(r => [r.children[0] ? r.children[0].textContent : '', Array.from(r.querySelectorAll('a')).map(a => a.href)]).filter(x => x[1].length).slice(0, 10); })()")
    sec.locator("input[data-label='Favorable only']").uncheck(); pg.wait_for_timeout(200)
    btn.click(); pg.wait_for_timeout(300); out["after_hide_tables"] = tables(pg)
    out["csp"] = pg.evaluate("window.__csp || []"); out["errs"] = pg.evaluate("window.__errs || []")
    if len(sys.argv) > 1: pg.screenshot(path=os.path.join(root, sys.argv[1]), full_page=False)
    b.close()
print(json.dumps(out, indent=1, ensure_ascii=False))
