# R2-044, Three of 54 colon samples in OSD-247 contain 2.8% to 11.9% pancreatic enzyme transcripts

*Finding R2-044 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-044 |
| Working id (needed only to find the evidence files) | T12 |
| Studies | [OSD-247](https://osdr.nasa.gov/bio/repo/data/studies/OSD-247) |
| Seriousness | 2 |
| Where the error is | The sample as collected by the laboratory |
| What is built on it | a NASA processed result |
| Script on the live record | [OSD-247_pancreas_transcripts_in_colon.py](../../verification-kit/OSD-247_pancreas_transcripts_in_colon.py) |
| Evidence sheets | [T12.md](../evidence/third-batch/claims/T12.md), [C4.md](../evidence/third-batch/x6/claims/C4.md) |

## What is wrong

OSD-247 describes all 54 samples as descending colon and carries no flag on any of them. In NASA's RSEM count table, 12 pancreatic digestive-enzyme genes make up 11.9% of the counted reads of sample F10, 6.3% of B8 and 2.8% of B9, against a median of 0.019% over the 54 samples. A share 150 to 640 times the median indicates pancreatic RNA in these libraries; three further samples (B7, B2, B10) carry 0.19% to 0.36%. The names F10, B8, B9, B7, B2 and B10 here are the short names of the 'LAR' columns; the table also holds 'ISS-T' columns with the same short names (for example Mmus_C57-6T_CLN_BSL_ISS-T_Rep7_B8), whose shares are below 0.04%. Under the rule for foreign-tissue items (see the glossary) this is a finding. Here F10 is in the group 'Space Flight & ~30 day & On Earth & Upon euthanasia' and B8 and B9 are in 'Basal Control & 1 day & On Earth & Upon euthanasia'; they enter 9 of the 15 comparisons of GLDS-247_rna_seq_differential_expression_GLbulkRNAseq.csv (each also listed in reverse). In the best, '(Basal Control & 1 day & On Earth & Upon euthanasia)v(Space Flight & ~60 day & On ISS & Carcass)' (7,163 significant genes), 12 of the 12 marker genes are significant and all 12 have the fold-change sign that the flagged samples' counts give; 7 of the 9 comparisons meet both clauses.

## Where

Study OSD-247, processed table GLDS-247_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv, 3 of 54 sample columns: 'Mmus_C57-6T_CLN_FLT_LAR_Rep10_F10', 'Mmus_C57-6T_CLN_BSL_LAR_Rep7_B8' and 'Mmus_C57-6T_CLN_BSL_LAR_Rep8_B9'; smaller shares in 'Mmus_C57-6T_CLN_BSL_LAR_Rep6_B7' (0.36%), 'Mmus_C57-6T_CLN_BSL_LAR_Rep2_B2' (0.22%) and 'Mmus_C57-6T_CLN_BSL_LAR_Rep9_B10' (0.19%). The share is the sum of the counts of 12 genes (Try4, Try5, Prss2, Ctrb1, Cela1, Cela2a, Cela3b, Cpa1, Cpa2, Pnlip, Reg1, Cpb1) divided by the sum of all counts of the column. Sample table s_OSD-247.txt, column 'Characteristics[Material Type]', gives 'descending colon' for all 54 rows.

## What NASA's record says

The count table gives for the gene Try4 (ENSMUSG00000054106) '434787.25' in F10, '194212.62' in B8 and '124499.58' in B9, and for Ctrb1 (ENSMUSG00000031957) '999805', '459670' and '247847'; the median over the other 51 columns is 5 for Try4 and 9 for Ctrb1. In the nine other flight LAR columns the Try4 counts range from 0 to 2261. In the differential expression table GLDS-247_rna_seq_differential_expression_GLbulkRNAseq.csv, the comparison '(Basal Control & 1 day & On Earth & Upon euthanasia)v(Space Flight & ~60 day & On ISS & Carcass)' has 7,163 genes with an adjusted p value below 0.05, and all 12 pancreatic genes are among them, with adjusted p values from 7.9e-13 (Cpb1) to 9.3e-05 (Cela1). Their log2 fold changes are all positive: Try4 10.84, Try5 11.27, Prss2 9.63, Ctrb1 9.69, Cela1 2.04, Cela2a 9.58, Cela3b 9.06, Cpa1 9.73, Cpa2 5.48, Pnlip 9.87, Reg1 9.63 and Cpb1 8.67. B8 and B9 are in the first group of this comparison; F10 is in neither group. NASA's record gives no flag for any sample.

## What the independent source says

No independent source was used. The comparison is among the 54 samples of NASA's own table: 48 of them have a pancreatic share below 0.1%.

## Where the error is, in our judgement

**The sample as collected by the laboratory.**

Basis: NASA's processed data against the sample's recorded label.

## How we know

The pancreatic reads are in the sequencing counts themselves and are raised in all 12 genes of the list; in 11 of the 12 the median count of the other 51 columns is 52 or less (Cela1, median 11,203, is also expressed in the other colon samples). We infer that NASA's processing did not create this pattern in three libraries only. Whether the RNA came from adjacent tissue at dissection or from the colon contents is not known.

## What is built on it

A NASA processed result is built on it: NASA's differential expression table GLDS-247_rna_seq_differential_expression_GLbulkRNAseq.csv includes F10, B8 and B9. In the comparison '(Basal Control & 1 day & On Earth & Upon euthanasia)v(Space Flight & ~60 day & On ISS & Carcass)' (7,163 significant genes) the basal group contains B8 and B9 and all 12 pancreatic genes are significant with positive log2 fold changes (5.48 to 11.27 for 11 genes, 2.04 for Cela1), that is higher in the basal group, the direction of B8's and B9's counts. Of the 9 comparisons that the samples enter, 7 meet both clauses of the rule for foreign-tissue items (see the glossary).

## Tests

| Test | Result |
|---|---|
| First check | Confirmed: with a 16-gene pancreatic panel, F10, B8 and B9 carry 14.4%, 7.7% and 3.4% of counted reads, against a median of 0.019%. |
| Second, independent check | Confirmed: a separate run of the tool, with a different gene panel and the rule 'above 10 times the median and above 0.1%', flagged F10, B8 and B9 at 15.4%, 8.2% and 3.6% and also B7 and B2 at 0.5% and 0.3%. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service: with the 12-gene list exactly F10, B8 and B9 exceed 1% of counted reads (11.92%, 6.26% and 2.77%), the next sample has 0.36%, and the median is 0.0186%; reproduced. |

## Limits

The share depends on the gene list: it is 11.9%, 6.3% and 2.8% with the 12 genes named here, and 14.4% to 15.4%, 7.7% to 8.2% and 3.4% to 3.6% with the larger panels of the first and second checks. Under every list the same three samples stand out. The 12-gene list includes Cela1, which the other colon samples also express (it gives most of their median share: without Cela1 the median of the 12-gene share is 0.0003%, not 0.019%); without Cela1 the three shares are 10.7%, 5.5% and 2.4%, so the shares above include some normal colon expression of Cela1. In the comparison '(Basal Control & 1 day & On Earth & Upon euthanasia)v(Space Flight & ~30 day & On Earth & Upon euthanasia)' flagged samples sit in both groups (B8 and B9 in the first, F10 in the second); its 7 significant pancreatic genes (Try4, Ctrb1, Cela1, Cela2a, Cpa2, Reg1, Cpb1) run the other way, with log2 fold changes (positive, 1.83 to 6.85) of the sign opposite to the flagged samples' counts and to the difference of group means, so not every comparison follows the flagged samples; in 7 other comparisons, including the 60-day comparison named above in this entry, the significant genes are in the direction of the flagged samples. In 2 of the 6 comparisons that do not include the three samples, up to 8 of the 12 genes are also significant, so the differential expression table does not by itself show that these three samples cause the significant results.

## Check it yourself

No short check; run the script OSD-247_pancreas_transcripts_in_colon.py (the count table has 54 sample columns and about 57,000 rows).

## Correction requested

Samples: Mmus_C57-6T_CLN_FLT_LAR_Rep10_F10, Mmus_C57-6T_CLN_BSL_LAR_Rep7_B8 and Mmus_C57-6T_CLN_BSL_LAR_Rep8_B9 (large share) and, if NASA wishes, Mmus_C57-6T_CLN_BSL_LAR_Rep6_B7, Mmus_C57-6T_CLN_BSL_LAR_Rep2_B2 and Mmus_C57-6T_CLN_BSL_LAR_Rep9_B10 (small share), as columns of GLDS-247_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv and of the other count tables and of GLDS-247_rna_seq_differential_expression_GLbulkRNAseq.csv. No value is wrong in the tables as such, so we ask for a quality note on these samples. OSDR's sample table has no field for this; we ask for a note in the study description and, if the curators see fit, a comment column in the sample table naming the samples and the rule. The samples are the six whose share of counted reads in the 12 genes named in this entry is 0.1% or more; the first three have more than 1%. The rule under which we class the item is the rule for foreign-tissue items (see the glossary). We ask for the note first; whether to regenerate the contrasts that contain these samples without them is a decision for NASA.

## Open for the depositing laboratory

Whether pancreatic tissue or pancreatic secretions entered these samples at dissection or from the colon contents.

## Script and evidence

Script on the live record: [OSD-247_pancreas_transcripts_in_colon.py](../../verification-kit/OSD-247_pancreas_transcripts_in_colon.py). Evidence sheets: [T12.md](../evidence/third-batch/claims/T12.md), [C4.md](../evidence/third-batch/x6/claims/C4.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
