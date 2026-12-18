#!/bin/bash
# usage: [BL=blacklist.txt] scan_remote.sh <label> <markers.json> <nreads> <bytes> <url> [url2...]   (any cwd)
# Downloads the first <bytes> bytes of each url (HTTP range; cached in raw_cache; retried; must be gzip), then counts reads with marker k-mers.
ROOT=<project>
CK=$ROOT/research_notes/NASA\ record\ verification/x1_sex_second_check/checks
D=$ROOT/external/verification/x1_sex_second_check/raw_cache; mkdir -p $D
label=$1; mk=$2; n=$3; b=$4; shift 4
files=(); i=0
for u in "$@"; do
  f=$D/${label}_$i.gz; i=$((i+1))
  for try in $(seq 1 25); do
    if [ -s $f ] && [ "$(head -c2 $f | od -An -tx1 | tr -d " \n")" = "1f8b" ]; then break; fi
    have=$( [ -f $f.part ] && stat -c %s $f.part || echo 0 )
    if [ $have -gt $b ]; then mv $f.part $f; continue; fi
    # resumable range download: append the missing tail of the requested range
    if curl -s -f -L -A "research-client/1.0 (research@example.org)" -r $have-$b "$u" >> $f.part; then mv $f.part $f; fi
    sleep $((try < 6 ? try*3 : 15))
  done
  files+=($f); sleep 1
done
blopt=""; [ -n "$BL" ] && blopt="--bl=$BL"
res=$($ROOT/scripts/pyrun.sh "$CK/kmer_scan.py" $mk $n $blopt "${files[@]}" 2>/dev/null)
echo -e "$label\t$res"
