#!/bin/bash
# partial download (first 30 MB) of read-1 FASTQ for each sample in e_samples2.tsv, 2 parallel streams
R=<project>
E=$R/external/verification/x4_fields_second_check/nnt/fq
one(){ osd="$1"; sample="$2"; url="$3"; f=$E/$osd.$sample.fastq.gz.part
  [ -s "$f" ] || curl -sL -m 900 -A "research-client research@example.org" -r 0-29999999 "$url" -o "$f"
  echo "$osd $sample $(stat -c%s "$f")" >> $E/../download_log.txt; }
export -f one; export E
tail -n +2 "$R/research_notes/NASA record verification/x4_fields_second_check/checks/e_samples2.tsv" | awk -F'\t' '{print $1"\t"$2"\t"$5}' | xargs -P2 -d '\n' -I{} bash -c 'IFS=$'"'"'\t'"'"' read a b c <<< "{}"; one "$a" "$b" "$c"'
