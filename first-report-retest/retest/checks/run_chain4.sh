#!/bin/bash
cd .
C=first-report-retest/retest/checks
python3 $C/d.py > $C/out_d.txt 2>&1
