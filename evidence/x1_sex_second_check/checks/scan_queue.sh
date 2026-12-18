#!/bin/bash
# usage: scan_queue.sh <queue.tsv>   columns: label, markers(mouse|human), nreads, bytes, url1[, url2]
cd <project>
C="research_notes/NASA record verification/x1_sex_second_check/checks"
while IFS=$'\t' read -r label sp n b u1 u2; do
  [ -z "$label" ] && continue
  M=external/verification/x1_sex_second_check/markers/markers_$sp.json
  "$C/scan_remote.sh" "$label" $M $n $b $u1 $u2
done < "$1"
