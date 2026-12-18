#!/bin/bash
# compare live-service ISA sample tables (fetched 2026-12-18) with the local copy (downloaded 2026-12-17)
cd <project>
for d in external/verification/v6_identifiers/live/OSD-*/; do
  n=$(basename $d | sed 's/OSD-//')
  live=$(ls $d/isa/s_*.txt 2>/dev/null | head -1); loc=$(ls data/OSD-$n/*/s_*.txt 2>/dev/null | head -1)
  if [ -z "$live" ] || [ -z "$loc" ]; then echo "OSD-$n: missing file (live='$live' local='$loc')"; continue; fi
  if cmp -s "$live" "$loc"; then r=identical; else r=DIFFERENT; fi
  upd=$(grep "^$n " external/verification/v6_identifiers/live/fetch_log.txt | tail -1 | awk '{print $3" fetched "$4}')
  echo "OSD-$n s_ table live-vs-local: $r  (ISA zip date_updated/fetch: $upd)"
done
