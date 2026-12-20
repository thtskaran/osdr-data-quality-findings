#!/bin/bash
# usage: get.sh url outfile
sleep 0.4
curl -sS -m 180 -A "research-client/1.0" -o "$2" "$1"
