#!/bin/bash
# Rebuild the policy-timeline data against a map graph and patch it into that map's page.
# usage: build_v13.sh <graph_out_dir> <src_page.tsx> <work_dir> <dst_page.tsx> <pack args: min_lines broad_n broad_min tl_L tl_E tl_P profmin>
set -euo pipefail
cd "$(dirname "$0")"
G=$1; SRC=$2; W=$3; DST=$4; shift 4
mkdir -p "$W"
python3 make_ids.py "$G" ../v11/out/ids.json "$W/ids.json"
python3 build_events.py "$G/rows.txt" "$W/ids.json" "$W" > "$W/build.log" 2>&1
python3 money_nodes.py "$G" "$SRC" > "$W/money_nodes.json"
MONEY="$W/money_nodes.json" PROFMIN=$7 ROWS="$G/rows.txt" BROADN=$2 BROADMIN=$3 TL_L=$4 TL_E=$5 TL_P=$6 python3 pack.py "$W" $1 > /dev/null
python3 make_method.py "$W" > /dev/null
zvenv/bin/python repack_blobs.py "$SRC" "$W/src_repacked.tsx"
zvenv/bin/python patch_timeline.py "$W/src_repacked.tsx" "$W" "$DST"
