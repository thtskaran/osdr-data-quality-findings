#!/bin/bash
# md5 of ArrayExpress E-MTAB-3011 CEL files (from E-MTAB-3011.raw.1.zip) vs the CEL files NASA serves for OSD-44
cd <project>/external/verification/x3_samples_second_check/x44
for f in ae/unz/*.CEL; do b=$(basename $f); n=nasa/GLDS-44_microarray_$b; a=$(md5sum < $f | cut -c1-32); if [ -f $n ]; then m=$(md5sum < $n | cut -c1-32); else m=MISSING; fi; echo "$b size_ae=$(stat -c %s $f) size_nasa=$(stat -c %s $n 2>/dev/null) md5_ae=$a md5_nasa=$m $([ "$a" = "$m" ] && echo SAME || echo DIFF)"; done
