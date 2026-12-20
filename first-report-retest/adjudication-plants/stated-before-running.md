# Stated before running

Predictions and decision rules written down before the checks in this folder were run.

## Written before the checks were run

### 2. Settings stated before the runs of this review (20 December 2026)

J2-1 (item 1). Table GLDS-217_rna_seq_Normalized_Counts.csv. Gene filter: mean of the 12 normalised values > 20
(linear mean). Organ per library: the corrected organ (root_FLT and leaf_FLT = leaf; root_GC and leaf_GC = root),
printed beside RBCS1A and PRP3 so it can be seen. Correlations over all retained genes: Pearson on log2(x+1), Pearson
on x, Spearman. Statistic: minimum over the 30 same-organ pairs, maximum over the 36 different-organ pairs.
Sensitivity (reported, not used for the ruling): the same on the unnormalised table; filter applied to log2 mean > log2(21).

J2-2 (item 2). Authors' workbooks as NASA hosts them; X01-X12; distinct GeneIDs. Gene sets: index of the
unnormalised table (expected 651) and of the normalised table (expected 649); name the genes that differ.
NASA side: (a) CPM from unnormalised counts; (b) normalised counts. Scale: log2(x+1), linear, gene-centred log2.
Correlation: Pearson, Spearman. For each variant: r of the six named pairs; whether each named NASA column is the
best match of its authors' column and vice versa; margin to the second best; best value against the other organ.
Also per workbook (root 65 genes, leaf 609 genes) as a sensitivity.

J2-3 (item 3). Third derivation of the within-organ test. True organ as in J2-1. Within each organ (6 libraries),
all 10 balanced 3-v-3 splits. Genes: CPM > 1 in at least 3 of the 6. Statistic per split: number of genes with
two-sample t-test (equal variance) p < 0.001 on log2(CPM+1); and number with Benjamini-Hochberg q < 0.05 and
|log2 fold change| > 1. Also: average-linkage clustering of the 6 libraries on 1 - Pearson(log2 CPM): does the top
split follow the GEO title trios? Decision rule: the title-trio split "supported by data" if it ranks first on both
statistics with at least twice the count of the second split; "weakly" if first on one; "silent" otherwise.

J2-4 (item 4). Tables: STAR and RSEM unnormalised GLbulkRNAseq tables of OSD-218 and OSD-281. Pairing: each OSD-218
column to the OSD-281 column with the largest share of exactly equal values (must exceed 50%). For each pair, per table:
number of genes with any difference; with |diff| > 0.5 (differs after rounding to whole counts); with |diff| > 1;
total |diff|; max |diff|; share of differing genes with |diff| <= 1. Ruling counts "identical" as zero genes differing.

## Changes made after seeing results

group-level check added as j2b (after seeing this; stated here).

J2-2b and J2-2c (added after seeing j2; checks/j2b_group_level.out, j2c_margins_by_organ.out). 24 settings
(2 gene sets x 2 NASA tables x 3 scales x 2 correlation types; the last summary line of j2c prints "12 settings",
a typo in its label: it is 24).
