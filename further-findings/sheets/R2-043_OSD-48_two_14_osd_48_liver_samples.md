# R2-043, Two of 14 OSD-48 liver samples carry skeletal-muscle transcripts at 0.15% and 0.76% of counted reads

*Finding R2-043 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-043 |
| Working id (needed only to find the evidence files) | V2 |
| Studies | [OSD-48](https://osdr.nasa.gov/bio/repo/data/studies/OSD-48) |
| Seriousness | 2 |
| Where the error is | The sample as collected by the laboratory |
| What is built on it | a NASA processed result |
| Evidence sheets | [V2.md](../evidence/fifth-batch/claims/V2.md) |

## What is wrong

OSD-48 gives the tissue of every sample as 'Liver' and NASA's record carries no flag on any of the 14 samples of its RNA-seq tables. In NASA's RSEM count table, 14 skeletal-muscle genes make up 0.76% of the counted reads of Mmus_C57-6J_LVR_GC_I_Rep2_M32 (M32) and 0.15% of Mmus_C57-6J_LVR_FLT_I_Rep1_M21 (M21), against 0.0002% to 0.0004% in the other 12 samples. The fault is that two samples that carry muscle transcripts enter NASA's comparisons without a flag. Under the rule in the glossary this is a finding: M32 (group 'Ground Control & Upon euthanasia') and M21 (group 'Space Flight & Upon euthanasia') enter 5 of the 6 comparisons in GLDS-48_rna_seq_differential_expression_GLbulkRNAseq.csv, and in 4 of those 5, at least 13 of the 14 marker genes are significant (adjusted p below 0.05) with the fold-change sign that the flagged samples' counts give. In the fifth, which contains both samples, none is. The comparisons are listed under 'consequence'.

## Where

Study OSD-48, processed table GLDS-48_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv, columns 'Mmus_C57-6J_LVR_GC_I_Rep2_M32' and 'Mmus_C57-6J_LVR_FLT_I_Rep1_M21'; 2 of 14 sample columns. The same samples are in the other count tables and in the differential expression table. The 14 genes are Acta1, Ckm, Myh1, Myh2, Myh4, Tnnt3, Tnni2, Tnnc2, Mylpf, Myl1, Atp2a1, Pvalb, Actn3, Casq1 (ENSMUSG00000031972 for Acta1, ENSMUSG00000057003 for Myh4). The share is the sum of the counts of the 14 genes divided by the sum of all counts of the column. Sample table s_OSD-48.txt, column 'Characteristics[Material Type]', gives 'Liver' for all 32 rows, including the rows with Source Name 'RR1_GC_M32' (the sample abbreviated M32) and 'RR1_FLT_M21' (M21); 'Factor Value[Dissection Condition]' gives 'Upon euthanasia' for M32 and M21 (and for M31 and M22) and 'Carcass' for the other 10 samples of the RNA-seq tables.

## What NASA's record says

For Acta1 (ENSMUSG00000031972) the count table gives '64177.59' in Mmus_C57-6J_LVR_GC_I_Rep2_M32 and '13343.11' in Mmus_C57-6J_LVR_FLT_I_Rep1_M21, against a median of 12.09 over the 14 columns and at most 22.45 in the other 12. For Myh4 (ENSMUSG00000057003) it gives '6220.66' and '3572.4' (median 1.82, at most 17.54 in the other 12), and for Ttn (ENSMUSG00000051747) '23659' and '5979' (median 8.5, at most 15 in the other 12). NASA's record gives no flag for any sample.

## What the independent source says

No independent source was used. The comparison is among the 14 samples of NASA's own table; the tissue of the extra reads is inferred from the gene names.

## Counts of samples, each with its measure

Each count states the measure it uses; the three measures are different and the counts must not be compared across them.

| Measure | Threshold | Samples | Names |
|---|---|---|---|
| Share of counted reads in the 14 muscle genes (RSEM unnormalized count table) | 0.1% or more | 2 of 14 columns | Mmus_C57-6J_LVR_GC_I_Rep2_M32 (0.76%), Mmus_C57-6J_LVR_FLT_I_Rep1_M21 (0.15%) |
| Raw Acta1 count (RSEM unnormalized count table) | above 10,000 | 2 of 14 columns | Mmus_C57-6J_LVR_GC_I_Rep2_M32, Mmus_C57-6J_LVR_FLT_I_Rep1_M21 |

## Where the error is, in our judgement

**The sample as collected by the laboratory.**

Basis: NASA's processed data against the sample's recorded label.

**Basis note.** The sample table gives the tissue as 'Liver' for every sample; the count table of the same study shows skeletal-muscle genes at 0.76% and 0.15% of counted reads in two columns and at 0.0002% to 0.0004% in the other twelve.

## How we know

The judgement 'Laboratory (sample as collected)' claims that the muscle transcripts are in the reads of these two samples as deposited, which places the fault with the material and not with NASA's record or processing; it does not claim at which step (dissection, library preparation or sequencing) they entered, which the record does not say. The muscle reads are in the counts NASA processed and are raised across all 14 muscle genes (Acta1 64,178 and 13,343 against at most 22.45 in the other 12), and liver does not express these genes at that level, so the samples contain muscle RNA or reads. Whether this happened at dissection or in library preparation or sequencing is not known; the files give no dissector and no sequencing lane.

## What is built on it

A NASA processed result is built on it: GLDS-48_rna_seq_differential_expression_GLbulkRNAseq.csv includes all 14 samples (6 comparisons, each also listed in reverse order in the table). The two comparisons that include M32 and not M21 are '(Ground Control & Carcass)v(Ground Control & Upon euthanasia)' (7,021 significant genes) and '(Ground Control & Upon euthanasia)v(Space Flight & Carcass)' (7,147); in both, all 14 muscle genes are significant (adjusted p below 0.05). The two that include M21 and not M32 are '(Ground Control & Carcass)v(Space Flight & Upon euthanasia)' (6,233) and '(Space Flight & Carcass)v(Space Flight & Upon euthanasia)' (6,264); in both, 13 of the 14 are. Direction: in a comparison 'A v B' a positive log2 fold change means that the gene is higher in A. We call a significant gene 'in the direction of the flagged samples' counts' when its sign is positive if the flagged sample is in A and negative if it is in B. In each of these four comparisons every significant marker gene is in that direction. '(Ground Control & Carcass)v(Space Flight & Carcass)' (635 significant genes) includes neither sample and has none of the 14 significant; '(Ground Control & Upon euthanasia)v(Space Flight & Upon euthanasia)' (65), which includes both, has none.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed in part: muscle genes make up 0.76% of counted reads in M32 and 0.15% in M21; M21 is just above 0.1% of counted reads. |
| Blind check | Agreed: a separate run of the tool, which was not told what we had found, found M32 clearly and M21 raised. |
| Marker genes in NASA's comparisons | In GLDS-48_rna_seq_differential_expression_GLbulkRNAseq.csv, adjusted p below 0.05: all 14 genes in the 2 comparisons that include M32 and not M21, 13 of 14 in the 2 that include M21 and not M32, 0 of 14 in the comparison that includes both ('Ground Control & Upon euthanasia' against 'Space Flight & Upon euthanasia', 65 significant genes) and 0 of 14 in the comparison that includes neither (635 significant genes). In the 4 comparisons with significant marker genes, every significant gene has the fold-change sign that the flagged samples' counts give (direction defined under consequence), so 4 of the 5 comparisons the samples enter meet both clauses of the rule. |

## Limits

The two samples are in 'Upon euthanasia' groups of 2 samples each, and every comparison between an 'Upon euthanasia' and a 'Carcass' group has 6,233 to 7,147 significant genes. The comparison without the samples ('Carcass' against 'Carcass') lacks that difference, so the differential expression table does not by itself separate the effect of M32 and M21 from the difference between dissection conditions. M21 is just above 0.1% of counted reads. That both samples are in 'Upon euthanasia' groups (2 of 4 samples, against 0 of the 10 'Carcass' samples) is suggestive, not shown. The tissue of the extra reads is inferred from gene names.

## Check it yourself

1. Open GLDS-48_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv of OSD-48 (14 columns, 3.4 MB) and find the row ENSMUSG00000031972 (Acta1): Mmus_C57-6J_LVR_GC_I_Rep2_M32 '64177.59', Mmus_C57-6J_LVR_FLT_I_Rep1_M21 '13343.11'; no other column is above 22.45 and the median is 12.09.
2. In the same file find ENSMUSG00000057003 (Myh4): '6220.66' in M32 and '3572.4' in M21, at most 17.54 elsewhere; and ENSMUSG00000051747 (Ttn): '23659' and '5979', at most 15 elsewhere.
3. Open s_OSD-48.txt of OSD-48: for both samples 'Characteristics[Material Type]' is 'Liver'.
4. Open GLDS-48_rna_seq_differential_expression_GLbulkRNAseq.csv (36 MB, 80 columns; a spreadsheet program can filter it) and find the rows whose 'SYMBOL' is one of the 14 genes named under "Where". In the column 'Adj.p.value_(Ground Control & Carcass)v(Ground Control & Upon euthanasia)' all 14 are below 0.05 (the largest is 0.0015, for Actn3), and in 'Log2fc_(Ground Control & Carcass)v(Ground Control & Upon euthanasia)' all 14 are negative (-5.5 to -11.3), that is higher in the second group, which holds M32.

## Correction requested

Samples: Mmus_C57-6J_LVR_GC_I_Rep2_M32 and Mmus_C57-6J_LVR_FLT_I_Rep1_M21 (the rows with Source Name 'RR1_GC_M32' and 'RR1_FLT_M21' of s_OSD-48.txt), as columns of GLDS-48_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv, of the normalized, VST and STAR count tables and of GLDS-48_rna_seq_differential_expression_GLbulkRNAseq.csv, and as rows of GLDS-48_rna_seq_SampleTable_GLbulkRNAseq.csv. The fault is that two samples that carry skeletal-muscle transcripts enter NASA's comparisons without a flag; no single value in the tables is wrong, so we ask for a quality note. We found no field for such a note in the sample table s_OSD-48.txt, so we ask for it in the Study Description of OSD-48 (i_Investigation.txt) and, if NASA's curators see fit, in a new comment column of s_OSD-48.txt on those two rows. Proposed wording: 'Samples Mmus_C57-6J_LVR_GC_I_Rep2_M32 and Mmus_C57-6J_LVR_FLT_I_Rep1_M21 carry skeletal-muscle transcripts (0.76% and 0.15% of counted reads in 14 muscle marker genes, against 0.0002% to 0.0004% in the other 12 liver samples); the tissue label Liver is unchanged.' Whether to regenerate GLDS-48_rna_seq_differential_expression_GLbulkRNAseq.csv without them is a decision for NASA; each 'Upon euthanasia' group of 2 samples would be left with one sample.

## Open for the depositing laboratory

At which step muscle RNA entered these two liver samples: dissection, library preparation or sequencing. The record gives no dissector and no lane or flow-cell identity.

## Script and evidence

No script for this finding. Evidence sheets: [V2.md](../evidence/fifth-batch/claims/V2.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
