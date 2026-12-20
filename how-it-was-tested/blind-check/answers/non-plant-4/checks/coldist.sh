#!/bin/bash
# usage: coldist.sh OSD s|a regex  -> for each column (and its following Unit col) whose header matches regex, distinct value counts (top 12)
cd .
f=$(ls data/OSD-$1/*ISA/$2_*.txt | head -1)
awk -F'\t' -v pat="$3" 'BEGIN{IGNORECASE=1} NR==1{for(i=1;i<=NF;i++){h=$i;gsub(/"/,"",h);H[i]=h; if(h~pat){c[i]=1; if($(i+1)~/Unit/) c[i+1]=1}} nf=NF;next} {for(i in c){v=$i;gsub(/"/,"",v);k=i"|"H[i]"|"v;cnt[k]++}} END{for(k in cnt) print cnt[k]"\t"k}' "$f" | sort -t'|' -k1,1 -k3 | awk -F'\t' '{print}' | sort -k2 | head -${4:-40}
