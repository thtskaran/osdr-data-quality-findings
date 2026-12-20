# R2-015, JSC-1A control group of 8 includes 4 plants that GEO marks as unused in the analyses

*Finding R2-015 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-015 |
| Working id (needed only to find the evidence files) | TP02 |
| Studies | [OSD-476](https://osdr.nasa.gov/bio/repo/data/studies/OSD-476) |
| Seriousness | 1 |
| Where the error is | NASA's record |
| What is built on it | a NASA processed result |
| Script on the live record | [OSD-476_control_group_pools_not_used_plants.py](../../verification-kit/OSD-476_control_group_pools_not_used_plants.py) |
| Evidence sheets | [TP02.md](../evidence/third-batch/plants/claims/TP02.md), [LP23.md](../evidence/label-reading/verification_P/claims/LP23.md), [D2.md](../evidence/third-batch/x7/claims/D2.md) |

## What is wrong

NASA's processed control group 'JSC.1A.lunar.simulant' holds eight plants, and every contrast of lunar regolith against the simulant compares the four plants of an Apollo site with all eight. GEO describes four of them (GSM5691027 to GSM5691030, sample codes P5J4JSC2 to P8J4JSC2) as 'Not included in the processed data spreadsheets (only used Replicates 1-4 for analyses)', and the paper and NASA's own protocol text describe four control plants, one from each of four plates. No single value in NASA's record is wrong, since all eight plants were grown in JSC-1A; the fault is the grouping, which puts four plants the depositors did not use with the four controls the paper used. NASA's sample table carries no trace of the depositors' note.

## Where

Study OSD-476: sample table s_OSD-476.txt, column 'Factor Value[Treatment]' (value 'JSC-1A lunar simulant' on 8 rows); SampleTable file GLDS-476_rna_seq_SampleTable_GLbulkRNAseq.csv, column 'condition' (value 'JSC.1A.lunar.simulant'). Rows: 4 of the 8 samples in the group (the study has 20 samples in all): GSM5691027, GSM5691028, GSM5691029, GSM5691030 (Source Names 'Col-0, Leaves, JSC-1A, replicate 5' to 'Col-0, Leaves, JSC-1A, replicate 8'). The other four members are GSM5691011, GSM5691015, GSM5691019 and GSM5691023. GSM5691024 (Apollo 11 regolith, replicate 4) is not part of this finding and is named only in the question for the laboratory.

## What NASA's record says

All eight rows have Factor Value[Treatment] 'JSC-1A lunar simulant', and GLDS-476_rna_seq_SampleTable_GLbulkRNAseq.csv gives all eight the condition 'JSC.1A.lunar.simulant'. GSM5691027 to GSM5691030 differ from GSM5691011, GSM5691015, GSM5691019 and GSM5691023 only in Parameter Value[Growth Time] and Parameter Value[Age at sample harvest] (21 against 20, with Unit 'day'), in Parameter Value[Number of Leaves at Time of Sample Collection] ('Not Applicable' against counts of 8 to 10) and in Parameter Value[Developmental stage at time of sample collection] ('Not Available' against stages such as 'LP.09 nine leaves visible stage'); no field records the depositors' note or the plates. NASA's protocol text in i_Investigation.txt says: 'Although there were four representative JSC1A plants on each plate, only one of those plants (the plant in position 4 in each plate) was used from each plate for the transcriptome analyses'.

## What the independent source says

GEO series GSE188852, read on 19 December 2026 (UTC): GSM5691027, GSM5691028, GSM5691029 and GSM5691030 have the descriptions 'P5J4JSC2', 'P6J4JSC2', 'P7J4JSC2' and 'P8J4JSC2', each followed by 'Not included in the processed data spreadsheets (only used Replicates 1-4 for analyses)'; GSM5691011, GSM5691015, GSM5691019 and GSM5691023 have 'P1J4JSC1' to 'P4J4JSC1'. The paper (Paul et al. 2022, Commun Biol 5:382, PMID 35552509, PMC9098553) states: 'For the transcriptome analyses, four replicates were used for the control and for each treatment (for JSC-1A, plant #4 from each plate was used) in order to have n = 4 controls for parity to the lunar samples.' The next sentence reads: 'However one of the replicates in Apollo 11 did not provide viable RNA, and so for the transcriptome analyses of Apollo 11 treatment n = 3, while the Apollo 12 and Apollo 17 treatments n = 4.' The authors' by-site spreadsheet on GEO (GSE188852_Ferl_Paul_Lunar-DiffExp-by-Apollo-Site_20211030.xlsx, read on 20 December 2026 (UTC)) labels its contrasts 'L1vsJSC1', 'L2vsJSC1' and 'L3vsJSC1'; 'JSC1' is the ending of the codes of plates 1 to 4 (P1J4JSC1 to P4J4JSC1), while plates 5 to 8 end in 'JSC2'.

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's record against the depositors' record, and a further independent line agrees with the depositors' record.

**Basis note.** The depositors' record is GEO's description of GSM5691027 to GSM5691030 ('only used Replicates 1-4 for analyses'). The further line is NASA's own protocol text, which, like the paper, describes four control plants, one from each of four plates.

## How we know

The depositors' note and the plate codes are in GEO, and NASA's own protocol text describes four control plants; NASA's sample table gives all eight plants the same factor value without the note, and NASA's processing builds groups from factor values. The four OSD-476 plants come from plates outside the four-plate design that the paper and NASA's protocol text describe, they differ from the paper's four controls more than any other division of the eight plants does (second check and defence review), and NASA's fold changes follow them (see 'What is built on it'). In OSD-321 (section 6, working id LP04), by contrast, the archive marks four replicates as unused only to keep the groups the same size, those replicates are not outliers within their groups, and we list that case as a note only.

## What is built on it

A NASA processed result is built on it: the six lunar-against-simulant contrasts of GLDS-476_rna_seq_differential_expression_GLbulkRNAseq.csv and GLDS-476_rna_seq_differential_expression_rRNArm_GLbulkRNAseq.csv ('(Apollo 11 regolith)v(JSC-1A lunar simulant)', the same for Apollo 12 and Apollo 17, and their three reverses) use all eight plants; in both tables 'Group.Mean_(JSC-1A lunar simulant)' equals the mean of the eight. NASA's lunar-against-simulant fold changes therefore follow the extra plants: in the defence review's recomputation from NASA's counts (one method for every choice: a moderated t-test on TMM-normalized log2 counts per million), the fold changes with NASA's eight-plant group correlate 0.63 to 0.80 (by Apollo site) with those against the paper's four controls, and 0.895 to 0.996 with those against each of the other 69 choices of four of the eight plants. We state no change in the number of significant genes, because with the paper's controls that number depends on the statistical model up to tenfold.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. In NASA's counts, plates 5 to 8 against plates 1 to 4 differ in 12,660 genes at adjusted p below 0.05 (a port of DESeq2), against 0, 1, 1, 4 and 167 for five mixed divisions of the same eight plants; the authors' own fold changes in their GEO spreadsheet are reproduced better with plates 1 to 4 as the control than with all eight, for every site. |
| Second, independent check | Confirmed. On a distance measure across the expressed genes, the division of plates 5 to 8 from plates 1 to 4 ranks first of the 35 possible four-against-four divisions (pseudo-F 19.59 against 2.40 for the next). Fold changes recomputed from the per-plant values in the authors' GEO spreadsheet (not from NASA's counts) match the authors' own fold changes with correlations of 0.880, 0.995 and 0.992 (Apollo 11, 12, 17) when plates 1 to 4 are the control, and 0.81, 0.91 and 0.84 when all eight are. The Apollo 11 figure is lower because the paper used three Apollo 11 plants: leaving out GSM5691024 (code P4L12078) gives 0.997, and leaving out any other Apollo 11 plant 0.813 to 0.856. |
| Defence review | Stands with a caveat. By a third method, plates 5 to 8 against plates 1 to 4 is the strongest of the 35 divisions (11,652 genes; next 1). The defence review's objection: the extra plants are real JSC-1A plants, the note is free text, and more controls give more power. The defence review concluded that no change in gene count can be stated, only the composition of the group. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service and GEO: the live group 'JSC.1A.lunar.simulant' has 8 members, and GEO marks exactly GSM5691027 to GSM5691030 'Not included'. Finding reproduced (group membership and GEO descriptions only; the recomputed fold changes are not scripted). |

## Limits

Why plates 5 to 8 differ from plates 1 to 4 is not stated in any public record. GEO's words 'Not included in the processed data spreadsheets' do not match the authors' by-site spreadsheet on GEO, in which the four plants' expression columns appear; the words 'only used Replicates 1-4 for analyses' are borne out by the authors' fold changes (second check). The paper used three Apollo 11 plants, not four; by our recomputation of the authors' fold changes the one left out is GSM5691024, which GEO does not mark and NASA's Apollo 11 group includes. That plant is listed separately among the items not counted in this report, and this entry makes no request about it.

## Check it yourself

1. In GEO (www.ncbi.nlm.nih.gov/geo), open sample GSM5691027: Description 'P5J4JSC2' and 'Not included in the processed data spreadsheets (only used Replicates 1-4 for analyses)'. GSM5691028, GSM5691029 and GSM5691030 read the same with P6, P7 and P8.
2. Open GLDS-476_rna_seq_SampleTable_GLbulkRNAseq.csv in study OSD-476: eight rows have condition 'JSC.1A.lunar.simulant', including GSM5691027 to GSM5691030.
3. In i_Investigation.txt of the same study, the protocol text says one plant 'in position 4 in each plate' was used from each of four plates; a text search of s_OSD-476.txt for 'not included', 'only used' or 'P5J4' finds nothing.

## Correction requested

We ask first for the processed tables, because the pooling has its effect there: in GLDS-476_rna_seq_SampleTable_GLbulkRNAseq.csv, column 'condition', give GSM5691027, GSM5691028, GSM5691029 and GSM5691030 a group of their own (present value 'JSC.1A.lunar.simulant'; for example 'JSC.1A.lunar.simulant.plates.5.to.8'), and regenerate GLDS-476_rna_seq_contrasts_GLbulkRNAseq.csv, GLDS-476_rna_seq_differential_expression_GLbulkRNAseq.csv and GLDS-476_rna_seq_differential_expression_rRNArm_GLbulkRNAseq.csv, so that each Apollo site is compared with GSM5691011, GSM5691015, GSM5691019 and GSM5691023, the paper's four controls. This request concerns the control group only: for Apollo 11 the regenerated tables would still use four plants where the paper used three, and we ask for no change there (see the question for the laboratory). We found no field of NASA's sample table that records which plants the depositors used, so we also ask for a note, worded for example: 'GSM5691027, GSM5691028, GSM5691029 and GSM5691030 (JSC-1A plants 5 to 8, sample codes P5J4JSC2 to P8J4JSC2) are described in GEO as: Not included in the processed data spreadsheets (only used Replicates 1-4 for analyses).' It would go in the Study Description of i_Investigation.txt and, if the curators see fit, in a comment column of s_OSD-476.txt on these four rows.

## Open for the depositing laboratory

What plates 5 to 8 were (sample codes P5J4JSC2 to P8J4JSC2), why they were sequenced, and why their expression differs from plates 1 to 4. Whether GSM5691024 (Apollo 11 regolith, replicate 4, code P4L12078) is the Apollo 11 plant the paper did not use, and if so whether it should be marked as not used, as the four JSC-1A plants of plates 5 to 8 are.

## Script and evidence

Script on the live record: [OSD-476_control_group_pools_not_used_plants.py](../../verification-kit/OSD-476_control_group_pools_not_used_plants.py). Evidence sheets: [TP02.md](../evidence/third-batch/plants/claims/TP02.md), [LP23.md](../evidence/label-reading/verification_P/claims/LP23.md), [D2.md](../evidence/third-batch/x7/claims/D2.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
