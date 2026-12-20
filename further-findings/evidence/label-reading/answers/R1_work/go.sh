#!/bin/bash
R=.
T="$R/label_reading"
cd $R
s=$1; shift
echo "=== $s"; tail -n +2 "$T/tables/$s.txt" | grep -v "^samples\|^plant\|^assay\|^organism"; python3 "$T/answers/R1_work/show.py" $s "$@" 2>&1 | tail -n +2
