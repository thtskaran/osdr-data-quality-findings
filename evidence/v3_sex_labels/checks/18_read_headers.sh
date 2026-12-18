#!/bin/bash
# Step 18: first read header (instrument:run:flowcell:lane, index) of R1 for every sample in a study, via 150 kB HTTP range.
# usage: 18_read_headers.sh OSD-240 GLDS-240 > out.tsv   (uses read1_path column of the runsheet)
S=$1; RS=$(ls data/$S/*runsheet*.csv | head -1)
python3 - "$RS" <<'PY' > <scratch>/urls_$S.txt
import csv,sys
for r in csv.DictReader(open(sys.argv[1])): print(r['Sample Name'],r['read1_path'],sep='\t')
PY
while IFS=$'\t' read -r name url; do
  h=$(curl -sL -A "research-client/1.0 (research@example.org)" -r 0-150000 "$url" | zcat 2>/dev/null | head -1)
  echo -e "$S\t$name\t$h"; sleep 0.5
done < <scratch>/urls_$S.txt
