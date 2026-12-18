#!/bin/bash
# usage: fetch_isa.sh OSD_NUMBER ...   downloads the live ISA metadata zip and files list into external/verification/v6_identifiers/live/OSD-n/
UA="research-client/1.0 (research@example.org)"
B=<project>/external/verification/v6_identifiers/live
for n in "$@"; do
  d=$B/OSD-$n; mkdir -p $d
  [ -s $d/files.json ] || { curl -s -m 90 -A "$UA" "https://osdr.nasa.gov/osdr/data/osd/files/$n" -o $d/files.json; sleep 0.5; }
  fn=$(python3 -c "
import json,sys
d=json.load(open('$d/files.json'))
fl=list(d['studies'].values())[0]['study_files']
for f in fl:
    if f['file_name'].endswith('ISA.zip') or ('metadata' in f['file_name'] and f['file_name'].endswith('.zip')):
        print(f['file_name'],f['date_updated']); break
")
  name=${fn% *}; upd=${fn#* }
  echo "$n $name $upd $(date -u +%FT%TZ)" >> $B/fetch_log.txt
  [ -s $d/isa.zip ] || { curl -s -L -m 120 -A "$UA" "https://osdr.nasa.gov/geode-py/ws/studies/OSD-$n/download?source=datamanager&file=$name" -o $d/isa.zip; sleep 0.5; }
  (cd $d && rm -rf isa && mkdir isa && unzip -q -o isa.zip -d isa)
  echo "$n done: $(ls $d/isa | tr '\n' ' ')"
done
