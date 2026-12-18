#!/bin/bash
# usage: paper_fetch.sh <doi-or-pmid> <outname>  -> external/.../papers/<outname>.xml (PMC full text via NCBI efetch)
P=<project>/external/verification/x1_sex_second_check/papers; UA="research-client/1.0 (research@example.org)"
q="$1"
pmcid=$(curl -s -A "$UA" "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=$q&format=json&resultType=lite" | python3 -c "import json,sys; r=json.load(sys.stdin)['resultList']['result']; print(r[0].get('pmcid','') if r else '')")
echo "$1 -> $pmcid"
[ -n "$pmcid" ] && curl -s -A "$UA" "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=${pmcid#PMC}&rettype=xml" -o $P/$2.xml && ls -la $P/$2.xml | awk '{print $5}'
