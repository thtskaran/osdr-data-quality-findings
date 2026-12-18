#!/bin/bash
# random60 (seed 20261218) then all tables, 3 workers each
cd <project>
V="research_notes/NASA record verification/v7_metadata_values"
for w in 0 1 2; do scripts/pyrun.sh "$V/checks/i1_sign_check.py" "$V/checks/i1_out/random60_w$w.csv" $w 3 random60 20261218 > "$V/checks/i1_out/random60_w$w.log" 2>&1 & done
wait
for w in 0 1 2; do scripts/pyrun.sh "$V/checks/i1_sign_check.py" "$V/checks/i1_out/all_w$w.csv" $w 3 all > "$V/checks/i1_out/all_w$w.log" 2>&1 & done
wait
echo done > "$V/checks/i1_out/DONE"
