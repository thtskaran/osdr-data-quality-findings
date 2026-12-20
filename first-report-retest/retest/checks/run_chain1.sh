#!/bin/bash
cd .
C=first-report-retest/retest/checks
for s in c1 a7 a9 a10; do python3 $C/$s.py > $C/out_$s.txt 2>&1; done
