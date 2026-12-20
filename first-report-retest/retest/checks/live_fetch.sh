#!/bin/bash
# Fetch live file lists (all studies in the report) and live ISA zips. <=3 req/s.
R=.
O=$R/downloads
mkdir -p $O/files $O/isa $O/meta
for n in $(cat $R/first-report-retest/retest/checks/studies_named.txt); do
  [ -s $O/files/$n.json ] || { curl -s -m 60 -A research-client/1.0 -H "From: <contact address omitted>" "https://osdr.nasa.gov/osdr/data/osd/files/$n" -o $O/files/$n.json; sleep 0.35; }
  [ -s $O/isa/OSD-$n.zip ] || { curl -sL -m 120 -A research-client/1.0 -H "From: <contact address omitted>" "https://osdr.nasa.gov/geode-py/ws/studies/OSD-$n/download?source=datamanager&file=OSD-${n}_metadata_OSD-${n}-ISA.zip" -o $O/isa/OSD-$n.zip; sleep 0.35; }
done
date -u > $O/DONE
