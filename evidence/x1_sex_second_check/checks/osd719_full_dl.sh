#!/bin/bash
# full download (resumable) of one OSD-719 R1 fastq, then exact read count; usage: osd719_full_dl.sh <sample> <code>
s=$1; d=$2; X=<project>/external/verification/x1_sex_second_check/full719; f=$X/${d}_R1.fastq.gz
for t in $(seq 1 40); do
  curl -s -f -L -C - -A "research-client/1.0 (research@example.org)" -o $f "https://osdr.nasa.gov/geode-py/ws/studies/OSD-719/download?source=datamanager&file=GLDS-641_rna-seq_${d}_L001_R1_raw.fastq.gz" && gzip -t $f 2>/dev/null && break
  sleep 3
done
n=$(gzip -dc $f | awk 'END{print NR/4}')
echo -e "$s\t$d\t$(stat -c %s $f)\t$n" 
