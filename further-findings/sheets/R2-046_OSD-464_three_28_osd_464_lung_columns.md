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

OSD-464 gives the tissue of every sample as 'Left Lung' and NASA's record carries no flag on any of them. In NASA's RSEM count table, 11 squamous-epithelium genes make up 0.095% (RR23_LNG_GC_G8), 0.030% (RR23_LNG_GC_G1) and 0.0052% (RR23_LNG_VIV_V9) of the counted reads, against a median of 0.0006% over the 28 columns, and 11 skeletal-muscle genes make up 0.68% (G8), 0.68% (RR23_LNG_FLT_F8) and 0.53% (V9), against a median of 0.0040%. Under the rule for foreign-tissue items (see the glossary) this is a finding, on the epithelial genes. G8 and G1 are in the group 'Ground Control', F8 in 'Space Flight' and V9 in 'Vivarium Control' (the flagged samples are G8, G1 and V9 for the epithelial genes and G8, F8 and V9 for the muscle genes), so the flagged samples enter all 3 comparisons in GLDS-464_rna_seq_differential_expression_GLbulkRNAseq.csv, and 2 of the 3 meet both clauses for the epithelial genes: 8 of 11 are significant and all 8 have the fold-change sign that the flagged samples' counts give in 'Ground Control' against 'Space Flight' (1,742 significant genes), and 7 of 11, all 7 in that direction, in 'Ground Control' against 'Vivarium Control' (3,455). The muscle genes do not meet the rule in any comparison: 6 of 11 are significant and 4 in that direction in the first, 0 and 0 in the second, and 4 and 0 in 'Space Flight' against 'Vivarium Control' (4,172).

## Where

Study OSD-464, processed table GLDS-464_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv, columns 'RR23_LNG_GC_G8', 'RR23_LNG_FLT_F8' and 'RR23_LNG_VIV_V9' (3 of 28 columns: muscle genes above 0.5%; epithelial genes raised in G8 and V9) and 'RR23_LNG_GC_G1' (muscle 0.12%, epithelial 0.030%). The table has 28 columns for 26 samples: two samples have two technical-replicate columns. The same samples are in the other count tables and in the differential expression table. Muscle genes (11): Myh4, Myh8, Myh1, Myh2, Acta1, Tnnc2, Mybpc1, Ckm, Tnnt3, Mylpf, Atp2a1. Epithelial genes (12; Lor is not a row of NASA's table, so 11 are used): Sprr3, Defb4, Serpinb3a, Hrnr, Dsc1, Cnfn, Krt1, Krt10, Krt14, Krt5, Lor, Flg. The share is the sum of the counts of the genes divided by the sum of all counts of the column. Sample table s_OSD-464.txt, column 'Characteristics[Material Type]', gives 'Left Lung' for all 28 rows.

## What NASA's record says

For Acta1 (ENSMUSG00000031972) the count table gives '106794' in RR23_LNG_GC_G8, '90457' in RR23_LNG_FLT_F8, '70133' in RR23_LNG_VIV_V9 and '32733.29' in RR23_LNG_GC_G1, against a median of 30 over the 28 columns. For Myh4 (ENSMUSG00000057003) it gives '10286.69', '21956.03', '7561.21' and '4021.64' in the same four columns (median 0), and for Sprr3 (ENSMUSG00000045539) '12020', '0', '723' and '8219' (median 0). In the differential expression table, 'Ground Control' against 'Space Flight' gives positive log2 fold changes for the 8 significant epithelial genes (Sprr3 27.40, Defb4 27.04, Serpinb3a 27.02, Hrnr 26.71, Dsc1 25.19, Cnfn 24.16, Flg 6.62, Krt14 2.21), and for the 6 significant muscle genes Myh4 8.02, Myh8 7.30, Myh1 4.28, Acta1 6.30, Tnnc2 7.50 and Mylpf 4.39; 'Ground Control' against 'Vivarium Control' gives positive values for 7 epithelial genes (24.08 to 27.35 for six, Krt14 2.97); 'Space Flight' against 'Vivarium Control' gives negative values for 4 muscle genes (Myh8 -5.40, Acta1 -4.15, Tnnc2 -5.99, Mylpf -2.76) and Flg -4.69. NASA's record gives no flag for any sample.

## What the independent source says

No independent source was used. The comparison is among the 28 columns of NASA's own table; the tissue of the extra reads is inferred from the gene names.

## Counts of samples, each with its measure

Each count states the measure it uses; the three measures are different and the counts must not be compared across them.

| Measure | Threshold | Samples | Names |
|---|---|---|---|
| Share of counted reads in the 11 squamous-epithelium genes (RSEM unnormalised count table) | 0.005% or more | 3 of 28 columns | RR23_LNG_GC_G8 (0.095%), RR23_LNG_GC_G1 (0.030%), RR23_LNG_VIV_V9 (0.0052%); RR23_LNG_FLT_F8 0.0005% |
| Share of counted reads in the 11 skeletal-muscle genes (RSEM unnormalised count table) | 0.5% or more | 3 of 28 columns | RR23_LNG_GC_G8 (0.68%), RR23_LNG_FLT_F8 (0.68%), RR23_LNG_VIV_V9 (0.53%) |
| Share of counted reads in the 11 skeletal-muscle genes (RSEM unnormalised count table) | 0.1% or more | 4 of 28 columns | the 3 above and RR23_LNG_GC_G1 (0.12%) |
| Epithelial genes significant in 'Ground Control' against 'Space Flight' (1,742 significant genes) | adjusted p below 0.05 | 8 of 11 genes; 8 in the direction of the flagged samples' counts | Sprr3, Defb4, Serpinb3a, Hrnr, Dsc1, Cnfn, Krt14, Flg |
| Muscle genes significant in 'Ground Control' against 'Space Flight' | adjusted p below 0.05 | 6 of 11 genes; 4 in the direction | in the direction: Myh1, Acta1, Tnnc2, Mylpf; opposite: Myh4, Myh8 |
| Epithelial genes significant in 'Ground Control' against 'Vivarium Control' (3,455 significant genes) | adjusted p below 0.05 | 7 of 11 genes; 7 in the direction | Sprr3, Defb4, Serpinb3a, Hrnr, Dsc1, Cnfn, Krt14 |
| Muscle genes significant in 'Ground Control' against 'Vivarium Control' | adjusted p below 0.05 | 0 of 11 genes | none |
| Epithelial genes significant in 'Space Flight' against 'Vivarium Control' (4,172 significant genes) | adjusted p below 0.05 | 1 of 11 genes; 1 in the direction | Flg |
| Muscle genes significant in 'Space Flight' against 'Vivarium Control' | adjusted p below 0.05 | 4 of 11 genes; 0 in the direction | opposite: Myh8, Acta1, Tnnc2, Mylpf |

## Where the error is, in our judgement

**The sample as collected by the laboratory.**

Basis: NASA's processed data against the sample's recorded label. The sample table gives the tissue as 'Left Lung' for every sample; the count table of the same study shows squamous-epithelium and muscle genes at the shares above in three columns.

## How we know

The muscle and epithelial reads are in the counts NASA processed, and lung does not express these genes at that level (Acta1: 70,133 to 106,794 in the three columns against a median of 30), so the samples contain muscle and squamous-epithelium RNA or reads. Whether this happened at dissection or in library preparation or sequencing is not known.

## What is built on it

A NASA processed result is built on it: GLDS-464_rna_seq_differential_expression_GLbulkRNAseq.csv includes all 26 samples, and each of its 3 comparisons includes at least one flagged sample. Epithelial genes significant (adjusted p below 0.05), and in the direction of the flagged samples' counts in brackets: 8 of 11 (8) in 'Ground Control' against 'Space Flight', 7 of 11 (7) in 'Ground Control' against 'Vivarium Control' and 1 of 11 (1) in 'Space Flight' against 'Vivarium Control'; muscle genes: 6 of 11 (4), 0 of 11 (0) and 4 of 11 (0). No comparison excludes the flagged samples, so the table cannot show what the same comparisons give without them.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed in part for the muscle genes: they make up 0.53% to 0.68% of counted reads in G8, F8 and V9, below 1% of reads. |
| Blind check | Reported no discrepancy: a separate run of the tool, which was not told what we had found and was asked whether the lung samples contain non-lung tissue, flagged the same three samples at 0.4% to 0.6% muscle by its own rule, judged every sample to be lung and reported no error in the record. |
| Marker genes in NASA's comparisons | In GLDS-464_rna_seq_differential_expression_GLbulkRNAseq.csv, adjusted p below 0.05, with the number in the direction of the flagged samples' counts in brackets: epithelial genes 8 of 11 (8), 7 of 11 (7) and 1 of 11 (1), muscle genes 6 of 11 (4), 0 of 11 (0) and 4 of 11 (0), in 'Ground Control' against 'Space Flight', 'Ground Control' against 'Vivarium Control' and 'Space Flight' against 'Vivarium Control'. Both clauses of the rule are met by the epithelial genes in the first two comparisons (at least 6 of 11 significant and in the direction) and by the muscle genes in none. There is no comparison without the flagged samples to serve as a control. |

## Limits

The muscle genes do not meet the rule in any comparison, and that matters: Myh4 and Myh8 are significant in 'Ground Control' against 'Space Flight' with the sign opposite to the flagged samples' counts, and in 'Space Flight' against 'Vivarium Control' 4 muscle genes are significant with the opposite sign. The log2 fold changes of the significant muscle genes are far from the ratios of the group means in NASA's normalised counts: in 'Ground Control' against 'Space Flight' Acta1 has 6.30 against a ratio of group means of 2.0 (20,418 and 10,063) and Myh4 8.02 against 0.87 (2,042 and 2,348). Each group has 8 or 9 samples, enough for the differential expression processing to replace outlying counts; we do not assert that it did. The epithelial finding rests on small shares (0.095%, 0.030% and 0.0052% of counted reads) and on very few columns: Sprr3, Defb4, Serpinb3a, Hrnr, Dsc1 and Cnfn have counts above zero in only 3 to 5 of the 28 columns (G8, G1 and V9, with 2 to 13 counts in G5 for five of them and 1 count in the second technical replicate of G2 for Serpinb3a) and none in the 10 Space Flight columns, and their log2 fold changes of 24 to 27 are estimates against a group whose counts are all zero. The significance of these six genes therefore comes from the flagged columns themselves, G8 and G1 in 'Ground Control' and V9 in 'Vivarium Control'; this is the evidence of the finding, and it also means that it rests on two or three samples. Krt14 and Flg, the other two significant genes, have counts in 28 and 14 columns and log2 fold changes of 2.21 and 6.62 against Space Flight. Every group of the study holds a flagged sample, so no comparison excludes them and the table cannot separate the effect of these samples from differences between groups. No label is shown to be wrong; the tissue of the extra reads is inferred from gene names.

## Check it yourself

1. Open GLDS-464_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv of OSD-464 (28 columns, 5.8 MB) and find the row ENSMUSG00000031972 (Acta1): RR23_LNG_GC_G8 '106794', RR23_LNG_FLT_F8 '90457', RR23_LNG_VIV_V9 '70133', RR23_LNG_GC_G1 '32733.29'; the median over the 28 columns is 30.
2. In the same file find ENSMUSG00000057003 (Myh4): RR23_LNG_FLT_F8 '21956.03', RR23_LNG_GC_G8 '10286.69', RR23_LNG_VIV_V9 '7561.21'; and ENSMUSG00000045539 (Sprr3): RR23_LNG_GC_G8 '12020', RR23_LNG_GC_G1 '8219', RR23_LNG_VIV_V9 '723'; the median of each is 0.
3. No short check for the counts of significant genes: they need GLDS-464_rna_seq_differential_expression_GLbulkRNAseq.csv (37 MB, 66 columns).

## Correction requested

Samples: RR23_LNG_GC_G8, RR23_LNG_FLT_F8 and RR23_LNG_VIV_V9 (and RR23_LNG_GC_G1, 0.12%), columns of GLDS-464_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv, of the normalised, VST and STAR count tables, of GLDS-464_rna_seq_SampleTable_GLbulkRNAseq.csv (as rows) and of GLDS-464_rna_seq_differential_expression_GLbulkRNAseq.csv. No value is wrong in the tables as such, so we ask for a quality note on these samples. OSDR's sample table has no field for this; we ask for a note in the study description and, if the curators see fit, a comment column in the sample table naming the samples and the rule. The rule to name is the rule for foreign-tissue items (see the glossary). We ask for the note first. Whether to regenerate GLDS-464_rna_seq_differential_expression_GLbulkRNAseq.csv without them is a decision for NASA; each of the three groups would lose one sample.

## Open for the depositing laboratory

At which step muscle and squamous-epithelium RNA entered these lung samples: dissection, library preparation or sequencing. The record gives no dissector and no lane or flow-cell identity.

## Script and evidence

No script for this finding. Evidence sheets: [T13.md](../evidence/third-batch/claims/T13.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
