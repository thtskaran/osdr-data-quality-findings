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

OSD-379 describes all 141 samples as 'Left Lobe of the Liver' and carries no flag on any of them. In NASA's RSEM count table, 12 skeletal-muscle genes make up 1.0% to 5.2% of the counted reads of six samples (GL5, FI17, VL1, VI14, FI16, VI16) and 0.5% to 0.9% of two more (BI16, BL16), against a median of less than 0.001% of counted reads over the 141 samples. How many samples count as affected depends on the measure and the cut-off; the table of counts in this entry gives each count with its measure and threshold. Under the rule for foreign-tissue items (see the glossary) this is a finding. The 8 samples at 0.5% or more enter 75 of the 120 comparisons of GLDS-379_rna_seq_differential_expression_GLbulkRNAseq.csv. In the best, '(Ground Control & ~40 day & On Earth & Upon euthanasia & 10 to 12 week)v(Vivarium Control & 23 day & On Earth & Carcass & 10 to 12 week)' (5,558 significant genes), 12 of the 12 marker genes are significant and all 12 have the fold-change sign that the flagged samples' counts give; 15 of the 75 comparisons meet both clauses.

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
| Share of counted reads in the 12 muscle genes (RSEM unnormalised count table) | 1% or more | 6 of 141 | GL5, FI17, VL1, VI14, FI16, VI16 |
| Share of counted reads in the 12 muscle genes (RSEM unnormalised count table) | 0.5% or more | 8 of 141 | GL5, FI17, VL1, VI14, FI16, VI16, BI16, BL16 |
| Share of counted reads in the 12 muscle genes (RSEM unnormalised count table) | 0.1% or more | 19 of 141 | the 8 above and GL3, FI10, BL2, BL14, FL2, VI19, VI13, BI8, FL8, VL20, VI17 (more than 12 names: the 8 with the largest shares are listed under 0.5%) |
| Estimated fraction of the library that is muscle, from the ratio of muscle marker genes to a tibialis muscle reference (our estimate, not a NASA value; taken from our earlier analysis and not recomputed for this entry) | about 10% (9.8% or more) | 5 of 141 | GL5, FI17, VL1, VI14, FI16 |
| Estimated fraction of the library that is muscle, from the ratio of muscle marker genes to a tibialis muscle reference (our estimate, not a NASA value; taken from our earlier analysis and not recomputed for this entry) | 5% or more | 8 of 141 | GL5, FI17, VL1, VI14, FI16, VI16, BI16, BL16 |
| Estimated fraction of the library that is muscle, from the ratio of muscle marker genes to a tibialis muscle reference (our estimate, not a NASA value; taken from our earlier analysis and not recomputed for this entry) | 1% or more | about 20 of 141 | not listed (more than 12) |
| Raw Acta1 count in the RSEM unnormalised count table | above 10,000 | 17 of 141 | the 8 samples at 0.5% or more and GL3, FI10, BL2, BL14, FL2, VI19, VI13, BI8, FL8 (more than 12 names) |

## Where the error is, in our judgement

**The sample as collected by the laboratory.**

Basis: NASA's processed data against the sample's recorded label.

## How we know

The muscle reads are in the sequencing counts and are raised across all 12 muscle genes (in each of the six samples above 1%, every one of Acta1, Ckm, Myh1, Myh2, Myh4 and Atp2a1 has at least 24,000 counts, against medians of 8 for Acta1 and 3 for Myh4 over all 141 columns). We infer that NASA's processing did not create this pattern in a few libraries only. Whether the muscle RNA entered at dissection or by index hopping on the sequencer is not known: the sample and assay tables give no dissector and no sequencing lane.

## What is built on it

A NASA processed result is built on it: in GLDS-379_rna_seq_differential_expression_GLbulkRNAseq.csv, which includes all 141 samples, the contrast '(Ground Control & 24 day & On Earth & Carcass & 32 week)v(Space Flight & 22 to 23 day & On ISS & Carcass & 32 week)' has 1157 genes with an adjusted p value below 0.05; its flight group contains FI16 and FI17 and its ground group contains no sample above 0.1% of counted reads. The contrast '(Ground Control & 24 day & On Earth & Carcass & 32 week)v(Vivarium Control & 23 day & On Earth & Carcass & 32 week)' has 423 such genes; its vivarium group contains VI14 and VI16 and, at 0.1% to 0.25%, VI13, VI17 and VI19. In both contrasts all 12 muscle genes are among the significant genes. Of the 75 comparisons that the 8 samples enter, 15 meet both clauses of the rule for foreign-tissue items (see the glossary).

## Tests

| Test | Result |
|---|---|
| First check | Confirmed, with a different rule and a set of 14 muscle genes: a sample was flagged when its muscle share was above 0.1% of counted reads and above 10 times the median share. That flagged 20 samples, up to 5.3% of counted reads; 9 of them are above 0.5% and 6 above 1% under that gene set. |
| Blind check | In a blind check, a separate run of the tool, which was not told what we had found, was asked whether liver samples contain non-liver tissue, and found muscle genes in 8 samples at 0.5% or more of reads, including the same six above 1% (GL5, FI17, VL1, VI14, FI16, VI16) and BI16 and BL16, so the counts 6 and 8 agree and the count 20 depends on the rule. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service with a smaller list of 8 muscle genes: 17 of 141 samples exceed 0.1% of counted reads and 10 times the median, and the same eight samples head the ranking (4.37% for GL5 down to 0.44% for BL16); reproduced, with counts that differ from those above because the gene list differs. |

## Limits

No single count of affected samples should be quoted without its measure and threshold; see the table of counts in this entry, where the shares of counted reads (first three rows), our estimate of the muscle fraction (next three rows) and the raw Acta1 count (last row) are kept apart. The first report we sent on 18 December 2026 (finding B2) named five samples (GL5, FI17, FI16, VI14, VL1); they are the row 'about 10%' of the table, and the table shows that the affected set is larger than five. The tissue of the extra reads is inferred from the gene names. In 15 of the 45 comparisons that do not include any of the 8 samples, up to 12 of the 12 genes are also significant (other samples at 0.1% or more and the carcass-against-euthanasia difference contribute), so the differential expression table does not by itself show that these 8 samples cause the significant results.

## Check it yourself

No short check; run the script OSD-379_muscle_transcripts_in_liver.py (the count table has 141 sample columns and about 57,000 rows).

## Correction requested

Samples: the 8 at 0.5% or more of counted reads (GL5, FI17, VL1, VI14, FI16, VI16, BI16, BL16: columns RR8_LVR_GC_LAR_YNG_GL5, RR8_LVR_FLT_ISS-T_OLD_FI17, RR8_LVR_VIV_LAR_YNG_VL1, RR8_LVR_VIV_ISS-T_OLD_VI14, RR8_LVR_FLT_ISS-T_OLD_FI16, RR8_LVR_VIV_ISS-T_OLD_VI16, RR8_LVR_BSL_ISS-T_YNG_BI16, RR8_LVR_BSL_LAR_OLD_BL16 of GLDS-379_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv, of the other count tables and of GLDS-379_rna_seq_differential_expression_GLbulkRNAseq.csv), and the 11 samples between 0.1% and 0.5% named in this entry. No value is wrong in the tables as such, so we ask for a quality note on these samples. OSDR's sample table has no field for this; we ask for a note in the study description and, if the curators see fit, a comment column in the sample table naming the samples and the rule. The samples are those of the first three rows of the table of counts in this entry: share of counted reads in the 12 muscle genes at 0.5% or more (8 samples) and 0.1% or more (19 samples). The rule under which we class the item is the rule for foreign-tissue items (see the glossary). We ask for the note first. Whether to regenerate GLDS-379_rna_seq_differential_expression_GLbulkRNAseq.csv without these samples is a decision for NASA; in the vivarium group of old carcass animals 5 of 8 samples are at 0.1% or more, so a contrast without them cannot be run for that group and the note is the available remedy.

## Open for the depositing laboratory

At which step the muscle RNA entered the liver samples: dissection or sequencing. The record gives no dissector and no lane or flow-cell identity.

## Script and evidence

Script on the live record: [OSD-379_muscle_transcripts_in_liver.py](../../verification-kit/OSD-379_muscle_transcripts_in_liver.py). Evidence sheets: [V1.md](../evidence/fifth-batch/claims/V1.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
