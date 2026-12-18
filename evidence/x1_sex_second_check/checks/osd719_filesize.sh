#!/bin/bash
# Compressed size of each OSD-719 R1 fastq (HEAD request) and bytes/read in the first 10 MB (from cached partial) -> estimated reads
ROOT=<project>; X=$ROOT/external/verification/x1_sex_second_check
for p in 10:D32_S9 11:D36_S10 12:D48_S6 15:D42_S2 16:D56_S3 17:D60_S4 18:D29_S11 19:D33_S7 20:D45_S8 22:D57_S12 23:D65_S5 24:D73_S1; do
  s=${p%%:*}; d=${p##*:}
  sz=$(curl -s -L -r 0-0 -D - -o /dev/null -A "research-client/1.0 (research@example.org)" "https://osdr.nasa.gov/geode-py/ws/studies/OSD-719/download?source=datamanager&file=GLDS-641_rna-seq_${d}_L001_R1_raw.fastq.gz" | tr -d '\r' | grep -i "^content-range" | tail -1 | sed "s#.*/##")
  f=$X/raw_cache/719_s${s}_0.gz
  nr=$(zcat $f 2>/dev/null | awk 'END{print int(NR/4)}')
  echo -e "$s\t$d\t$sz\t$nr\t$(awk -v z=$sz -v n=$nr 'BEGIN{printf "%.0f", z/(10000001/n)}')"
done
