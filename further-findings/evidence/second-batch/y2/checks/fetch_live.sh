#!/bin/bash
# fetch live ISA zips + file lists for y2 studies; record time
cd downloads
UA="research-client/1.0"
for n in "$@"; do
 [ -f files_$n.json ] || { curl -s -A "$UA" -o files_$n.json https://osdr.nasa.gov/osdr/data/osd/files/$n; sleep 0.5; }
 mkdir -p isa_$n
 python3 - $n > isa_$n/info.txt <<P
import json,sys
n=sys.argv[1]
d=json.load(open('files_%s.json'%n))['studies']['OSD-%s'%n]['study_files']
for f in d:
    if 'ISA.zip' in f['file_name']: print(f['file_name'], f['date_updated'], f['date_created'])
P
 fn=$(cut -d' ' -f1 isa_$n/info.txt | head -1)
 curl -sL -A "$UA" -G -o isa_$n/isa.zip --data-urlencode "file=$fn" "https://osdr.nasa.gov/geode-py/ws/studies/OSD-$n/download?source=datamanager" -w "$n %{http_code} %{size_download}\n"
 (cd isa_$n; unzip -o -q isa.zip 2>&1|head -2)
 sleep 0.7
done
date -u
