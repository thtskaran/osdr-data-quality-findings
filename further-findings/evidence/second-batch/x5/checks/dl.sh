#!/bin/bash
# usage: dl.sh OSD file out
curl -s -L -A "research-client/1.0" -o "$3" "https://osdr.nasa.gov/geode-py/ws/studies/OSD-$1/download?source=datamanager&file=$(python3 -c 'import sys,urllib.parse;print(urllib.parse.quote_plus(sys.argv[1]))' "$2" 2>/dev/null || echo "$2")"
