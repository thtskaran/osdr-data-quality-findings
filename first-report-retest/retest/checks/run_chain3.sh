#!/bin/bash
cd .
C=first-report-retest/retest/checks
# NASA's Rmd: keep genes with rowSums(counts)>10; DESeq2 results() default alpha 0.1 (used for independent filtering). Fixed in advance.
python3 $C/a34_de_v2.py 244 10 0.1 > $C/out_a3_de_v2.txt 2>&1
python3 $C/a34_de_v2.py 515 10 0.1 > $C/out_a4_de_v2.txt 2>&1
