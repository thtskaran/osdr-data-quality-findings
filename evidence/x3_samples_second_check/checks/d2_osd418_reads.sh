#!/bin/bash
# compares first 100k reads of four NASA files (partial download of first 6 MB each, in external/verification/x3_samples_second_check/x418)
cd <project>/external/verification/x3_samples_second_check/x418
for f in *.part.gz; do echo -n "$f  "; zcat $f 2>/dev/null | head -400000 | md5sum | cut -c1-32; done
