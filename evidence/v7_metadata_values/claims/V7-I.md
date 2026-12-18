# V7-I  "NASA is right": log fold-change sign matches the direction named in the column; no table of nearly all-zero fold changes

## Claim as given
Across NASA's standard differential-expression tables (about 13,700 contrasts), the sign of the log fold change always matches the direction named in the column ("A versus B" means A relative to B) and no table has fold changes that are nearly all exactly zero.

## What I would see if it were false
For some contrast, group A's recomputed mean is higher than group B's while Log2fc is negative (reversed sign), or the correlation between recomputed difference and Log2fc is negative or zero; or a Log2fc column with most values 0.

## Data covered
All 425 DE tables on disk; 421 have a separate normalised-expression table (4 do not: not tested); 244 studies; 21,736 contrast columns (= 10,868 unordered pairs, each given in both directions; plus the same contrasts repeated in legacy, rRNArm and main tables). The "13,700" of the claim is not reproduced exactly (my count depends on whether both directions and the duplicate table versions are counted: 21,736 columns, 10,868 unordered pairs, 5,862 microarray + 15,874 RNA-seq columns). The 4 DE tables without a normalised file were not checked (listed in checks/i0_pairs.csv, empty `norm` column).

## Method (designed independently)
- Group membership: NASA's SampleTable (sample -> group; RNA-seq groups are the make.names form, microarray groups are raw "(group)"), mapped to the raw group names in the DE column headers `Log2fc_(A)v(B)`; for each column take the samples of A and of B. Where several SampleTables exist in a folder I took the one resolving the most groups (rule fixed after 110 columns in OSD-577, 758, 759 were first matched to a legacy table; those three studies were rerun).
- Expression: NASA's separate normalised table (RNA-seq: DESeq2 `Normalized_Counts*`; microarray: `normalized_expression*`, log2 scale), aligned with the DE table row by row on identifier columns (positional where identifiers agree in every chunk, keyed otherwise; 21,022 positional and 714 keyed contrast columns; row coverage >= 99.6%).
- Recomputed difference: RNA-seq d = log2((mean_A + 1)/(mean_B + 1)) (the +1 pseudocount used in NASA's pipeline); microarray d = mean_A - mean_B. "Strong" genes: RNA-seq |d| >= 1 and both group means >= 10; microarray |d| >= 0.5. For each contrast: sign agreement among strong genes, Pearson r and slope of Log2fc on d over all genes with mean >= 10, fraction of Log2fc exactly 0, fraction adj p < 0.05, presence of Log2fc/Stat/P/Adj.p columns, sum of Log2fc for (A,B) and (B,A) (must be 0), duplicate-column hash, whether the DE table's embedded sample columns equal the normalised file.
- Random sample: 60 studies drawn with `random.Random(20261218).sample(sorted studies with a normalised table, 60)` (list in checks/random60_studies.txt): 60 studies, 107 tables, 5,168 contrast columns (4,200 RNA-seq, 968 microarray), organisms and platforms as they fall. Then all tables.
- Controls (checks/i3_controls.py): on OSD-714 (RNA-seq) and OSD-3 (microarray), genuine columns give 100% sign agreement of strong genes (6 contrasts each); the same columns with the sign negated give 0.0% (positive control: a reversed table would be detected with certainty); a wrong-pair column (another contrast) gives 2-94% (so a mislabel between two contrasts sharing a group might partly escape the sign test, but not the group-membership and r tests together). Error rate of my method on known-good tables: microarray 0 of 33.5 million strong gene-cells; RNA-seq 0.07% (see below), explained.

## Result (sign_check.csv; i7_finalize.out)
Random 60 studies: microarray 968 contrasts, 4,674,684 strong gene-cells, 0 sign disagreements, median r = 1.0 (min 1.0); RNA-seq 4,200 contrasts, 5,203,658 strong gene-cells, 5,310 disagreements (0.10%), median r = 0.9994, median slope 1.0145; no contrast with >50% disagreement.
All tables: microarray 5,862 columns, 33,488,110 strong gene-cells, 0 disagreements, r = 1.0 in every column; RNA-seq 15,874 columns, 21,659,854 strong gene-cells, 15,592 disagreements (0.072%), 1,258 columns with at least one, 122 columns above 5%, 0 above 50%, median r 0.9995, min r 0.66. Among genes significant with |log2FC| >= 1: 22,191,104 cells, 1,642 sign disagreements (0.007%).
The disagreements concentrate in a few studies with outlier samples and few strongly changed genes (columns with >10% disagreement: OSD-248 20, OSD-540 8, OSD-245 8, OSD-240 4, OSD-241 4, OSD-255 4, OSD-512 4, OSD-576 4, OSD-758 4 (legacy table, group "HGC" with 12 samples)). Test (i4_outlier_sensitivity.py): replacing arithmetic means by geometric means lowers disagreement in OSD-248 from 6.0% to 1.8% and in OSD-240 from 20% to 5%, consistent with sensitivity of arithmetic means to outliers (DESeq2 fits a negative-binomial GLM and refits outliers). No table has a reversed sign.
Direction convention: confirmed: Log2fc_(A)v(B) > 0 means A higher than B (agreement 100% for strong genes of every microarray column and 99.9% in RNA-seq); (A)v(B) and (B)v(A) columns are exact negatives (max |sum| = 0.0 in 10,868 pairs checked on the first 4000 rows).
Degenerate tables: none with fold changes nearly all zero: maximum fraction of exact-zero Log2fc in any column = 16.7% (1,094 columns above 5%; these are genes with zero counts), none above 50%; no table with all genes significant (max 85.6%, OSD-188; see V7-H); no duplicated Log2fc columns (0 flagged); no group with zero samples; missing columns: 30 columns of the legacy table `GLDS-514_rna-seq_differential_expression.csv` (OSD-514) lack the `Stat_` column (format variant; Log2fc, P.value, Adj.p.value present). Groups named in the column but absent in the SampleTable: 0 after the fixed rule (see Method). 
Sample->group assignment vs run sheet (i9_group_assignment.py): 262 of 268 (run sheet, SampleTable) pairs agree for every sample; the other 6 are legacy SampleTables with abbreviated group names (OSD-577 x3, OSD-588, OSD-758, OSD-759: e.g. `FLT_0.67G`, `HGC`, `G0.hop.tum`) whose names cannot be compared with the run sheet text.
NEW minor: in OSD-246 the rRNArm DE table's embedded sample columns differ from `Normalized_Counts_rRNArm` by up to 1,553 counts (same sample columns, not swapped) whereas the main pair is exact: two files of one study use different normalisation (checks/i8_osd246_columns.out). The signs of its Log2fc agree with the separate normalised file as for the other tables; which of the two files is the stale one cannot be told.

## Innocent explanations considered
Disagreement of 0.07% in RNA-seq is not a sign error because (a) it is zero for log-scale tables where the fold change is the plain difference, (b) it falls with robust means, (c) no column has a majority of reversed genes. Absence of errors does not prove that group labels are correct (a sample mis-assigned in SampleTable would pass this test if NASA's sample table is also what DESeq2 used).

## Verdict
CONFIRMED (NASA is right) for the 421 tables tested: no reversed sign, no degenerate table. Scope: 4 DE tables without a normalised file were not testable; non-standard tables (e.g. legacy or amplicon/methylation) were not examined beyond header checks; the "non-standard table that prompted the concern" was not examined (another checker has it).

## Who appears to be wrong
Nobody.

## Correction to request
None for this claim. (Documentation: state that RNA-seq Log2fc is a GLM estimate, so it can differ in sign from the ratio of group means for a small fraction of genes; add the +1 pseudocount note.)

## Five-minute check
Pick any contrast in a microarray DE table: average the sample columns of group A and of group B (sample->group in `*_SampleTable_*.csv`), subtract, compare with `Log2fc_(A)v(B)`: identical to 6 decimals.

## Confidence
High for signs and for degenerate tables. Medium for the "about 13,700" figure (not reproduced).

## Scripts and outputs
checks/i0_inventory.py, i1_sign_check.py (+run_i1.sh), i2_summarize.py, i3_controls.py, i4_outlier_sensitivity.py, i6_over80.py, i7_finalize.py, i8_osd246_columns.py, i9_group_assignment.py and .out files; checks/i1_out/*.csv raw per-worker outputs; sign_check.csv (all contrasts); checks/random60_studies.txt.
