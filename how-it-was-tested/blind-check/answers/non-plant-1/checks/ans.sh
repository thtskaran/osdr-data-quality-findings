#!/bin/bash
# usage: ans.sh brief verdict rows side corrected tier conf evidence note  (appends CSV row)
F=blind-check/answers/non-plant-1/answers_NP1.csv
[ -f "$F" ] || echo 'brief_id,verdict,rows,which_side_wrong,corrected_values,tier,confidence,evidence,note' > "$F"
row=""
for a in "$@"; do e=${a//\"/\"\"}; row+="\"$e\","; done
echo "${row%,}" >> "$F"
