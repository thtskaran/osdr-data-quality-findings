#!/bin/bash
# usage: scan_parallel.sh <queue.tsv> <P>   (queue columns: label, species, nreads, bytes, url1[, url2])
Q=$1; P=${2:-4}
CK="<project>/research_notes/NASA record verification/x1_sex_second_check/checks"
M=<project>/external/verification/x1_sex_second_check/markers
export CK M
cat "$Q" | xargs -P $P -d '\n' -I{} bash -c 'IFS=$'"'"'\t'"'"' read -r label sp n b u1 u2 <<< "{}"; "$CK/scan_remote.sh" "$label" "$M/markers_$sp.json" $n $b $u1 $u2'
