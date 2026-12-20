#!/bin/bash
cd .
C=first-report-retest/retest/checks
python3 $C/e.py > $C/out_e.txt 2>&1
