#!/bin/bash
# exact read count of an OSD-719 R1 fastq (streamed, nothing stored): usage osd719_readcount.sh <sample> <file-code>
s=$1; d=$2
n=$(curl -s -f -L --retry 5 -A "research-client/1.0 (research@example.org)" "https://osdr.nasa.gov/geode-py/ws/studies/OSD-719/download?source=datamanager&file=GLDS-641_rna-seq_${d}_L001_R1_raw.fastq.gz" | gzip -dc | awk 'END{print NR/4}')
echo -e "$s\t$d\t$n"
