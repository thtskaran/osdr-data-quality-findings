#!/bin/bash
# usage: fetch_isa.sh <osd numbers...>: download the live ISA zip named in the live file list and unzip it
E=<project>/external/verification/x4_fields_second_check
UA="research-client research@example.org"
for n in "$@"; do
  fn=$(python3 - <<PY
import json
d=json.load(open("$E/files/$n.json"))
for f in d['studies']['OSD-$n']['study_files']:
    if f['category']=='Study Metadata Files' and f['file_name'].endswith('.zip'):
        print(f['file_name'], f['date_updated']); break
PY
)
  name=${fn% *}; upd=${fn#* }
  mkdir -p $E/isa/$n
  [ -s $E/isa/$n/$name ] || curl -sL -m 300 -A "$UA" -G "https://osdr.nasa.gov/geode-py/ws/studies/OSD-$n/download" --data-urlencode "source=datamanager" --data-urlencode "file=$name" -o $E/isa/$n/$name
  (cd $E/isa/$n && unzip -o -q $name)
  echo "$n $name date_updated=$upd fetched=$(date -u +%FT%TZ)" >> $E/isa_log.txt
  sleep 0.5
done
