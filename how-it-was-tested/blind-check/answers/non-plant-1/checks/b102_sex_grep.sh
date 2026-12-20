#!/bin/bash
# B102 sex-by-reads, shell version. Panel fixed before running: Xist (female); Ddx3y, Eif2s3y, Kdm5d (male); refs Rps4x, Actb.
# 25-mers (both strands) from Ensembl canonical cDNA, k-mers shared between genes removed; first 400,000 reads; a read counts once per gene.
# Call: MALE if Y reads >= 10 and Xist < Y; FEMALE if Xist >= 10 and Y <= 2; else UNCLEAR.
D=downloads
cd $D
printf "run\treads\tXist\tDdx3y\tEif2s3y\tKdm5d\tRps4x\tActb\tY_sum\tcall\n"
for r in "$@"; do
  zcat $r.fastq.gz | awk 'NR%4==2' | head -400000 > reads_$r.txt
  n=$(wc -l < reads_$r.txt)
  for g in Xist Ddx3y Eif2s3y Kdm5d Rps4x Actb; do c[$g]=$(grep -c -F -f kk_$g.txt reads_$r.txt); done
  y=$(( ${c[Ddx3y]} + ${c[Eif2s3y]} + ${c[Kdm5d]} )); x=${c[Xist]}
  call=UNCLEAR; if [ $y -ge 10 ] && [ $x -lt $y ]; then call=MALE; elif [ $x -ge 10 ] && [ $y -le 2 ]; then call=FEMALE; fi
  printf "%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n" $r $n $x ${c[Ddx3y]} ${c[Eif2s3y]} ${c[Kdm5d]} ${c[Rps4x]} ${c[Actb]} $y $call
done
