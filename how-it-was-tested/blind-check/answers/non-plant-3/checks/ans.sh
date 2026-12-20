#!/bin/bash
# usage: ans.sh brief verdict rows side corrected tier conf evidence note  -> appends CSV row
F=blind-check/answers/non-plant-3/answers_NP3.csv
[ -f $F ] || echo "brief_id,verdict,rows,which_side_wrong,corrected_values,tier,confidence,evidence,note" > $F
out=""
for a in "$@"; do q=${a//\"/\"\"}; out="$out\"$q\","; done
echo "${out%,}" >> $F
