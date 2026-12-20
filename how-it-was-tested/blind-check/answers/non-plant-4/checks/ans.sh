#!/bin/bash
# usage: ans.sh brief verdict rows side corrected tier conf evidence note
F=blind-check/answers/non-plant-4/answers_NP4.csv
[ -f $F ] || echo 'brief_id,verdict,rows,which_side_wrong,corrected_values,tier,confidence,evidence,note' > $F
out=""
for a in "$@"; do a=${a//\"/\"\"}; out="$out\"$a\","; done
echo "${out%,}" >> $F
