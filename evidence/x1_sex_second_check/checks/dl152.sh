#!/bin/bash
# download the 50 raw Agilent Feature Extraction files (original deposit, GSE8917) for OSD-152, 6 in parallel, resumable
cd <project>/external/verification/x1_sex_second_check/raw152
dl() { i=$1; f=GSM$i.txt.gz
  for t in 1 2 3 4 5 6; do
    if [ -s $f ] && gzip -t $f 2>/dev/null; then return; fi
    curl -s -f -C - -A "research-client/1.0 (research@example.org)" -o $f https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM${i:0:3}nnn/GSM$i/suppl/$f
    sleep 2
  done; }
export -f dl
seq 225984 226033 | xargs -P 6 -I{} bash -c 'dl {}'
