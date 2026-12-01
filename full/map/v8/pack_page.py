#!/usr/bin/env python3
"""Replace gzip+base64 packs in the canvas Page source with artifacts from a
map version directory. Leaves the fflate unpacker and UI alone."""
from __future__ import annotations

import base64
import gzip
import re
import sys
from pathlib import Path

CHUNK = 80_000  # raw b64 chars per const


def gz_b64(data: bytes) -> str:
    return base64.b64encode(gzip.compress(data, compresslevel=9)).decode("ascii")


def chunked_consts(name: str, raw: bytes) -> str:
    b64 = gz_b64(raw)
    parts = [b64[i:i + CHUNK] for i in range(0, len(b64), CHUNK)] or [""]
    lines = [f'const {name}{i} = "{p}";' for i, p in enumerate(parts)]
    join = " + ".join(f"{name}{i}" for i in range(len(parts)))
    lines.append(f"const {name} = {join};")
    return "\n".join(lines)


def pack(src_page: Path, graph_dir: Path, dest: Path, coverage_old: str | None = None, coverage_new: str | None = None) -> dict:
    text = src_page.read_text()
    rows = (graph_dir / "rows.txt").read_bytes()
    if not rows.endswith(b"\n"):
        rows += b"\n"
    es = (graph_dir / "es.txt").read_bytes().strip()
    ixe = (graph_dir / "ixe.txt").read_bytes().strip()
    dt = (graph_dir / "dt.txt").read_bytes().strip()
    lay = (graph_dir / "lay.txt").read_bytes().strip()
    block = "\n\n".join([
        chunked_consts("RSZ", rows),
        chunked_consts("ESZ", es),
        chunked_consts("IXEZ", ixe),
        chunked_consts("DTZ", dt),
        chunked_consts("LAYZ", lay),
    ])
    # replace from first const RSZ0 / RSZ through const LAYZ = ...;
    m = re.search(r"const RSZ0? = ", text)
    if not m:
        raise SystemExit("no RSZ pack in template")
    start = m.start()
    m2 = re.search(r"const LAYZ = [^;]+;", text)
    if not m2:
        raise SystemExit("no LAYZ join in template")
    end = m2.end()
    text = text[:start] + block + text[end:]
    if coverage_old and coverage_new and coverage_old in text:
        text = text.replace(coverage_old, coverage_new, 1)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text)
    return dict(bytes=dest.stat().st_size, dest=str(dest), rows=len(rows), es=len(es), ixe=len(ixe), dt=len(dt))


if __name__ == "__main__":
    src = Path(sys.argv[1] if len(sys.argv) > 1 else "/workspace/mapbuild/v5/v5.tsx")
    graph = Path(sys.argv[2] if len(sys.argv) > 2 else "/workspace/gop-lobby-graph/full/map/v8")
    dest = Path(sys.argv[3] if len(sys.argv) > 3 else "/workspace/mapbuild/v8/page.tsx")
    old = (
        "LD-1/LD-2/LD-203 filings from 2009 onward and individual contributions (itcont) from 2010–2022 are still being collected and are not on this revision."
    )
    new = (
        "Individual contributions (itcont) from 2010–2022 are now wired as typ 0/3/23 for map lobbyists (456 people; $7K cap; employer/occupation match, ambiguous names dropped). LD-1/LD-2/LD-203 filings from 2009 onward are still being collected for dated rosters and firm→client income before 2023."
    )
    info = pack(src, graph, dest, old, new)
    print(info)
