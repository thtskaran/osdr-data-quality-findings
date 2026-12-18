# X3-G  OSD-246: rRNA-removed differential-expression table disagrees with its normalised-count table

## Claim as given
In OSD-246, in the version of NASA's differential-expression table made after removing ribosomal RNA reads, the per-sample columns embedded in the table differ from NASA's matching normalised count table by up to about 1,500 counts, while the main (not ribosomal-removed) pair agrees exactly.

## What I would see if it were false
For both pairs the embedded sample columns equal the Normalized_Counts file (as in other GeneLab studies), same genes, same samples.

## What NASA's record says today
Live `https://osdr.nasa.gov/osdr/data/osd/files/246` (read 2026-12-18 ~13:11 UTC): `GLDS-246_rna_seq_differential_expression_rRNArm_GLbulkRNAseq.csv` (113,635,941 bytes) and `GLDS-246_rna_seq_Normalized_Counts_rRNArm_GLbulkRNAseq.csv` (21,815,470 bytes), both date_updated 2025-07-18; ISA zip 2026-02-18. Same as the local copy (sizes in manifest).

## What the original deposit and paper say
Not applicable (derived tables; the study is a mouse-spleen RNA-seq, 44 libraries in the runsheet).

## Method
Compare, gene by gene and sample by sample, the sample columns embedded in each DE table with the corresponding `Normalized_Counts` table (`checks/g1_osd246_rrnarm.py`, `g2_osd246_detail.py`, `g3_osd246_files.py`). Control: the same comparison on 5 other studies (OSD-193, 281, 313, 314, 418; `checks/g4_offset_other_studies.py`).

## Result
- Main pair (`differential_expression_GLbulkRNAseq.csv` vs `Normalized_Counts_GLbulkRNAseq.csv`): same 36,045 genes, same 43 samples in the same order; every one of 1,549,935 cells differs by **exactly +1.0** (DE table value = normalised count + 1; min DE value 1.0, min NC 0.0). So the pair agrees exactly up to a constant +1 pseudocount, not literally "exactly". The +1 is a general GeneLab convention: all 5 control studies show DE - NC = +1.000 in every cell, for the main AND the rRNA-removed pairs.
- rRNA-removed pair: **does not agree**: (a) the DE table has 37,102 gene rows, the Normalized_Counts file 36,022 (1,080 genes only in the DE table, e.g. Cryba1, Dsg4, Foxn1, Mb); (b) the DE table has 44 sample columns, the count file 43: the extra library `Mmus_C57-6T_SPL_FLT_LAR_Rep5_F7`, which the SampleTable, the main tables and the rRNA-removed counts/VST tables all exclude, and which is a weak library (qc_metrics: lowest percent of reads uniquely aligned of all 44 libraries, 31.9%, median 62.9%; 10.3% unmapped-other reads against 0.45-0.75% in its seven group-mates; 12.0 M uniquely aligned reads against 25.9-47.5 M in the group-mates); (c) values differ in every cell beyond the +1: DE-column totals are ~2.1% lower than the count-file totals (e.g. sample Rep1_B3 39,060,490 vs 39,903,201); after allowing for +1, median ratio 0.98; differences: median |d| 1.0, 90th percentile 39, 99th 214, 99.9th 1,326 counts, maximum 230,761 (gene ENSMUSG00000118841, Rn7s2, in sample FLT_ISS-T_Rep4_F7); 74 genes have at least one |difference| >1,500 (1,301 cells), the biggest being small RNAs (Rn7s2, Rn7s1, Rn7sk, Rpph1) and Hbb-b1, Malat1. The count file for the rRNA-removed set is almost identical to the main count file (column totals 0.25% lower), so the embedded DE columns do not belong to it.
- So the claim "up to about 1,500 counts" corresponds to the 99.9th percentile; the true maximum is much larger (230,761) and the difference is structural (different gene set, extra sample), not a small numerical one. Per-sample correlation of log2 values between the two is 0.998.

## Innocent explanations considered
- The +1 offset (main pair): convention, documented by controls (not an error).
- Different normalisation in the rRNA-removed analysis: it would still be applied to the same samples; here the sample sets and gene sets differ too.
- The embedded columns being VST or other values: no, ~linear to the NC values (ratio 0.98).
- Intentional inclusion of Rep5_F7: contradicted by the same release's own SampleTable and qc metrics.

## Verdict
CONFIRMED (the rRNA-removed DE table is not consistent with its Normalized_Counts file; the main pair is consistent up to the usual +1). Magnitude: larger than stated.

## Who appears to be wrong
NASA's processing/packaging of the rRNA-removed release (the DE table appears to come from a different run: 44 samples, 37,102 genes). Not the depositor.

## Correction to request
Regenerate `GLDS-246_rna_seq_differential_expression_rRNArm_GLbulkRNAseq.csv` from the same 43-sample dataset as the rRNA-removed normalised counts (excluding FLT_LAR_Rep5_F7 if that exclusion is intended) or, if the 44-sample run is the intended one, replace the rRNA-removed Normalized_Counts, VST and SampleTable accordingly; state which sample set each file used. Check the DE statistics (group means, log2FC, adjusted p) in the current table, which were computed on the unknown sample set.

## Five-minute check
Open the two rRNA-removed files in a spreadsheet; count the sample columns (44 vs 43; the column `..._FLT_LAR_Rep5_F7` exists only in the DE table); look up gene Rn7s2 (ENSMUSG00000118841) in sample `..._FLT_ISS-T_Rep4_F7`: DE table value vs normalised count differ by ~230,761.

## Confidence
High.

## Scripts and outputs
`checks/g1_osd246_rrnarm.py/.out`, `g2_osd246_detail.py/.out`, `g3_osd246_files.py/.out`, `g4_offset_other_studies.py/.out`.
