#!/bin/bash
cd <project>
R="research_notes/NASA record verification/v8_crew_file_video_qpcr"; E=external/verification/v8_crew_file_video_qpcr
scripts/pyrun.sh "$R/checks/e0_m6a_to_tsv.py" $E/m6a_x $E/m6a_tsv 5,6,7,8,2 > "$R/checks/e0b_m6a_to_tsv.out" 2>&1
scripts/pyrun.sh "$R/checks/e1_m6a_sign.py" I4-FP1,I4-FP2,I4-LP1,I4-RP1,I4-RP2,I4-RP4,I4-RP5,I4-RP6 > "$R/checks/e1_m6a_sign.out" 2>&1
