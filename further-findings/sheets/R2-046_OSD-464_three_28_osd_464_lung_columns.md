# R2-046, Three of 28 OSD-464 lung columns hold squamous-epithelium gene counts that NASA's comparisons report as significant

*Finding R2-046 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-046 |
| Working id (needed only to find the evidence files) | T13 |
| Studies | [OSD-464](https://osdr.nasa.gov/bio/repo/data/studies/OSD-464) |
| Seriousness | 2 |
| Where the error is | The sample as collected by the laboratory |
| What is built on it | a NASA processed result |
| Evidence sheets | [T13.md](../evidence/third-batch/claims/T13.md) |

## What is wrong

OSD-464 gives the tissue of every sample as 'Left Lung' and NASA's record carries no flag on any of them. In NASA's RSEM count table, 11 squamous-epithelium genes make up 0.095% of the counted reads of RR23_LNG_GC_G8 (G8), 0.030% of RR23_LNG_GC_G1 (G1) and 0.0052% of RR23_LNG_VIV_V9 (V9), against a median of 0.0006% over the 28 columns. 11 skeletal-muscle genes make up 0.68% of G8, 0.68% of RR23_LNG_FLT_F8 (F8) and 0.53% of V9, and 0.12% of G1, against a median of 0.0040%. The fault is that samples that carry transcripts of other tissues enter NASA's comparisons without a flag. Under the rule in the glossary this is a finding on the epithelial genes of G8, G1 and V9; F8 is named only for its muscle share. G8 and G1 are in the group 'Ground Control' and V9 in 'Vivarium Control', so the flagged samples enter all 3 comparisons in GLDS-464_rna_seq_differential_expression_GLbulkRNAseq.csv, and 2 of the 3 meet both clauses for the epithelial genes: 8 of 11 are significant (adjusted p below 0.05) and all 8 have the fold-change sign that the flagged samples' counts give in 'Ground Control' against 'Space Flight' (1,742 significant genes), and 7 of 11, all 7 in that direction, in 'Ground Control' against 'Vivarium Control' (3,455). The muscle genes do not meet the rule in any comparison: 6 of 11 are significant and 4 in that direction in the first, 0 and 0 in the second, and 4 and 0 in 'Space Flight' against 'Vivarium Control' (4,172). The direction is defined under "What NASA's record says".

## Where

Study OSD-464, processed table GLDS-464_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv, 4 of 28 columns: 'RR23_LNG_GC_G8', 'RR23_LNG_GC_G1' and 'RR23_LNG_VIV_V9' (epithelial genes raised; the three columns of the finding) and 'RR23_LNG_FLT_F8' (muscle genes only). Muscle genes are above 0.5% in G8, F8 and V9 (3 of 28 columns) and 0.12% in G1; epithelial genes are 0.095% in G8, 0.030% in G1 and 0.0052% in V9, and at most 0.00075% in every other column (F8: 0.0005%). The table has 28 columns for 26 samples: two samples have two technical-replicate columns. The same samples are in the other count tables and in the differential expression table. Muscle genes (11): Myh4, Myh8, Myh1, Myh2, Acta1, Tnnc2, Mybpc1, Ckm, Tnnt3, Mylpf, Atp2a1. Epithelial genes (12; Lor is not a row of NASA's table, so 11 are used): Sprr3, Defb4, Serpinb3a, Hrnr, Dsc1, Cnfn, Krt1, Krt10, Krt14, Krt5, Lor, Flg. The share is the sum of the counts of the genes divided by the sum of all counts of the column. Sample table s_OSD-464.txt, column 'Characteristics[Material Type]', gives 'Left Lung' for all 28 rows, including the rows with Source Name 'RR-23_GC8' (G8), 'RR-23_GC1' (G1), 'RR-23_V9' (V9) and 'RR-23_F8' (F8).

## What NASA's record says

For Acta1 (ENSMUSG00000031972) the count table gives '106794' in RR23_LNG_GC_G8, '90457' in RR23_LNG_FLT_F8, '70133' in RR23_LNG_VIV_V9 and '32733.29' in RR23_LNG_GC_G1, against a median of 30 over the 28 columns. For Myh4 (ENSMUSG00000057003) it gives '10286.69', '21956.03', '7561.21' and '4021.64' in the same four columns (median 0), and for Sprr3 (ENSMUSG00000045539) '12020', '0', '723' and '8219' (median 0). In the differential expression table, 'Ground Control' against 'Space Flight' gives positive log2 fold changes for the 8 significant epithelial genes (Sprr3 27.40, Defb4 27.04, Serpinb3a 27.02, Hrnr 26.71, Dsc1 25.19, Cnfn 24.16, Flg 6.62, Krt14 2.21), and for the 6 significant muscle genes Myh4 8.02, Myh8 7.30, Myh1 4.28, Acta1 6.30, Tnnc2 7.50 and Mylpf 4.39; 'Ground Control' against 'Vivarium Control' gives positive values for 7 epithelial genes (24.08 to 27.35 for six, Krt14 2.97); 'Space Flight' against 'Vivarium Control' gives negative values for 4 muscle genes (Myh8 -5.40, Acta1 -4.15, Tnnc2 -5.99, Mylpf -2.76) and Flg -4.69. Direction: in a comparison 'A v B' a positive log2 fold change means that the gene is higher in A. A significant gene is 'in the direction of the flagged samples' counts' when its sign is positive if the flagged samples are in A and negative if they are in B; where both groups hold a flagged sample (the muscle genes in 'Ground Control' against 'Space Flight': G8 in A, F8 in B; and in 'Ground Control' against 'Vivarium Control': G8 in A, V9 in B), the flagged sample with the higher count in NASA's normalized counts table decides, gene by gene. For Myh4 and Myh8 F8's count is higher than G8's (Myh4 21,121 and 13,357), so their positive log2 fold changes (8.02 and 7.30) in 'Ground Control' against 'Space Flight' are opposite to the flagged samples' counts, while the other four significant muscle genes are in the direction. In 'Space Flight' against 'Vivarium Control' the count of muscle genes in the direction is 0 of 4: F8 (in 'Space Flight') has higher normalized counts than V9 for all four, and the group means of NASA's normalized counts are also higher in 'Space Flight' for all four, so each negative log2 fold change is opposite; the closest gene is Tnnc2 (F8 23,423 against V9 17,664; group means 2,608 and 2,296). If direction were decided differently for Tnnc2 the count would be 1, and the rule is unaffected (4 of 11 would still be below half of the genes in the direction). NASA's record gives no flag for any sample.

## What the independent source says

No independent source was used. The comparison is among the 28 columns of NASA's own table; the tissue of the extra reads is inferred from the gene names.

## Counts of samples, each with its measure

Each count states the measure it uses; the three measures are different and the counts must not be compared across them.

| Measure | Threshold | Samples | Names |
|---|---|---|---|
| Share of counted reads in the 11 squamous-epithelium genes (RSEM unnormalized count table) | 0.002% or more (the next highest column has 0.00075%) | 3 of 28 columns | RR23_LNG_GC_G8 (0.095%), RR23_LNG_GC_G1 (0.030%), RR23_LNG_VIV_V9 (0.0052%) |
| Share of counted reads in the 11 skeletal-muscle genes (RSEM unnormalized count table) | 0.5% or more | 3 of 28 columns | RR23_LNG_GC_G8 (0.68%), RR23_LNG_FLT_F8 (0.68%), RR23_LNG_VIV_V9 (0.53%) |
| Share of counted reads in the 11 skeletal-muscle genes (RSEM unnormalized count table) | 0.1% or more | 4 of 28 columns | the 3 above and RR23_LNG_GC_G1 (0.12%) |
| Epithelial genes significant in 'Ground Control' against 'Space Flight' (1,742 significant genes) | adjusted p below 0.05 | 8 of 11 genes; 8 in the direction of the flagged samples' counts | Sprr3, Defb4, Serpinb3a, Hrnr, Dsc1, Cnfn, Krt14, Flg |
| Muscle genes significant in 'Ground Control' against 'Space Flight' | adjusted p below 0.05 | 6 of 11 genes; 4 in the direction | in the direction: Myh1, Acta1, Tnnc2, Mylpf; opposite: Myh4, Myh8 |
| Epithelial genes significant in 'Ground Control' against 'Vivarium Control' (3,455 significant genes) | adjusted p below 0.05 | 7 of 11 genes; 7 in the direction | Sprr3, Defb4, Serpinb3a, Hrnr, Dsc1, Cnfn, Krt14 |
| Muscle genes significant in 'Ground Control' against 'Vivarium Control' | adjusted p below 0.05 | 0 of 11 genes | none |
| Epithelial genes significant in 'Space Flight' against 'Vivarium Control' (4,172 significant genes) | adjusted p below 0.05 | 1 of 11 genes; 1 in the direction | Flg |
| Muscle genes significant in 'Space Flight' against 'Vivarium Control' | adjusted p below 0.05 | 4 of 11 genes; 0 in the direction | opposite: Myh8, Acta1, Tnnc2, Mylpf |

## Where the error is, in our judgement

**The sample as collected by the laboratory.**

Basis: NASA's processed data against the sample's recorded label.

**Basis note.** The sample table gives the tissue as 'Left Lung' for every sample; the count table of the same study shows squamous-epithelium and muscle genes at the shares above in three columns.

## How we know

The judgement 'Laboratory (sample as collected)' claims that the muscle and squamous-epithelium transcripts are in the reads of these samples as deposited, which places the fault with the material and not with NASA's record or processing; it does not claim at which step (dissection, library preparation or sequencing) they entered, which the record does not say. The muscle and epithelial reads are in the counts NASA processed, and lung does not express these genes at that level (Acta1: 70,133 to 106,794 in the three columns against a median of 30), so the samples contain muscle and squamous-epithelium RNA or reads. Whether this happened at dissection or in library preparation or sequencing is not known.

## What is built on it

A NASA processed result is built on it: GLDS-464_rna_seq_differential_expression_GLbulkRNAseq.csv includes all 26 samples, and each of its 3 comparisons includes at least one flagged sample. Epithelial genes significant (adjusted p below 0.05), and in the direction of the flagged samples' counts (defined under "What NASA's record says") in brackets: 8 of 11 (8) in 'Ground Control' against 'Space Flight', 7 of 11 (7) in 'Ground Control' against 'Vivarium Control' and 1 of 11 (1) in 'Space Flight' against 'Vivarium Control'; muscle genes: 6 of 11 (4), 0 of 11 (0) and 4 of 11 (0). No comparison excludes the flagged samples, so the table cannot show what the same comparisons give without them.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed in part for the muscle genes: they make up 0.53% to 0.68% of counted reads in G8, F8 and V9, below 1% of reads. |
| Blind check | Reported no discrepancy: a separate run of the tool, which was not told what we had found and was asked whether the lung samples contain non-lung tissue, flagged the same three muscle samples (G8, F8, V9) at 0.4% to 0.6% muscle by its own rule, called the muscle a trace admixture, judged every sample to be lung and reported no error in the record. It treated lung epithelial markers as normal lung and tested a skin gene set only (0.013% in G8); it did not test the 11 squamous-epithelium genes used here, so it neither confirms nor contradicts the epithelial finding. |
| Marker genes in NASA's comparisons | In GLDS-464_rna_seq_differential_expression_GLbulkRNAseq.csv, adjusted p below 0.05, with the number in the direction of the flagged samples' counts (defined under "What NASA's record says") in brackets: epithelial genes 8 of 11 (8), 7 of 11 (7) and 1 of 11 (1), muscle genes 6 of 11 (4), 0 of 11 (0) and 4 of 11 (0), in 'Ground Control' against 'Space Flight', 'Ground Control' against 'Vivarium Control' and 'Space Flight' against 'Vivarium Control'. Both clauses of the rule are met by the epithelial genes in the first two comparisons (8 of 11 and 7 of 11, all in the direction) and by the muscle genes in none. There is no comparison without the flagged samples to serve as a control. |

## Limits

The muscle genes do not meet the rule in any comparison, and that matters: Myh4 and Myh8 are significant in 'Ground Control' against 'Space Flight' with the sign opposite to the flagged samples' counts, and in 'Space Flight' against 'Vivarium Control' 4 muscle genes are significant with the opposite sign. The log2 fold changes of the significant muscle genes are far from the ratios of the group means in NASA's normalized counts: in 'Ground Control' against 'Space Flight' Acta1 has 6.30 against a ratio of group means of 2.0 (20,419 and 10,064) and Myh4 8.02 against 0.87 (2,043 and 2,349). Each group has 8 or 9 samples, enough for the differential expression processing to replace outlying counts; we do not assert that it did. The epithelial finding rests on small shares (0.095%, 0.030% and 0.0052% of counted reads) and on very few columns: Sprr3, Defb4, Serpinb3a, Hrnr, Dsc1 and Cnfn have counts above zero in only 3 to 5 of the 28 columns (G8, G1 and V9, with 2 to 13 counts in G5 for five of them and 1 count in the second technical replicate of G2 for Serpinb3a) and none in the 10 Space Flight columns, and their log2 fold changes of 24 to 27 are estimates against a group whose counts are all zero. The significance of these six genes therefore comes from the flagged columns themselves, G8 and G1 in 'Ground Control' and V9 in 'Vivarium Control'; this is the evidence of the finding, and it also means that it rests on two or three samples. Krt14 and Flg, the other two significant genes, have counts in 28 and 14 columns and log2 fold changes of 2.21 and 6.62 against Space Flight. Every group of the study holds a flagged sample, so no comparison excludes them and the table cannot separate the effect of these samples from differences between groups. The blind check found no record error: it called the muscle in G8, F8 and V9 a trace admixture and did not test the squamous-epithelium genes, so the epithelial finding rests on our own gene list and on NASA's tables, and the item is a finding only under the rule in the glossary. No sample label is shown to be wrong; the tissue of the extra reads is inferred from gene names.

## Check it yourself

1. Open GLDS-464_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv of OSD-464 (28 columns, 5.8 MB) and find the row ENSMUSG00000031972 (Acta1): RR23_LNG_GC_G8 '106794', RR23_LNG_FLT_F8 '90457', RR23_LNG_VIV_V9 '70133', RR23_LNG_GC_G1 '32733.29'; the median over the 28 columns is 30.
2. In the same file find ENSMUSG00000057003 (Myh4): RR23_LNG_FLT_F8 '21956.03', RR23_LNG_GC_G8 '10286.69', RR23_LNG_VIV_V9 '7561.21'; and ENSMUSG00000045539 (Sprr3): RR23_LNG_GC_G8 '12020', RR23_LNG_GC_G1 '8219', RR23_LNG_VIV_V9 '723'; the median of each is 0.
3. Open GLDS-464_rna_seq_differential_expression_GLbulkRNAseq.csv (37 MB, 66 columns; a spreadsheet program can filter it) and find the rows whose 'SYMBOL' is Sprr3, Defb4, Serpinb3a, Hrnr, Dsc1 or Cnfn. In the column 'Adj.p.value_(Ground Control)v(Space Flight)' all six are below 0.05 and in 'Log2fc_(Ground Control)v(Space Flight)' all six are positive (24.16 to 27.40), that is higher in 'Ground Control', which holds G8 and G1. The count table of step 2 has 0 for each of them in the 9 Space Flight columns.

## Correction requested

Samples: RR23_LNG_GC_G8, RR23_LNG_GC_G1 and RR23_LNG_VIV_V9 (epithelial and muscle genes) and RR23_LNG_FLT_F8 (muscle genes only; the muscle genes do not meet the rule), columns of GLDS-464_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv, of the normalized, VST and STAR count tables, of GLDS-464_rna_seq_SampleTable_GLbulkRNAseq.csv (as rows) and of GLDS-464_rna_seq_differential_expression_GLbulkRNAseq.csv; in s_OSD-464.txt they are the rows with Source Name 'RR-23_GC8', 'RR-23_GC1', 'RR-23_V9' and 'RR-23_F8'. The fault is that samples that carry transcripts of other tissues enter NASA's comparisons without a flag; no single value in the tables is wrong, so we ask for a quality note. We found no field for such a note in the sample table s_OSD-464.txt, so we ask for it in the Study Description of OSD-464 (i_Investigation.txt) and, if NASA's curators see fit, in a new comment column of s_OSD-464.txt on those four rows. Proposed wording: 'Samples RR23_LNG_GC_G8, RR23_LNG_GC_G1 and RR23_LNG_VIV_V9 carry squamous-epithelium transcripts (0.0052% to 0.095% of counted reads in 11 marker genes, against a median of 0.0006%) and skeletal-muscle transcripts (0.12% to 0.68% in 11 marker genes); RR23_LNG_FLT_F8 carries skeletal-muscle transcripts (0.68%); the tissue label Left Lung is unchanged.' We ask for the note first. Whether to regenerate GLDS-464_rna_seq_differential_expression_GLbulkRNAseq.csv without them is a decision for NASA: without G8, G1, V9 and F8, Ground Control (8 samples in NASA's SampleTable file) would lose two samples (G8 and G1), Space Flight (9) one (F8) and Vivarium Control (9) one (V9); without the three epithelial samples only, Ground Control would lose two and Vivarium Control one.

## Open for the depositing laboratory

At which step muscle and squamous-epithelium RNA entered these lung samples: dissection, library preparation or sequencing. The record gives no dissector and no lane or flow-cell identity.

## Script and evidence

No script for this finding. Evidence sheets: [T13.md](../evidence/third-batch/claims/T13.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
