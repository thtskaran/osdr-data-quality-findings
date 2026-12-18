#!/bin/bash
cd <project>
C="research_notes/NASA record verification/x1_sex_second_check/checks"
M=external/verification/x1_sex_second_check/markers/markers_mouse.json
for p in 15:D42_S2 19:D33_S7 10:D32_S9 22:D57_S12 16:D56_S3 20:D45_S8 17:D60_S4 18:D29_S11 11:D36_S10 12:D48_S6 23:D65_S5 24:D73_S1; do
 s=${p%%:*}; d=${p##*:}
 "$C/scan_remote.sh" "719_s$s" $M 250000 10000000 "https://osdr.nasa.gov/geode-py/ws/studies/OSD-719/download?source=datamanager&file=GLDS-641_rna-seq_${d}_L001_R1_raw.fastq.gz"
done
