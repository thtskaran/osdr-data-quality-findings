#!/bin/bash
# usage: cols.sh file rowregex colregex   (tab-separated ISA file; prints matching columns of matching rows, header first)
awk -F'\t' -v rr="$2" -v cr="$3" 'NR==1{for(i=1;i<=NF;i++){g=$i;gsub(/"/,"",g);if(g~cr)k[++n]=i}; for(j=1;j<=n;j++){g=$k[j];gsub(/"/,"",g);printf "%s%s",g,(j<n?"\t":"\n")}; next} $0~rr{for(j=1;j<=n;j++){g=$k[j];gsub(/"/,"",g);printf "%s%s",g,(j<n?"\t":"\n")}}' "$1"
