#!/bin/bash
# fetch live ISA zip for each OSD number and diff s_/a_ files with local copy
cd downloads
UA="research-client/1.0"
for n in "$@"; do
  mkdir -p $n; 
  curl -s -A "$UA" "https://osdr.nasa.gov/osdr/data/osd/files/$n" -o $n/files.json
  name=$(grep -o '"file_name": *"[^"]*ISA\.zip"' $n/files.json | head -1 | sed 's/.*: *"//;s/"//')
  [ -z "$name" ] && { echo "$n: no ISA zip in file list"; continue; }
  curl -s -L -A "$UA" "https://osdr.nasa.gov/geode-py/ws/studies/OSD-$n/download?source=datamanager&file=$name" -o $n/isa.zip
  (cd $n && rm -rf isa && mkdir isa && unzip -q -o isa.zip -d isa 2>&1 | head -2)
  for f in $n/isa/s_*.txt $n/isa/a_*.txt $n/isa/i_*.txt; do
    b=$(basename "$f"); l=$(ls data/OSD-$n/*ISA/"$b" 2>/dev/null | head -1)
    if [ -z "$l" ]; then echo "$n $b: not in local"; elif cmp -s "$f" "$l"; then echo "$n $b: identical to local"; else echo "$n $b: DIFFERS from local"; fi
  done
  sleep 0.4
done
