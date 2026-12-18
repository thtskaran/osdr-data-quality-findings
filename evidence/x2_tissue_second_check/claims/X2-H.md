# X2-H  OSD-515: flight vs ground - effect of the affected samples

## Claim as given
OSD-515, flight versus ground: 1,333 significant genes with all samples, 118 without the affected ones (F7, F8, F9, plus GC_G7 and VIV_V9 named in X2-F).

## What I would see if it were false
A count near 1,333 at some standard threshold in NASA's table; a change of a few tens to hundreds of genes when three samples are removed, equal to that for removing other flight samples.

## What NASA's record says today
`GLDS-515_rna_seq_differential_expression_GLbulkRNAseq.csv` (37,711,323 B, updated 2025-06-17, unchanged on 2026-12-18). Contrast `(Space Flight)v(Ground Control)`; 7 flight, 9 ground, 9 vivarium samples used (25 of 30 libraries; F2 and F6 and technical replicates not used). NASA's published counts: padj < 0.05 **3,947** (2,795 up, 1,152 down); padj < 0.1 5,986; padj < 0.01 1,429; padj < 0.001 333; P <= 0.05 7,870; padj < 0.05 and abs(log2FC) > 1 2,481. **1,333 does not occur at any of 14 threshold combinations** (`p2_05_thresholds.out`). (Observation: 1,333 is the number of significant genes in NASA's OSD-421 flight-vs-ground table among genes shared with OSD-244, so the figure may have been taken from another study; I do not claim this.)

## What the original deposit and paper say
Not examined.

## Method
As X2-G (all groups in one model, pydeseq2, NASA's RSEM table, SampleTable groups). Reproduction quality for this study: log2FC Pearson 0.988, 4,123 significant genes vs NASA's 3,947 (3,649 shared, Jaccard 0.83). Scenarios: all; exclude F7, F8, F9; exclude F7, F8; exclude the five named (F7, F8, F9, G7, V9); exclude my T1+T2 (F8, F7, F9, V9, V7, G7); T1+T2+T3. Control: removing three of the four other flight samples (F1, F3, F4, F5).

## Result
Flight vs ground, padj < 0.05 [padj < 0.1]:
| analysis | flight n | significant genes |
|---|---|---|
| NASA table as published | 7 | 3,947 [5,986] |
| my reproduction, all samples | 7 | 4,123 [6,143] |
| exclude F7, F8, F9 | 4 | **368** [575] |
| exclude F7, F8 | 5 | 563 [1,104] |
| exclude the five named | 4 (ground 8) | 677 [964] |
| exclude T1+T2 (6) | 4 (ground 8) | 791 [1,112] |
| exclude T1+T2+T3 (8) | 4 (ground 7) | 708 [954] |
| two-group fit only, all samples | 7 | 3,419 [5,341] |
| two-group fit only, F7, F8, F9 excluded | 4 | 466 [715] |
The claim's direction holds: about 90% of the significant genes disappear (4,123 -> 368 to 677). The figures 1,333 and 118 are not reproduced (my closest values are 4,123/3,947 and 368-677).
Control: keeping F7, F8, F9 and removing any three of the other four flight samples gives 8,713-9,970 significant genes (more than with all samples): the whole flight effect lives in the three samples (`p2_13_random_control_515.out`).
Whole-profile link: Spearman between the flight log2FC and the log2 ratio of CPM (F7, F8, F9 / rest of flight and ground) over 11,256 genes is 0.885 (0.972 among significant); after exclusion 0.014 (0.55 among the 257 still significant). Of 4,123 significant genes 3,839 are lost, 84 gained; 280 of the 2,883 up genes (10%) are in the narrow "elevated >= 4x in the affected samples" set (muscle, blood, heart, fat genes), 380 of the 1,240 down genes in the "depleted >= 4x" set; the top genes by |statistic| are the proliferation genes of the thymocyte compartment (Cdc6, Exo1, Hells, Cdc45, Pola1, Recql4, Aunip, Rad51c, Mthfd2; lower in flight), i.e. a thymocyte-fraction signal, not tissue markers. These same genes remain significant after the exclusion with smaller effects (e.g. Cdc6 -2.21 -> -1.66, Exo1 -2.17 -> -1.58, padj < 0.001), so a residual, real-looking change in proliferative thymocyte genes persists; 96 of the 368 remaining significant genes agree in sign with the clean OSD-421 result (100 shared) and 60 of 66 with OSD-289 MHU-1.
Cross-mission: 515 (NASA) vs 421: log2FC Spearman 0.31 (413 of 425 shared significant genes same sign); with F7, F8, F9 removed: 0.18 (96 of 100); vs 289 MHU-1 0.39 -> 0.15 (60 of 66). 515 vs 244: see X2-G (0.56 with all samples, ~0 when both are cleaned). So OSD-515's own agreement with the clean missions survives, with a ten-fold smaller gene list; the 244-515 agreement does not.

## Innocent explanations considered
As X2-G; in addition OSD-515 are 5-month-old males (no age-related involution), and the three samples contain blood 4-11x, muscle (Acta1 280-852 CPM vs 1) and heart/lung genes; dissection of 20-week males with a large thymus should not give that. excluding G7 and V9 as well as F7-F9 changes the count from 368 to 677, so G7 and V9 matter little to the overall conclusion.

## Verdict
CONFIRMED IN PART: about 90% of the flight-vs-ground significant genes depend on F7, F8, F9; the reported absolute figures (1,333 -> 118) are not reproducible (NASA publishes 3,947; closest re-analysis 4,123 -> 368).

## Who appears to be wrong
Not NASA's calculation; the inclusion of mis-dissected samples (laboratory) without a flag.

## Correction to request
`GLDS-515_rna_seq_differential_expression_GLbulkRNAseq.csv`: re-run without F7, F8, F9 (and consider V9) or add a caveat that the flight-vs-ground contrast is carried by three thymocyte-depleted flight libraries.

## One sentence for a user of NASA's table
About nine tenths of the roughly 3,900 genes called different between flight and ground in OSD-515 are driven by three flight samples (F7, F8, F9) that contain little thymus and much blood, muscle, heart and lung tissue; with them removed a few hundred genes remain, mostly thymocyte proliferation genes.

## Five-minute check
In NASA's normalised-counts table of OSD-515 (`GLDS-515_rna_seq_Normalized_Counts_GLbulkRNAseq.csv`), compare the columns F7, F8, F9 with F1, F3, F4, F5 and with the ground columns: Cdc6 is 97-124 in F7-F9, 222-500 in the other flight samples and a median 1,207 in ground; Exo1 49-61 vs 144-372 vs 736; Hells 235-416 vs 561-999 vs 1,855; Hba-a1 68,000-221,000 in F7-F9 vs 9,300-27,000 in the other flight samples; Acta1 26,700-69,700 in F7-F9 vs 15-340 in the other flight samples (`checks/p2_14_515_check.out`). The other four flight samples are still lower than ground for the proliferation genes, which is the residual signal.

## Confidence
High for dependence; medium for exact counts (reproduction +/-10%).

## Scripts and outputs
`checks/p2_04_scenarios.py` (+ `p2_04_scenarios_515.out`), `p2_05_thresholds.py`, `p2_06_drivers.py/.out`, `p2_07_pairwise.py`, `p2_08_crossmission.py/.out`, `p2_09_profile_corr.py/.out`, `p2_13_random_control.py` (+ `_515.out`), `p2_14_515_check.py/.out`, `de_consequences.csv`.
