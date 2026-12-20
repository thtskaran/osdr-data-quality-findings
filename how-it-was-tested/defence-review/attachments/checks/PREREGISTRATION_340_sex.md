# OSD-340 sex-from-reads test (written before any read was counted)

Question: for runs that NASA's assay table and the archive (ENA) assign to animals of different sex, whose sex do the reads show?
Method: exome reads (R2 file, 75 bp; the _1 file is a 7 bp barcode file) of the first ~30 MB of each run's _2.fastq.gz.
Marker set (chosen before looking): mouse Y-linked genes Uty, Kdm5d, Ddx3y, Eif2s3y, Zfy1, Zfy2, Sry, Usp9y (Ensembl cDNA, all transcripts).
Specificity: all 25-mers shared with the X paralogs Kdm6a, Ddx3x, Kdm5c, Eif2s3x, Zfx are removed from the Y set.
Statistic: reads with at least one Y-specific 25-mer (either strand), per million reads.
Runs tested (8): archive says male, NASA says female: SRR7749713, 7749714, 7749727, 7749729;
                 archive says female, NASA says male: SRR7749710, 7749719, 7749722, 7749724.
Controls (6): female by both sides: SRR7749743, 7749706, 7749707; male by both sides: SRR7749715, 7749716, 7749705.
Decision rule: the method is usable only if the lowest male control rate is at least 5 times the highest female control rate.
If usable: a test run is called male if its rate is above the geometric midpoint of the two control groups, female if below.
Claim is supported for a run if the call equals the archive's sex.
If the controls do not separate: report CANNOT TEST.
