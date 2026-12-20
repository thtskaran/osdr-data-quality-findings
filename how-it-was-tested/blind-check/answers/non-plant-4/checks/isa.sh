#!/bin/bash
# usage: isa.sh OSD s|a|all regex [regex..]  prints columns whose header matches (case-insens); 'Sample Name' always; Term/Unit cols skipped unless matched
cd .
osd=$1; k=$2; shift 2
pat=$(IFS='|'; echo "$*"); pat=${pat:-.}
for f in data/OSD-$osd/OSD-${osd}_metadata_*-ISA/${k}_*.txt; do
echo "## $(basename "$f")"
awk -F'\t' -v pat="$pat" 'BEGIN{IGNORECASE=1} NR==1{for(i=1;i<=NF;i++){h=$i;gsub(/"/,"",h); if(h=="Sample Name"||(h!~/^(Term Source REF|Term Accession Number)$/ && h~pat)){keep[i]=1}} } {o="";for(i=1;i<=NF;i++) if(keep[i]){v=$i;gsub(/"/,"",v);o=o v "|"} print o}' "$f"
done
