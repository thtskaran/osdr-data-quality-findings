#!/bin/bash
# usage: fetch_live.sh <osd numbers...>; fetches live meta JSON and file list (skips existing). Generic client name.
E=<project>/external/verification/x4_fields_second_check
UA="research-client research@example.org"
for n in "$@"; do
  [ -s $E/meta/$n.json ] || curl -s -m 120 -A "$UA" "https://osdr.nasa.gov/osdr/data/osd/meta/$n" -o $E/meta/$n.json
  [ -s $E/files/$n.json ] || curl -s -m 180 -A "$UA" "https://osdr.nasa.gov/osdr/data/osd/files/$n" -o $E/files/$n.json
  [ -s $E/meta/$n.json ] || rm -f $E/meta/$n.json
  [ -s $E/files/$n.json ] || rm -f $E/files/$n.json
  echo "$n $(date -u +%FT%TZ) meta=$(stat -c%s $E/meta/$n.json 2>/dev/null) files=$(stat -c%s $E/files/$n.json 2>/dev/null)" >> $E/fetch_log.txt
  sleep 0.5
done
