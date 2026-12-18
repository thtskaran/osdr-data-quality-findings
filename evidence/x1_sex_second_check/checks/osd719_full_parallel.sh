#!/bin/bash
# Exact read count of one OSD-719 R1 fastq: download in 16 parallel byte ranges (each retried), concatenate, count. usage: osd719_full_parallel.sh <sample> <code> <totalbytes>
s=$1; d=$2; sz=$3; X=<project>/external/verification/x1_sex_second_check/full719; N=16
url="https://osdr.nasa.gov/geode-py/ws/studies/OSD-719/download?source=datamanager&file=GLDS-641_rna-seq_${d}_L001_R1_raw.fastq.gz"
seg=$(( (sz + N - 1) / N ))
fetch() { i=$1; a=$((i*seg)); b=$(( (i+1)*seg - 1 )); [ $b -ge $sz ] && b=$((sz-1)); want=$((b-a+1)); f=$X/${d}_seg$i
  for t in $(seq 1 30); do have=$( [ -f $f ] && stat -c %s $f || echo 0 ); [ $have -ge $want ] && return
    curl -s -f -L -A "research-client/1.0 (research@example.org)" -r $((a+have))-$b "$url" >> $f; sleep 2; done; }
export -f fetch; export seg sz X d url N
seq 0 $((N-1)) | xargs -P $N -I{} bash -c 'fetch {}'
cat $(for i in $(seq 0 $((N-1))); do echo $X/${d}_seg$i; done) > $X/${d}.fastq.gz
n=$(gzip -dc $X/${d}.fastq.gz | awk 'END{print NR/4}')
echo -e "$s\t$d\t$sz\t$(stat -c %s $X/${d}.fastq.gz)\t$n"
rm -f $X/${d}_seg*
