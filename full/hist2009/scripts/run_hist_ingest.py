#!/usr/bin/env python3
"""Resumable per-year LDA ingest. One year per subprocess; a year is skipped when
its stats json exists. Outputs are append-only (new per-year files; never deletes)."""
import subprocess, sys, datetime, os
from pathlib import Path
S = Path(__file__).parent
OUT = S.parent / "derived"
years = [int(a) for a in sys.argv[1:]] or list(range(2009, 2023))
def now(): return datetime.datetime.now().astimezone().isoformat(timespec="seconds")
for kind, script, stat in (("ld203", "ingest_ld203_hist.py", "ld203_ingest_{y}_{y}.json"), ("ld2", "ingest_ld2_hist.py", "ld2_ingest_{y}_{y}.json")):
    for y in years:
        sp = OUT / stat.format(y=y)
        if sp.exists() and (kind != "ld2" or '"client_spend_key": "global_client_id"' in sp.read_text()):
            print(now(), "skip", kind, y, "already ingested", flush=True); continue
        print(now(), "start", kind, y, flush=True)
        r = subprocess.run([sys.executable, "-u", str(S / script), str(y)], stdout=open(S.parent / f"logs/ingest_{kind}_{y}.log", "a"), stderr=subprocess.STDOUT)
        print(now(), "end", kind, y, "rc", r.returncode, flush=True)
        if r.returncode != 0:
            sys.exit(r.returncode)
print(now(), "INGEST_ALL_DONE", flush=True)
