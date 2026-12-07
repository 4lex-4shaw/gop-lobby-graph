#!/usr/bin/env python3
"""Add the policy timeline (button-gated) to a map page source.
usage: patch_timeline.py <src_page.tsx> <tl_pack_dir> <dst_page.tsx>
Pure exact-string replacements (rep asserts each anchor occurs exactly once)."""
import sys, json
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "v8"))
import pack_page, base64
try:
    import zopfli.gzip as _zg
    def _gzb64(raw): return base64.b64encode(_zg.compress(raw, numiterations=15)).decode()
except ImportError:
    _gzb64 = pack_page.gz_b64
def chunked(name, raw):
    b = _gzb64(raw); parts = [b[i:i + 80_000] for i in range(0, len(b), 80_000)] or [""]
    return "\n".join(f'const {name}{i} = "{x}";' for i, x in enumerate(parts)) + "\nconst " + name + " = " + " + ".join(f"{name}{i}" for i in range(len(parts))) + ";"
src, pdir, dst = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
t = src.read_text()
def rep(old, new, n=1):
    global t
    c = t.count(old)
    assert c == n, (c, old[:120])
    t = t.replace(old, new)
U = HERE / "ui"
packed = (pdir / "tl_pack.txt").read_bytes()
meth = json.loads((pdir / "tl_method.json").read_text())
method_js = "const TL_METHOD: string[] = " + json.dumps(meth, ensure_ascii=False) + ";\n"
anchor = 'gunzipStr(LEVZ).split("\\n").forEach((s: string) => { const k = s.indexOf("|"); if (k > 0) LEVM.set(parseInt(s.slice(0, k), 36), s.slice(k + 1)); });'
rep(anchor, anchor + "\n" + chunked("TLZ", packed) + "\n" + (U / "top.tsx").read_text() + method_js)
st = 'const [firmMode, setFirmMode] = useState<boolean>(true);'
rep(st, st + "\n" + (U / "state.tsx").read_text().rstrip("\n"))
sm = '  const scrollMap = () => {'
rep(sm, (U / "app.tsx").read_text() + sm)
rep('{ label: "Influence map", id: "map" }, ', '{ label: "Influence map", id: "map" }, { label: "Policy timeline", id: "timeline" }, ')
mh = '      <Section heading="How the map is laid out and dated" id="method">'
rep(mh, (U / "section.tsx").read_text() + mh)
dst.write_text(t)
print(dst, len(t.encode()), "bytes; TLZ b64", len(_gzb64(packed)))
