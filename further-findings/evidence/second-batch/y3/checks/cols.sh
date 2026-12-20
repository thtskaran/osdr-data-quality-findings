#!/bin/bash
# usage: cols.sh file 'Header1|Header2|...'  : prints selected columns of a tab-separated ISA file (exact header match, quotes and CR stripped)
awk -F'\t' -v pat="$2" 'BEGIN{n=split(pat,p,"|")} {gsub(/\r/,"")} NR==1{for(i=1;i<=NF;i++){h=$i;gsub(/"/,"",h);for(j=1;j<=n;j++)if(h==p[j]&&!(j in c))c[j]=i}} {out="";for(j=1;j<=n;j++){v=(j in c)?$c[j]:"NA";gsub(/"/,"",v);out=out v " | "}print out}' "$1"
