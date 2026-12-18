# X2-I  OSD-576 (tibialis anterior): effect of the non-muscle vivarium sample RR23_R-TA_VIV_V1

## Claim as given
Excluding `RR23_R-TA_VIV_V1` (a non-muscle sample in the vivarium group) adds about 2,800 significant genes to comparisons involving that group and removes none.

## What I would see if it were false
V1 shows tibialis-anterior muscle genes at the level of the other 26 samples; excluding it changes the counts by a few tens of genes.

## What NASA's record says today
`GLDS-570_rna_seq_differential_expression_GLbulkRNAseq.csv` (OSD-576 files carry GLDS-570 names; 33,443,513 B, updated 2025-08-27, identical on 2026-12-18 13:26 UTC). ISA: material type "Right tibialis anterior", 27 samples (9 flight, 9 ground, 9 vivarium; C57BL/6J males, 16-17 weeks at launch). V1 is present in the SampleTable and in the DE. NASA's published counts, padj < 0.05: Ground vs Flight 1,906; Ground vs Vivarium 2,584; Flight vs Vivarium 4,811 (padj < 0.1: 2,613 / 3,793 / 6,178; P <= 0.05: 4,185 / 5,660 / 7,307).

## What the original deposit and paper say
Not examined.

## Method
(1) Is V1 muscle? CPM of Ttn, Acta1, Ckm, Myh4, Neb, Tnnt3 vs the other 26 (`p1_05_topgenes_V1_576.out`). (2) NASA-style all-groups pydeseq2 model on NASA's RSEM table, with and without V1 (`p2_04_scenarios.py 576`), and a two-group fit (`p2_07_pairwise.py`). (3) Mechanism: per-gene dispersion with/without V1 (`p2_10_dispersion576.py`), and whether newly significant genes are those where V1 is an outlier (`p2_06_drivers.py`). Reproduction accuracy for this study: log2FC Pearson 0.96-0.97; significant genes mine/NASA 2,177/1,906, 5,195/4,811, 2,877/2,584, i.e. +8 to +14% (Jaccard 0.72-0.81).

## Result
V1 is not skeletal muscle: Myh4 0.0 CPM (other 26: median 23,568), Ttn 26 (65,181), Acta1 5.8 (10,389), Ckm 0.1 (8,957), Neb 1.8 (11,249), Tnnt3 2.1 (9,295). Its transcriptome is instead rich in Eef1a1, Actb, Malat1, ribosomal-protein genes, Lgals1, Ahnak, Spp1, Fn1, Ftl1 and Igkc (connective tissue/immune/fibroblast-like; 32% of reads in Rn7s1, Rn7s2 and Rn7sk). The tissue of origin cannot be named from this.
Significant genes, padj < 0.05, all groups in one model:
| contrast | NASA table | mine, all 27 | mine, V1 excluded | gained | lost | net |
|---|---|---|---|---|---|---|
| Flight vs Ground (does not involve vivarium) | 1,906 | 2,177 | 4,331 | 2,155 | 1 | +2,154 |
| Flight vs Vivarium | 4,811 | 5,195 | 7,256 | 2,504 | 443 | +2,061 |
| Ground vs Vivarium | 2,584 | 2,877 | 4,412 | 1,911 | 376 | +1,535 |
Two-group fit only: Flight vs Vivarium 4,302 -> 6,905 (+2,603); Ground vs Vivarium 2,291 -> 4,783 (+2,492).
So the size of the effect is confirmed (+1,500 to +2,600 net, 1,900-2,500 gained; "about 2,800" is at the top of this range), but (a) it is not true that none are removed (376-443 genes lose significance in the two vivarium comparisons; only 1 in Flight vs Ground) and (b) it is not confined to comparisons involving the vivarium group: Flight vs Ground, which does not contain V1, gains 2,154 genes because DESeq2 estimates one dispersion per gene from all groups.
Mechanism: with V1 the median gene dispersion is 0.146, without 0.067 (the per-gene ratio has a median of 1.39; 44% of genes are > 1.5-fold higher); 2,748 genes have outlier replacement with V1 and 40 without. Newly significant genes are not simply the genes V1 lacks: of the 1,911-2,504 gained genes only 110-142 have V1 > 10x below the study median and 50-73 > 10x above (of 363 / 1,019 such genes overall), so the gain is mostly through the shared variance, not through specific "V1 marker" genes.

## Innocent explanations considered
- Biological: none; V1 is a transcriptomic outlier within its group (Spearman profile vs. others not computed, but Ttn 26 vs 65,181 CPM is unmistakable); the vivarium group may legitimately be more variable, but a non-muscle library in a muscle study is a sample problem.
- Model dependence: counts differ between the all-groups and two-group models; the claim's number is within the range.
- A different tissue label (e.g. tendon/fascia taken with the TA or a sample swap) cannot be settled from the counts.

## Verdict
CONFIRMED IN PART. V1 is a non-muscle library and its inclusion costs 1,500-2,500 genes in NASA-style comparisons; the statement "removes none" is wrong (376-443 removed in the two vivarium contrasts) and the statement "comparisons involving that group" omits that the unrelated flight-vs-ground contrast is equally affected (+2,154).

## Who appears to be wrong
The laboratory (a non-muscle tissue was collected or labelled as TA) or a sample mix-up; NASA's processing carries it unflagged and its all-groups model spreads the cost to all contrasts.

## Correction to request
`GLDS-570_rna_seq_differential_expression_GLbulkRNAseq.csv` and SampleTable: re-run without `RR23_R-TA_VIV_V1`, or add a note. Whoever holds the original dissection records (Texas A&M team) could say what tissue V1 is.

## One sentence for a user of NASA's table
One of the nine vivarium "tibialis anterior" libraries is not muscle (Ttn, Acta1, Myh4 absent), which inflates the variance of nearly every gene, so all three published comparisons of OSD-576, including flight vs ground, under-report significant genes by roughly 1,500-2,200 relative to an analysis without it.

## Five-minute check
OSD-576 count table, rows Ttn `ENSMUSG00000051747` and Myh4 `ENSMUSG00000057003`: V1 has a few reads; every other column has tens of thousands to millions.

## Confidence
High that V1 is non-muscle; high on the direction and order of the count change; medium on exact numbers.

## Scripts and outputs
`checks/p1_05_topgenes.py` (`p1_05_topgenes_V1_576.out`), `p2_04_scenarios.py` (`p2_04_scenarios_576.out`), `p2_06_drivers.py/.out`, `p2_07_pairwise.py/.out`, `p2_10_dispersion576.py/.out`, `p2_11_repro_affected_all.py/.out`, `de_consequences.csv`.
