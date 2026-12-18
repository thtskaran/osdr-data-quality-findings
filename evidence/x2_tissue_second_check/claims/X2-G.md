# X2-G  OSD-244: flight vs ground, ~30 days, dissected after return - effect of the affected samples

## Claim as given
In OSD-244, flight vs ground control in the group dissected after return at about 30 days: 5,853 significant genes with all samples, 13 with the two affected flight samples excluded.

## What I would see if it were false
Removing two of seven flight samples changes the count of significant genes by a modest amount (as it does when two clean samples are removed), and the NASA table contains about 5,853 significant genes at some standard threshold.

## What NASA's record says today
NASA's published table `GLDS-244_rna_seq_differential_expression_GLbulkRNAseq.csv` (updated 2025-07-18; unchanged on the live service 2026-12-18), column pair `Adj.p.value_(Space Flight & ~30 day & On Earth & Upon euthanasia)v(Ground Control & ~30 day & On Earth & Upon euthanasia)` (flight numerator; 7 flight vs 8 ground samples; NASA's DE used 54 of 57 samples):
| threshold | genes (of 36,159 rows; 29,147 tested) |
|---|---|
| padj < 0.05 | **5,027** (1,449 up, 3,578 down) |
| padj < 0.1 | 8,478 |
| nominal P <= 0.05 (the `Sig.05` flag defined in NASA's `Extend_DGE_Table.Rmd` uses the nominal P, not padj; the DE file I read carries no Sig columns) | 10,541 |
| padj < 0.05 and abs(log2FC) > 1 | 3,162 |
| padj < 0.01 | 809 |
**5,853 does not occur at any of the 14 threshold combinations I tried** (`checks/p2_05_thresholds.out`); the nearest are 5,027 (padj < 0.05) and 5,399 (P < 0.01).
NASA's method (`nasa/GeneLab_Data_Processing`, `RNAseq/Workflow_Documentation/NF_RCP-F/workflow_code/bin/dge_annotation_R_scripts/Perform_DGE.Rmd`, read, not run): tximport of RSEM counts -> `DESeqDataSetFromTximport(design = ~condition)` with one factor combining all Factor Values (here six groups in one model), genes with `rowSums(counts) <= 10` removed, ERCC removed, `DESeq()` (Wald), `results(contrast = c("condition", numerator, denominator))` (default alpha 0.1, no LFC shrinkage), DESeq2 1.46.0.

## What the original deposit and paper say
Not examined.

## Method (including controls and error rate)
`checks/de_lib.py`: pydeseq2 0.7.0 on NASA's `RSEM_Unnormalized_Counts` restricted to the 54 samples of NASA's SampleTable, rounded to integers, same pre-filter, same group factor, all groups in one model, Wald test, default outlier refit, independent filtering at alpha 0.1. One unavoidable difference: NASA's tximport length offsets are not in the public tables.
**Reproduction check on unaffected studies** (`p2_01_repro_unaffected.py`):
- OSD-211 (spleen, 21 samples, no flagged sample; 6 contrasts): median Pearson of log2FC 0.982 (0.977-0.985), Spearman of -log10 P 0.87; in the one contrast with many hits NASA 473 vs mine 468 significant, 403 shared (Jaccard 0.75).
- OSD-421 (thymus F vs G; no flagged samples): log2FC Pearson 0.970; NASA 1,340 vs mine 1,434 significant, 1,172 shared (Jaccard 0.73).
- In the studies analysed here with all samples (`p2_11_repro_affected_all.py`): log2FC Pearson 0.96-0.99; my count of padj < 0.05 genes is 4-14% above NASA's (244 F30vG30: 5,573 vs 5,027, 4,643 shared, Jaccard 0.78; same number of tested genes, 29,147, as NASA's table). So the reproduction is faithful to about +/-10% in count and 0.97-0.99 in fold change, but not identical.
Scenarios (`p2_04_scenarios.py`): all samples; exclude the two named (FLT_LAR_Rep3_F4, FLT_LAR_Rep7_F8); exclude the five named of X2-F; exclude my T1 set (10 samples, of which 4 are in the two compared groups: FLT_LAR F2, F4, F5, F8); T1+T2; T1+T2+T3; and a two-group-only fit. Controls: removing other flight samples (`p2_13_random_control.py`).

## Result
Flight vs ground, ~30 d, padj < 0.05 (padj < 0.1 in brackets, nominal P <= 0.05 in braces):
| analysis | flight n | significant genes |
|---|---|---|
| NASA table as published | 7 | 5,027 [8,478] {10,541} |
| my reproduction, all samples | 7 | 5,573 [8,930] {10,906} |
| exclude the two named flight samples (F4 LAR, F8 LAR) | 5 | **258** [3,895] {7,931} |
| exclude the five named (X2-F list) | 5 | 3,132 [5,949] {8,818} |
| exclude my T1 set (10; 4 flight) | 3 | 51 [114] {4,130} |
| exclude T1+T2 (13) | 3 | 79 [205] {4,190} |
| exclude flight-LAR T1/T2 members only (F2, F4, F5, F8) | 3 | 22 [47] {3,151} |
| two-group fit only, all samples | 7 | 1,524 [6,665] |
| two-group fit only, two named excluded | 5 | 75 [141] |
So the direction of the claim holds: removing the two samples takes the count from about 5,000-5,600 to a few hundred (-95%), and removing all four thymocyte-depleted flight samples takes it to 22-51. The claimant's absolute values (5,853, 13) are not reproduced (5,027 in NASA's table, 258 in my closest re-analysis; 75 in the two-group fit).
Control with the same number of other flight samples removed (all-groups model; flight group F2, F4, F5, F6, F7, F8, F10): removing F6+F10 leaves 6,878, F6+F7 7,746, F2+F10 3,497, F2+F6 34, F5+F6 10, F2+F5 1. The result survives removal of F6/F7/F10 and disappears when two of the T1 samples (F2, F4, F5, F8) or one T1 plus F6 (blood+fat, T3) are removed: the signal is carried by the thymocyte-depleted flight samples as a block, not specially by F4 and F8.
Why: 4 of the 7 flight samples are T1 (F2, F4, F5, F8, each at 4.7-17% of normal thymocyte signal) and the fifth F6 is T3; ground group has none in T1.

**Are the "flight genes" the marker genes of the contaminating tissue?** Not just a few markers: the whole flight profile is the contamination profile. Across 12,000 genes, the Spearman correlation between the flight log2FC (all samples) and the log2 ratio of CPM (the four T1 flight samples / the rest of the two compared groups) is 0.89 (0.96 among the 3,289 significant genes); with the two named samples as the contrast, 0.80 (0.93 among significant). After exclusion it drops to 0.21 (0.63 with the two-sample exclusion) (`p2_09_profile_corr.py`). Of the 5,573 significant genes, 5,316 (95%) are no longer significant after excluding the two named samples (1 new gene appears); the smallest-p genes are a mixture of platelet/myeloid genes (Gp5, Itga2b, Csf3r, Ifi27l2a, consistent with blood admixture) and low-count unannotated, vomeronasal and olfactory genes (ENSMUSG00000098371, Vmn2r53, Or1aa2), not tissue-marker genes in the narrow sense, 164 of the 1,639 up genes belong to the narrow "elevated >= 4x in the affected samples" set and 372 of the 3,934 down genes to the "depleted >= 4x" set; the rest is the general shift of a tissue whose thymocyte fraction is lower in flight (3,934 of 5,573 significant genes are lower in flight).

**Do the cross-mission thymus results depend on these samples?** (`p2_08_crossmission.py`; flight vs ground log2FC, genes tested in both)
| pair | Spearman of log2FC over all genes | genes significant in both / same sign |
|---|---|---|
| OSD-244 (NASA) vs OSD-515 (NASA) | 0.57 | 636 / 609 |
| 244 vs 515, my reproduction, both with all samples | 0.56 | 701 / 680 |
| 244 (two named removed) vs 515 (F7, F8, F9 removed) | 0.01 | 1 / 1 |
| 244 (T1 removed) vs 515 (F7, F8, F9 removed) | 0.11 | 0 / 0 |
| OSD-421 (clean) vs OSD-289 MHU-1 (clean) | 0.34 | 451 / 439 |
| OSD-244 (NASA) vs OSD-421 (clean) | 0.10 | 227 / 103 |
| OSD-244 (NASA) vs OSD-289 MHU-1 | 0.32 | 530 / 487 |
| OSD-244 (T1 removed) vs OSD-289 MHU-1 | 0.07 | 2 / 2 |
Genes significant with the same sign in at least two of four missions (244, 515, 421, 289-MHU1): 1,863 (NASA tables), 1,983 (my reproduction), 528 after removing the affected samples from 244 and 515, and 439 when only the two unaffected missions (421, 289) are compared. The apparent agreement between OSD-244 and OSD-515 is therefore largely the same artefact twice (both have thymocyte-depleted flight samples). A residual flight signal exists in OSD-515 (see X2-H) and in the unaffected missions 421 and 289 (439 shared genes); OSD-244 contributes nothing once its affected samples are removed.

## Innocent explanations considered
- The groups differ in thymocyte content for a biological reason (flight-induced thymic involution is a documented flight phenotype): this could be a real flight effect. Against it: the depleted flight samples carry heart/lung/liver/muscle/blood genes that involution cannot produce (X2-F), and both samples removed carry them. I cannot rule out that some of the thymocyte loss is real; the heart/lung/muscle part is not.
- Model dependence: with a two-group fit the same exclusion gives 1,524 -> 75 (not 5,573 -> 258); the pooled-dispersion model of NASA gives larger counts. Any single number depends on the model; the direction does not.
- pydeseq2 vs DESeq2: the reproduction over-calls by about 10% and lacks length offsets; the direction and the order of magnitude are the same in every variant.

## Verdict
CONFIRMED IN PART. Direction and size order confirmed (NASA's 5,027 significant genes fall to a few hundred, 258 in my best re-analysis, and to 22-51 when all thymocyte-depleted flight samples are excluded). The specific figures 5,853 and 13 are not reproducible from NASA's table or from my closest re-analysis (5,027/5,573 and 258); the first checker's simplified method evidently differs.

## Who appears to be wrong
Not NASA's arithmetic: its table is a faithful DESeq2 result for the samples supplied. The problem is the inclusion of laboratory-mis-dissected samples without a flag.

## Correction to request
`GLDS-244_rna_seq_differential_expression_GLbulkRNAseq.csv` (and the SampleTable): either re-run without the T1 samples (B4, F4 LAR, B2, F8 LAR, F8 ISS-T, G4, F5 LAR, F4 ISS-T, F2 ISS-T, F2 LAR) or add a prominent caveat to the ~30-day flight-vs-ground comparison.

## One sentence for a user of NASA's table
Most of the 5,027 genes called significant in the 30-day flight vs ground comparison of OSD-244 come from four of the seven flight samples that contain little thymus (they are mostly lymph node, fat, heart, lung or liver tissue), and fall to 22-258 genes when these samples are left out; do not use that table as evidence of a thymic spaceflight response without checking sample composition.

## Five-minute check
In the NASA table filter the flight-vs-ground column for adjusted p < 0.05 (5,027 rows), then open the normalised-counts table and compare, for any ten of the top genes, the four columns `FLT_LAR_Rep2_F2`, `Rep3_F4`, `Rep4_F5`, `Rep7_F8` with the other flight/ground columns: the differences between the groups are driven by these four columns (e.g. Rag1 is about 1-2% of the study median in them).

## Confidence
High on direction and on the dependence on four samples; medium on the exact counts (model-dependent; reproduction +/-10%).

## Scripts and outputs
`checks/de_lib.py`, `p2_01_repro_unaffected.py` (+ `_OSD211.out`, `_OSD421.out`), `p2_02_nasa_counts.py/.out`, `p2_04_scenarios.py` (+ `_244_a.out`, `_244_b.out`), `p2_05_thresholds.py/.out`, `p2_06_drivers.py/.out`, `p2_07_pairwise.py/.out`, `p2_08_crossmission.py/.out`, `p2_09_profile_corr.py/.out`, `p2_11_repro_affected_all.py/.out`, `p2_13_random_control.py` (+ `_244.out`); `de_consequences.csv`; per-gene results `external/verification/x2_tissue_second_check/de/`.
