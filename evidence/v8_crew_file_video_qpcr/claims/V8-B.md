# V8-B  OSD-569 long-read file, sheet I4-FP1: DESeq2 log fold change exactly zero for ~98% of genes tested

## Claim as given
In sheet FP1 the log fold change is exactly zero for about 98% of the genes tested.

## What I would see if it were false
Plenty of non-zero log2FC values (continuous distribution) among genes that were tested, with zeros confined to genes with no reads or with p about 1; a log2FC column that tracks the p-value and the other pipeline's log2FC.

## What NASA's record says today
Same file and live-service state as V8-A (size 123312037, date_updated 1762845469.402, identical on 2026-12-18 ~11:03 UTC). Sheet I4-FP1: 61,852 gene rows (rows 11 to 61,862), 32 count columns B:AG, then DESeq2 log2FC / p-value / adjusted p-value in AH:AJ and pipeline-transcriptome-de (edgeR) log2FC / p-value / adjusted p-value in AK:AM. Header B5 says "FeatureCounts was used to calculate DEGs with DESeq2. Salmon was used with pipeline-transcriptome-de." Nothing in the sheet mentions shrinkage or rounding.

## What the original deposit and paper say
- Paper (Grigorev et al. 2024), Methods: "As DESeq2 and edgeR employ different approaches to log2(FoldChange) shrinkage, the determination of significance was based solely on the magnitude of the p values reported by both". Covariates for astronaut were included.
- The depositors' repository (`i4_direct_rna/03-SARTools-pipeline/SARToolsScript.R`, fetched) uses SARTools `run.DESeq2` with batch="astronauts" and contains no `lfcShrink` call, so the shrinkage that the data show is not visible in the published code. 
- Paper Supplementary Data 2 contains the same DESeq2 values (identical to OSDR in all profiles, script a5), so the property is in the original deposit.

## Method (including controls and error rate)
b1 (zero structure), b2 (consistency of lfc with p), b3 (independent unshrunken negative-binomial GLM), a1 (counts of zeros across all 13 sheets). Controls: the same columns in RP1, RP2, RP5, RP6, LP2 where the log2FC is not mostly zero; and the edgeR log2FC column in the same rows, which is never exactly zero.

## Result
Sheet I4-FP1, DESeq2 log2FC (b1_zero_structure.out):
- 61,852 rows; 61,520 are exactly 0 (99.46% of all rows). 42,689 rows are genes with zero counts in all 16 libraries (p-value NA, log2FC 0).
- Genes that have a DESeq2 p-value: 19,161. Among them 98.27% (18,829) have log2FC exactly 0. This reproduces the "about 98% of the genes tested". Among genes with an adjusted p-value (3,419; DESeq2 independent filtering) 90.6% are zero.
- The 332 non-zero values are exclusively -0.001 (215), +0.001 (113), +/-0.002 (2+2). The strings in the XML are "1E-3", "-1E-3", "2E-3": the column is rounded to three decimals. Everything below 0.0005 in magnitude became 0, so the real finding is that no gene has an absolute log2FC above 0.002 in this sheet.
- Same rows, edgeR log2FC: never zero (0 of 19,361), range up to +/-6.04. 
- 426 genes have DESeq2 p < 0.05; 212 of them have log2FC exactly 0; 16 have adjusted p < 0.05 and all 16 carry log2FC = +/-0.001. Implied standard error (|lfc| / Wald z) = 0.0004 log2 units, impossible for these counts (b2).
- Independent GLM (b3; counts ~ crew + group, 2,967 genes with mean count >= 10): my Wald p-values correlate with the sheet's DESeq2 p-values at Spearman 0.949, so the p-values are from an ordinary un-shrunken Wald fit and are sound; my own unshrunken estimates have median |log2FC| 0.212 (89.6% of these genes are exactly 0 in the sheet). edgeR log2FC vs mine: rho 0.924.
- It is not specific to FP1 (b2, fraction exactly zero among genes with a p-value): FP1 98.3%, FP2 98.6%, FP3 98.6%, LP4 99.0%, LP6 95.8%, RP4 91.6%; but LP1 34.0%, LP5 19.0%, RP1 5.3%, RP5 2.7%, RP6 2.5%, RP2 0.9%, LP2 1.6%. In the six affected sheets the largest |DESeq2 log2FC| is 0.002 to 0.005; in the others 0.1 to 2.4.

## Innocent explanations considered
- Genes with no or few reads get lfc 0: true for 42,689 rows (genes with zero counts in every sample, so p = NA), which is why 99.46% of all rows are zero; but not the explanation for the 98.3% among tested genes, where zeros occur at all expression levels (75% of the 433 genes with mean count >= 100 still have lfc exactly 0 in FP1; 81.5% at 50-100).
- A deliberate feature of the method (shrinkage): partly. Strong data-adaptive shrinkage (ashr/apeglm/normal type; the paper mentions shrinkage) would shrink weakly supported lfc toward 0, but a shrinkage estimator does not normally produce values 100-1000 times smaller than the raw estimate for genes with p = 0.0003; and with rounding to 3 decimals tiny values become exact zeros. This is why I classify the zeros as an artefact of shrinkage + rounding, not as meaningful "no change". I could not identify which function produced the numbers (no R available here, and the depositors' public script has no shrinkage step): CANNOT DETERMINE the exact mechanism.
- Corruption by NASA: no; the values are identical in the paper supplement.
- Shrinkage varying by sheet is plausible for a data-adaptive prior (the prior width is estimated per comparison, and FP1 has 4 vs 12 libraries with low counts), consistent with the sheet-to-sheet pattern.

## Verdict
CONFIRMED IN PART. The numerical statement is exactly right (98.27% of the 19,161 genes with a p-value; 99.46% of all 61,852 rows). It is not a mislabelled-record error of NASA's; it is a defect of presentation of the depositors' results: the DESeq2 "log2FC" column of six of thirteen sheets (FP1, FP2, FP3, LP4, LP6, RP4) is shrunken to practically zero and rounded to 3 decimals, undocumented in the file, and inconsistent with the p-value in the same row. The p-values, the edgeR columns and the counts are fine.

## Who appears to be wrong
The depositing laboratory (the results columns as supplied; undocumented shrinkage/rounding). NASA copied it without a note.

## Correction to request
Add a data note to the affected sheets (or the ISA description) stating that the DESeq2 log2FC column is a shrunken estimate rounded to three decimals and must not be used as an effect size, that the p and adjusted p are from the un-shrunken Wald test, and pointing to the edgeR column. Better, ask the depositors to supply the un-shrunken DESeq2 `log2FoldChange` (and `lfcSE`) for FP1, FP2, FP3, LP4, LP6, RP4 and replace the column. This belongs to the depositors; it is an inconsistency of presentation and not a corruption.

## Five-minute check
Open sheet I4-FP1. In AH (DESeq2 log2FC) count cells equal to 0 (COUNTIF(AH11:AH61862,0) = 61,520) and count cells with a number in AI (p-value; COUNT = 19,161). Filter AI < 0.001 (or AJ < 0.05): the genes have log2FC = 0.001 or -0.001 while column AK (edgeR log2FC) for the same rows is 1 to 6 in magnitude. Sort AH by absolute value: the maximum is 0.002.

## Confidence
High for the numbers and for "not credible as an effect size". Medium for the mechanism (not reproducible with the public code). Would be raised by the depositors' R object or the output of `results()` before shrinkage.

## Scripts and outputs
checks/a1_sign_and_zeros.py/.out/.csv; b1_zero_structure.py/.out; b2_shrinkage_vs_pvalue.py/.out/.csv; b3_unshrunken_glm.py/.out/.csv; a5_supp_vs_osdr.py/.out.
