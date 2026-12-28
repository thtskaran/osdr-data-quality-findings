# R2-010, Tag MHU2_F10 is on two rows; six MHU-2 flight gravity labels contradict deposit titles

*Finding R2-010 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

> **Note of 28 December 2026.** We have amended the request in this sheet. Read it together with the amendment in the last section of [CORRECTIONS.md](../../CORRECTIONS.md). This note is about our request, not about a change in NASA's record.

| | |
|---|---|
| Public id | R2-010 |
| Working id (needed only to find the evidence files) | N04 |
| Studies | [OSD-289](https://osdr.nasa.gov/bio/repo/data/studies/OSD-289) |
| Seriousness | 1 |
| Where the error is | Side not determined |
| What is built on it | a NASA processed result |
| Script on the live record | [OSD-289_labels_contradict_depositors_titles.py](../../verification-kit/OSD-289_labels_contradict_depositors_titles.py) |
| Evidence sheets | [N04.md](../evidence/second-batch/y1/claims/N04.md), [LA19.md](../evidence/label-reading/verification_A/claims/LA19.md), [R05.md](../evidence/fourth-batch/claims/R05.md), [S2.md](../evidence/second-batch/x5/claims/S2.md) |

## What is wrong

Two parts. First, the three MHU-2 flight samples (MHU-2 is the second Mouse Habitat Unit mission) that the depositors' sequence records at the DNA Data Bank of Japan (DDBJ) call microgravity (titles 'MHU2_thymus_mg1' to 'MHU2_thymus_mg3') are labelled '1G by centrifugation' in NASA's table, and the three that the same records call artificial gravity (titles 'MHU2_thymus_ag1' to 'MHU2_thymus_ag3') are labelled 'uG'. Second, the tag 'MHU2_F10' is the Source Name of two MHU-2 flight rows, SAMD00185349 and SAMD00185352, which the archive records as two different samples (titles 'MHU2_thymus_mg3' and 'MHU2_thymus_ag3') and NASA places in different gravity groups. The tag is corrected now; the six labels are corrected only after the laboratory's animal sheet shows which side is in error.

## Where

Study OSD-289, sample table s_OSD-289.txt, 6 of 6 MHU-2 flight rows, columns 'Source Name', 'Sample Name', 'Comment[Original Submitted Sample Name]' and 'Factor Value[Altered Gravity]': MHU2_F4 (Mmus_C57-6J_TMS_MHU2_FLT_1G_Rep1, SAMD00185347), MHU2_F5 (Mmus_C57-6J_TMS_MHU2_FLT_1G_Rep2, SAMD00185348), MHU2_F10 (Mmus_C57-6J_TMS_MHU2_FLT_1G_Rep3, SAMD00185349), MHU2_F1 (Mmus_C57-6J_TMS_MHU2_FLT_uG_Rep1, SAMD00185350), MHU2_F2 (Mmus_C57-6J_TMS_MHU2_FLT_uG_Rep2, SAMD00185351), MHU2_F10 (Mmus_C57-6J_TMS_MHU2_FLT_uG_Rep3, SAMD00185352). The duplicated tag is on 2 of these rows, SAMD00185349 and SAMD00185352. The same labels appear in the processed files GLDS-289_rna_seq_SampleTable_GLbulkRNAseq.csv, GLDS-289_rna_seq_contrasts_GLbulkRNAseq.csv and GLDS-289_rna_seq_differential_expression_GLbulkRNAseq.csv, and in the run sheet GLDS-289_rna_seq_bulkRNASeq_v2_runsheet.csv (columns 'Source Name' and 'Factor Value[Altered Gravity]', same six rows, same values, including the tag MHU2_F10 on two rows).

## What NASA's record says

In s_OSD-289.txt, SAMD00185347, SAMD00185348 and SAMD00185349 have 'Factor Value[Altered Gravity]' '1G by centrifugation', and SAMD00185350, SAMD00185351 and SAMD00185352 have 'uG'. The Source Name 'MHU2_F10' is on SAMD00185349 and on SAMD00185352. In s_OSD-238.txt and s_OSD-239.txt, the sister studies for the same mission, MHU2_F10 has 'Factor Value[Altered Gravity]' '1G by centrifugation' and appears once in each. In s_OSD-238.txt, which lists all twelve MHU-2 flight animals F1 to F12, F1, F2, F3, F7, F8 and F9 are 'uG' and F4, F5, F6, F10, F11 and F12 are '1G by centrifugation'; the animals listed in s_OSD-239.txt have the same values.

## What the independent source says

The DDBJ project PRJDB8770, read through the portal of the European Nucleotide Archive (ENA), gives the samples the titles 'MHU2_thymus_mg1' (SAMD00185347), 'MHU2_thymus_mg2' (SAMD00185348), 'MHU2_thymus_mg3' (SAMD00185349), 'MHU2_thymus_ag1' (SAMD00185350), 'MHU2_thymus_ag2' (SAMD00185351) and 'MHU2_thymus_ag3' (SAMD00185352). In the MHU-1 block of the same project NASA's labels follow the titles: SAMD00185341 to SAMD00185343 ('MHU1_thymus_mg1' to 'mg3') are 'uG' and SAMD00185338 to SAMD00185340 ('MHU1_thymus_ag1' to 'ag3') are '1G by centrifugation'. The paper (Horie et al., Scientific Reports 2019, PMID 31882694, PMC6934594) reports that the reduction of cell cycle-regulating genes in the microgravity (MG) groups was 'partially countered by 1 × g exposure' in both missions. Archive records read on 20 December 2026 (UTC).

## Where the error is, in our judgement

**Side not determined.**

Basis: NASA's record against the depositors' record alone.

**Basis note.** Duplicated tag: NASA's own files contradict each other (s_OSD-289.txt against s_OSD-238.txt and s_OSD-239.txt). Six labels: NASA's record against the depositors' DDBJ titles, and the side is not determined. The reference expression signature is the difference between the microgravity and artificial-gravity groups of MHU-1, over the 247 genes with P < 0.01 there. With the six labels exchanged, the difference between the two MHU-2 flight groups correlates with it (r = +0.656), so expression agrees in direction with the exchange; a different 3-against-3 split of the six samples correlates better (r = +0.74), so expression does not single the exchange out and is not counted as a further line.

## How we know

The duplicated tag is in NASA's current file: one animal tag cannot be in two gravity groups, and NASA's OSD-238 and OSD-239 give F10 as one 1G animal. For the six labels, the DDBJ titles are the depositors' own and NASA's labels are the reverse of them for MHU-2 only; the F-numbers may come from the laboratory's animal sheet, which we have not seen. If that sheet assigns F4, F5 and F10 to the tubes of SAMD00185347 to SAMD00185349, the DDBJ titles would be the side in error, so we do not name a side for the six labels.

## What is built on it

A NASA processed result is built on it: GLDS-289_rna_seq_SampleTable_GLbulkRNAseq.csv gives the three '1G' rows one MHU-2 flight group and the three 'uG' rows another (the SampleTable file writes the group names with dots in place of spaces; the contrasts file writes them '(MHU-2 & Space Flight & 1G by centrifugation)' and '(MHU-2 & Space Flight & uG)'). In GLDS-289_rna_seq_contrasts_GLbulkRNAseq.csv, 18 of the 30 contrasts involve one of these two groups, 2 of them both, and the matching columns of the differential expression table use them. If the six labels are exchanged, those contrasts may have the two groups reversed; we have not shown that they are.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. The tag MHU2_F10 is on two rows with different groups, and all six MHU-2 flight labels are the opposite of the group implied by the DDBJ titles. |
| Second, independent check | Confirmed in both parts: the tag F10 is duplicated, and the six labels are exchanged against the DDBJ titles; which of the two F10 rows is the real F10 is not resolved. |
| Defence review | Stands with a caveat. The defence review, a separate run of the tool arguing NASA's side, confirmed the duplicate F10 in the current record and the DDBJ titles, and noted that the laboratory's animal sheet may be the source of the F-numbers and that the exchange rests on the titles plus expression. Its measure was the cell-cycle score: on 17 cell-cycle genes fixed beforehand, the mean score of the three MHU-2 samples NASA calls 'uG' minus that of the three NASA calls '1G' was +1.45, which is the largest of the 20 ways of splitting the six flight samples 3 against 3. In MHU-1, where NASA's labels agree with the titles, the microgravity group scored lower than the artificial-gravity group (-0.43 against +0.07); under NASA's MHU-2 labels the 'uG' samples score higher than the '1G' samples (+0.32 against -1.13), and under the DDBJ titles the direction matches MHU-1. With 3 against 3 the smallest possible P is 0.05, and the test uses the paper's own prediction. |
| Reprocessing with corrected labels | Confirmed, with a caveat. Its measure was the correlation with the MHU-1 signature (the difference between the microgravity and artificial-gravity groups of MHU-1 over the 247 genes with P < 0.01 there). With the labels exchanged, the difference between the two MHU-2 flight groups correlates positively with it (r = +0.656); with NASA's labels r = -0.656. Among the 20 ways of splitting the six samples 3 against 3, the exchange ranks second by this correlation: another split reaches r = +0.74. Expression therefore does not by itself single out the exchange. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service and the ENA run table: all 6 MHU-2 flight rows have the opposite group to their DDBJ title, and the tag MHU2_F10 appears on 2 rows with the groups '1G by centrifugation' and 'uG'. |

## Limits

The duplicated tag is certain: it is in NASA's current s_OSD-289.txt and in the run sheet, and does not depend on any other source. The exchange of the six labels is supported in direction by the DDBJ titles and by expression, but it is not uniquely proven by expression, with three samples per group, and the laboratory's animal sheet may be where the F-numbers came from. A repeated Source Name alone would not be a fault, since NASA's records repeat Source Names in other studies for generic names; the finding rests on the two rows being different samples in the archive with different gravity groups, and on the labels against the DDBJ titles.

## Check it yourself

1. Open s_OSD-289.txt in study OSD-289 and filter column 'Source Name' for 'MHU2_F10': two rows, Sample Name 'Mmus_C57-6J_TMS_MHU2_FLT_1G_Rep3' with 'Factor Value[Altered Gravity]' '1G by centrifugation' and 'Mmus_C57-6J_TMS_MHU2_FLT_uG_Rep3' with 'uG'.
2. Open the DDBJ project PRJDB8770 (through ENA, read-run table, fields sample_alias and sample_title): SAMD00185347 is titled 'MHU2_thymus_mg1' and SAMD00185350 'MHU2_thymus_ag1'.
3. Back in s_OSD-289.txt, find the rows whose 'Comment[Original Submitted Sample Name]' is SAMD00185347 and SAMD00185350: their 'Factor Value[Altered Gravity]' is '1G by centrifugation' and 'uG', the opposite of what the titles 'MHU2_thymus_mg1' (microgravity) and 'MHU2_thymus_ag1' (artificial gravity) imply.

## Correction requested

Requested now, for the duplicated tag only: in s_OSD-289.txt, column 'Source Name', the rows with Sample Name 'Mmus_C57-6J_TMS_MHU2_FLT_1G_Rep3' (SAMD00185349) and 'Mmus_C57-6J_TMS_MHU2_FLT_uG_Rep3' (SAMD00185352) both have 'MHU2_F10'; one of them needs a different tag; make the same change in column 'Source Name' of GLDS-289_rna_seq_bulkRNASeq_v2_runsheet.csv. OSD-238 gives the uG animals as F1, F2, F3, F7, F8 and F9, so the uG row is the likelier one to need a different tag; this is an inference, and the depositors' animal-to-tube sheet would give the right tag. Waits for the laboratory (we ask first for the same sheet): the six labels. If the sheet confirms the DDBJ titles, then in column 'Factor Value[Altered Gravity]' rows SAMD00185347, SAMD00185348 and SAMD00185349 (Sample Name 'Mmus_C57-6J_TMS_MHU2_FLT_1G_Rep1' to 'Rep3'), present '1G by centrifugation', requested 'uG'; rows SAMD00185350, SAMD00185351 and SAMD00185352 (Sample Name 'Mmus_C57-6J_TMS_MHU2_FLT_uG_Rep1' to 'Rep3'), present 'uG', requested '1G by centrifugation'; change the matching 'Sample Name' (_FLT_uG_ and _FLT_1G_) too, make the same changes in GLDS-289_rna_seq_bulkRNASeq_v2_runsheet.csv, and regenerate GLDS-289_rna_seq_SampleTable_GLbulkRNAseq.csv, GLDS-289_rna_seq_contrasts_GLbulkRNAseq.csv and GLDS-289_rna_seq_differential_expression_GLbulkRNAseq.csv. If the sheet confirms NASA's labels, the DDBJ sample titles need the correction instead.

## Open for the depositing laboratory

Which MHU-2 sample is the real F10 (the tag is on two rows), and whether the laboratory's animal sheet is the source of the F-numbers. The assignment of the six flight thymus labels rests on the DDBJ titles and expression, and the laboratory's records can settle it.

## Script and evidence

Script on the live record: [OSD-289_labels_contradict_depositors_titles.py](../../verification-kit/OSD-289_labels_contradict_depositors_titles.py). Evidence sheets: [N04.md](../evidence/second-batch/y1/claims/N04.md), [LA19.md](../evidence/label-reading/verification_A/claims/LA19.md), [R05.md](../evidence/fourth-batch/claims/R05.md), [S2.md](../evidence/second-batch/x5/claims/S2.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
