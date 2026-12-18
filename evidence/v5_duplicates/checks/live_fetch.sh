#!/bin/bash
# usage: live_fetch.sh N ...  : fetch live metadata + file list into external/verification/v5_duplicates/live/OSD-N/ and log time
UA="research-client/1.0 (research@example.org)"
B=<project>/external/verification/v5_duplicates/live
for n in "$@"; do
  d=$B/OSD-$n; mkdir -p $d
  [ -s $d/files.json ] || { curl -s -m 90 -A "$UA" "https://osdr.nasa.gov/osdr/data/osd/files/$n" -o $d/files.json; sleep 0.7; }
  [ -s $d/meta.json ] || { curl -s -m 120 -A "$UA" "https://osdr.nasa.gov/osdr/data/osd/meta/$n" -o $d/meta.json; sleep 0.7; }
  echo "$n fetched $(date -u +%FT%TZ) files=$(wc -c <$d/files.json) meta=$(wc -c <$d/meta.json)" | tee -a $B/fetch_log.txt
done
