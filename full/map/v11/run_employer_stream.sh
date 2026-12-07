#!/bin/bash
# FEC bulk indiv (itcont) employer match for map firms; resumable via .done sidecars
cd "$(dirname "$0")"
B=../../money_all/raw/fec_bulk
for yy in "$@"; do
  [ -f evidence/fec_employer_$yy.done ] && continue
  unzip -p $B/indiv$yy.zip itcont.txt | LC_ALL=C grep -i -F -f evidence/prefilter_tokens.txt | python3 fec_employer_filter.py $yy evidence/fec_employer_$yy.csv.gz > logs/employer_$yy.json && touch evidence/fec_employer_$yy.done
done
