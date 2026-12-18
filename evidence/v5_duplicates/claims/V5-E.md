# V5-E: no other undeclared duplication was found

## Verdict
NOT CONFIRMED. Other duplicated samples were found, several undeclared (see summary.md and duplicate_scan.csv). The claim as worded fails.

## What was done
Four routes over all 650 studies (details in summary.md): (a) shared accessions/publications from dossiers and ISA text (`scan_a_b_ids.py`); (b) identical sample names (`scan_b_names.py`); (c) manifest files with identical name stem and size (`scan_c_manifest.py`); (d) sample-to-sample comparison of expression tables on disk with fixed panels (RNA-seq: 191 count tables, 5,285 samples, 187 studies, gene-id md5 mod 12 panel of 250-5,400 genes (1,000-1,900 expressed used); arrays: 82 normalised tables, 2,245 samples, panel probe-id md5 mod 6) (`d_*.py`). Calibration: within-study nearest distinct neighbour has Pearson r 0.97-0.999 (99.9th percentile <=0.9993 for mouse, human, Arabidopsis, fly) and at most 68% of panel counts equal; true same-sample pairs have r>=0.99999 and 92-100% equal counts. No pair falls in between.

## NEW undeclared duplication (verified)
- OSD-218/OSD-219 (32 samples; same title, description, accession GSE95373, same sample names, same 32 raw tarballs by name and size).
- OSD-193/OSD-218 (16 samples exactly identical counts; Col-0 roots); OSD-218/OSD-281 (16 samples, 14 identical vectors, 2 at 92-93% equal counts, r>=0.99999; WS roots).
- OSD-55/OSD-128 (24 of OSD-55's 24 GSMs are in OSD-128's 72; GEO-level), OSD-56/OSD-129 (10 of 10).
- OSD-147/OSD-205 (10 wild-type callus arrays, same CEL names and sizes, mutual best match r=0.997), OSD-14/OSD-15 (2 arrays).
- File-level only: OSD-217/OSD-218 (74 raw FASTQ files and 2 xlsx listed in both, processed samples differ), OSD-833/OSD-834 (140 raw run files of identical name and size and 28 QC/NIST samples; tissue samples distinct).
See summary.md for classification.
