#!/bin/bash
cd .
C=first-report-retest/retest/checks
for s in b c2 c5; do python3 $C/$s.py > $C/out_$s.txt 2>&1; done
python3 $C/c3.py > $C/out_c3.txt 2>&1
