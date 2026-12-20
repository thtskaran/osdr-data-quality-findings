# R2-045, At least eight of 141 OSD-379 liver samples contain skeletal-muscle transcripts; six exceed 1% of counted reads

*Finding R2-045 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-045 |
| Working id (needed only to find the evidence files) | V1 |
| Studies | [OSD-379](https://osdr.nasa.gov/bio/repo/data/studies/OSD-379) |
| Seriousness | 2 |
| Where the error is | The sample as collected by the laboratory |
| What is built on it | a NASA processed result |
| Script on the live record | [OSD-379_muscle_transcripts_in_liver.py](../../verification-kit/OSD-379_muscle_transcripts_in_liver.py) |
| Evidence sheets | [V1.md](../evidence/fifth-batch/claims/V1.md) |

## What is wrong

OSD-379 describes all 141 samples as 'Left Lobe of the Liver' and carries no flag on any of them. In NASA's RSEM count table, 12 skeletal-muscle genes make up 1.0% to 5.2% of the counted reads of six samples (GL5, FI17, VL1, VI14, FI16, VI16) and 0.5% to 0.9% of two more (BI16, BL16), against a median of less than 0.001% of counted reads over the 141 samples. The short names are the ends of the column names given under "Where"; the codes LAR (live animal return) and ISS-T (ISS terminal) in the column names are the study description's terms. How many samples count as affected depends on the measure and the cut-off; the table of counts in this entry gives each count with its measure and threshold. The fault is that samples that carry muscle transcripts enter NASA's comparisons without a flag. Under the rule in the glossary this is a finding: the 8 samples at 0.5% or more enter 75 of the 120 comparisons of GLDS-379_rna_seq_differential_expression_GLbulkRNAseq.csv, and in 15 of those 75 at least 6 of the 12 marker genes are significant (adjusted p below 0.05) with the fold-change sign that the flagged samples' counts give. Two of the 15 are given under 'consequence'.

## Where

Study OSD-379, processed table GLDS-379_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv, 8 of 141 sample columns at 0.5% or more: RR8_LVR_GC_LAR_YNG_GL5 (5.22%), RR8_LVR_FLT_ISS-T_OLD_FI17 (2.02%), RR8_LVR_VIV_LAR_YNG_VL1 (1.60%), RR8_LVR_VIV_ISS-T_OLD_VI14 (1.33%), RR8_LVR_FLT_ISS-T_OLD_FI16 (1.17%), RR8_LVR_VIV_ISS-T_OLD_VI16 (1.04%), RR8_LVR_BSL_ISS-T_YNG_BI16 (0.93%), RR8_LVR_BSL_LAR_OLD_BL16 (0.55%). Eleven more columns lie between 0.1% and 0.5%: GL3, FI10, BL2, BL14, FL2, VI19, VI13, BI8, FL8, VL20 and VI17. The share is the sum of the counts of 12 genes (Acta1, Ckm, Myh1, Myh2, Myh4, Myl1, Mylpf, Tnnt3, Tnni2, Tnnc2, Actn3, Atp2a1) divided by the sum of all counts of the column. Sample table s_OSD-379.txt, column 'Characteristics[Material Type]', gives 'Left Lobe of the Liver' for all 141 rows.

## What NASA's record says

For Acta1 (ENSMUSG00000031972) the count table gives a median of 8 over the 141 columns and '444721.77' in GL5, '150877.34' in FI17, '149494.65' in VL1, '118713.82' in VI14, '132047.58' in FI16 and '81027.86' in VI16. For Myh4 (ENSMUSG00000057003) it gives a median of 3 and '287111.09', '138367.38', '55056.49', '38714.41', '95470.57' and '33683.81' in the same six columns. In the differential expression table GLDS-379_rna_seq_differential_expression_GLbulkRNAseq.csv, the contrast '(Ground Control & 24 day & On Earth & Carcass & 32 week)v(Space Flight & 22 to 23 day & On ISS & Carcass & 32 week)' has 1157 genes with an adjusted p value below 0.05, and all 12 muscle genes are among them; in '(Ground Control & 24 day & On Earth & Carcass & 32 week)v(Vivarium Control & 23 day & On Earth & Carcass & 32 week)' 423 genes pass and all 12 muscle genes are among them. NASA's record gives no flag for any sample.

## What the independent source says

No independent source was used. The comparison is among the 141 samples of NASA's own table: 122 of them have a muscle-gene share below 0.1%, and the counts of 6, 8 and 19 samples in this entry are cuts of the same ranking at 1%, 0.5% and 0.1%.

## Counts of samples, each with its measure

Each count states the measure it uses; the three measures are different and the counts must not be compared across them.

| Measure | Threshold | Samples | Names |
|---|---|---|---|
| Share of counted reads in the 12 muscle genes (RSEM unnormalized count table) | 1% or more | 6 of 141 | GL5, FI17, VL1, VI14, FI16, VI16 |
| Share of counted reads in the 12 muscle genes (RSEM unnormalized count table) | 0.5% or more | 8 of 141 | GL5, FI17, VL1, VI14, FI16, VI16, BI16, BL16 |
| Share of counted reads in the 12 muscle genes (RSEM unnormalized count table) | 0.1% or more | 19 of 141 | the 8 above and GL3, FI10, BL2, BL14, FL2, VI19, VI13, BI8, FL8, VL20 and VI17 (the 11 more are listed under "Where") |
| Raw Acta1 count in the RSEM unnormalized count table | above 10,000 | 17 of 141 | the 8 samples at 0.5% or more and GL3, FI10, BL2, BL14, FL2, VI19, VI13, BI8, FL8 (more than 12 names) |

## Where the error is, in our judgement

**The sample as collected by the laboratory.**

Basis: NASA's processed data against the sample's recorded label.

## How we know

The judgement 'Laboratory (sample as collected)' claims that the muscle transcripts are in the reads of these samples as deposited, which places the fault with the material and not with NASA's record or processing; it does not claim at which step (dissection, library preparation or sequencing) they entered, which the record does not say. The muscle reads are in the sequencing counts and are raised across all 12 muscle genes (in each of the six samples above 1%, every one of Acta1, Ckm, Myh1, Myh2, Myh4 and Atp2a1 has at least 24,000 counts, against medians of 8 for Acta1 and 3 for Myh4 over all 141 columns). We infer that NASA's processing did not create the pattern: it is confined to a few libraries and present in the raw counts. Whether the muscle RNA entered at dissection, in library preparation or in sequencing is not known: the sample and assay tables give no dissector and no sequencing lane.

## What is built on it

A NASA processed result is built on it: GLDS-379_rna_seq_differential_expression_GLbulkRNAseq.csv includes all 141 samples. Direction: in a comparison 'A v B' a positive log2 fold change means that the gene is higher in A, and a significant gene is 'in the direction of the flagged samples' counts' when its sign is positive if the flagged samples are in A and negative if they are in B. The contrast '(Ground Control & 24 day & On Earth & Carcass & 32 week)v(Space Flight & 22 to 23 day & On ISS & Carcass & 32 week)' has 1157 genes with an adjusted p value below 0.05; its flight group contains FI16 and FI17 and its ground group contains no sample above 0.1% of counted reads. The contrast '(Ground Control & 24 day & On Earth & Carcass & 32 week)v(Vivarium Control & 23 day & On Earth & Carcass & 32 week)' has 423 such genes; its vivarium group contains VI14 and VI16 and, at 0.1% to 0.25%, VI13, VI17 and VI19. In both contrasts all 12 muscle genes are among the significant genes and all 12 are in the direction of the flagged samples' counts. Of the 75 comparisons that the 8 samples enter, 15 meet both clauses of the rule in the glossary. These two contrasts are examples, chosen because their ground group holds no sample at 0.1% or more of counted reads; they are not the ones with the most significant genes.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed, with a different rule and a set of 14 muscle genes: a sample was flagged when its muscle share was above 0.1% of counted reads and above 10 times the median share. That flagged 20 samples, up to 5.3% of counted reads; 9 of them are above 0.5% and 6 above 1% under that gene set. |
| Blind check | In a blind check, a separate run of the tool, which was not told what we had found, was asked whether liver samples contain non-liver tissue, and found muscle genes in 8 samples at 0.5% or more of reads, including the same six above 1% (GL5, FI17, VL1, VI14, FI16, VI16) and BI16 and BL16, so its counts 6 and 8 agree with this entry's; the count 20 comes from the first check's rule (see the key under caveat). |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service with a smaller list of 8 muscle genes: 17 of 141 samples exceed 0.1% of counted reads and 10 times the median, and the same eight samples head the ranking (4.37% for GL5 down to 0.44% for BL16); reproduced, with counts that differ from those above because the gene list differs. |

## Limits

No single count of affected samples should be quoted without its measure and threshold. Key to the counts in this entry: 6, 8 and 19 are cuts at 1%, 0.5% and 0.1% of counted reads in the 12 genes; 20 is the first check's count (14 genes, above 0.1% of counted reads and above 10 times the median); 17 is the count of the script on the live record (8 genes, the same rule as the first check); the differences come from the gene list and the cut-off. See the table of counts in this entry, where the shares of counted reads (first three rows) and the raw Acta1 count (last row) are kept apart. The first report we sent on 18 December 2026 (finding B2) named five samples (GL5, FI17, FI16, VI14, VL1); all five are among the six samples at 1% or more in the table of counts (5.22%, 2.02%, 1.60%, 1.33% and 1.17% of counted reads), and the table shows that the affected set is larger than five. The percentages of muscle that the first report printed beside them were estimates; this entry does not use them. The tissue of the extra reads is inferred from the gene names. In 15 of the 45 comparisons that do not include any of the 8 samples, up to 12 of the 12 genes are also significant (other samples at 0.1% or more and the carcass-against-euthanasia difference contribute), so the differential expression table does not by itself show that these 8 samples cause the significant results.

## Check it yourself

1. Open GLDS-379_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv of OSD-379 (141 sample columns, about 57,000 rows) and find the row ENSMUSG00000031972 (Acta1): RR8_LVR_GC_LAR_YNG_GL5 '444721.77', RR8_LVR_FLT_ISS-T_OLD_FI17 '150877.34', RR8_LVR_VIV_LAR_YNG_VL1 '149494.65', RR8_LVR_VIV_ISS-T_OLD_VI14 '118713.82', RR8_LVR_FLT_ISS-T_OLD_FI16 '132047.58', RR8_LVR_VIV_ISS-T_OLD_VI16 '81027.86'; the median over the 141 columns is 8.
2. In the same file find ENSMUSG00000057003 (Myh4): '287111.09', '138367.38', '55056.49', '38714.41', '95470.57' and '33683.81' in the same six columns; the median is 3.
3. Open GLDS-379_rna_seq_differential_expression_GLbulkRNAseq.csv (about 57,000 rows) and find the rows whose 'SYMBOL' is one of the 12 genes named under "Where". In the column 'Adj.p.value_(Ground Control & 24 day & On Earth & Carcass & 32 week)v(Space Flight & 22 to 23 day & On ISS & Carcass & 32 week)' all 12 are below 0.05, and in 'Log2fc_(Ground Control & 24 day & On Earth & Carcass & 32 week)v(Space Flight & 22 to 23 day & On ISS & Carcass & 32 week)' all 12 are negative (-7.99 to -12.35), that is higher in the second group, which holds FI16 and FI17.
4. The shares of counted reads need the script: run OSD-379_muscle_transcripts_in_liver.py.

## Correction requested

Samples: the 8 at 0.5% or more of counted reads (GL5, FI17, VL1, VI14, FI16, VI16, BI16, BL16: columns RR8_LVR_GC_LAR_YNG_GL5, RR8_LVR_FLT_ISS-T_OLD_FI17, RR8_LVR_VIV_LAR_YNG_VL1, RR8_LVR_VIV_ISS-T_OLD_VI14, RR8_LVR_FLT_ISS-T_OLD_FI16, RR8_LVR_VIV_ISS-T_OLD_VI16, RR8_LVR_BSL_ISS-T_YNG_BI16, RR8_LVR_BSL_LAR_OLD_BL16 of GLDS-379_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv, of the other count tables and of GLDS-379_rna_seq_differential_expression_GLbulkRNAseq.csv), and the 11 samples between 0.1% and 0.5% named under "Where" (their rows in s_OSD-379.txt are those whose Sample Name ends in the short name). The fault is that samples that carry skeletal-muscle transcripts enter NASA's comparisons without a flag; no single value in the tables is wrong, so we ask for a quality note. We found no field for such a note in the sample table s_OSD-379.txt, so we ask for it in the Study Description of OSD-379 (i_Investigation.txt) and, if NASA's curators see fit, in a new comment column of s_OSD-379.txt on those rows. Proposed wording: 'The liver samples whose Sample Name ends in GL5, FI17, VL1, VI14, FI16, VI16, BI16 and BL16 carry skeletal-muscle transcripts (0.5% to 5.2% of counted reads in 12 muscle marker genes, against a median below 0.001%), and 11 more samples carry 0.1% to 0.5%; the tissue label Left Lobe of the Liver is unchanged.' The samples are those of the first three rows of the table of counts in this entry: share of counted reads in the 12 muscle genes at 0.5% or more (8 samples) and 0.1% or more (19 samples). We ask for the note first. Whether to regenerate GLDS-379_rna_seq_differential_expression_GLbulkRNAseq.csv without these samples is a decision for NASA; in the vivarium group of old carcass animals 5 of 8 samples are at 0.1% or more, so a contrast without them would rest on 3 of 8 samples for that group.

## Open for the depositing laboratory

At which step the muscle RNA entered the liver samples: dissection, library preparation or sequencing. The record gives no dissector and no lane or flow-cell identity.

## Script and evidence

Script on the live record: [OSD-379_muscle_transcripts_in_liver.py](../../verification-kit/OSD-379_muscle_transcripts_in_liver.py). Evidence sheets: [V1.md](../evidence/fifth-batch/claims/V1.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
