#!/bin/bash
set -euo pipefail
DEST=/workspace/gop-lobby-graph/full/money_all/raw/fec_bulk
LOG=/workspace/gop-lobby-graph/full/hist2009/logs/download_indiv.log
mkdir -p "$DEST" "$(dirname "$LOG")"
echo "START $(date -Iseconds)" >> "$LOG"
for y in 10 12 14 16 18 20 22; do
  url="https://www.fec.gov/files/bulk-downloads/20${y}/indiv${y}.zip"
  out="$DEST/indiv${y}.zip"
  echo "BEGIN indiv${y} $(date -Iseconds)" >> "$LOG"
  # resume, follow redirects, retry
  curl -L --retry 8 --retry-all-errors --retry-delay 5 -C - --fail \
    -o "$out" "$url" >> "$LOG" 2>&1
  sz=$(stat -c%s "$out" 2>/dev/null || echo 0)
  echo "DONE indiv${y} bytes=$sz $(date -Iseconds)" >> "$LOG"
done
echo "ALL_DONE $(date -Iseconds)" >> "$LOG"
