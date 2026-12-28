# R2-012, 8 rows in OSD-561 and OSD-562 record a euthanasia location opposite to the animal's group

*Finding R2-012 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

> **Note of 28 December 2026.** We have amended the request in this sheet. Read it together with the amendment in the last section of [CORRECTIONS.md](../../CORRECTIONS.md). This note is about our request, not about a change in NASA's record.

| | |
|---|---|
| Public id | R2-012 |
| Working id (needed only to find the evidence files) | N53 |
| Studies | [OSD-561](https://osdr.nasa.gov/bio/repo/data/studies/OSD-561), [OSD-562](https://osdr.nasa.gov/bio/repo/data/studies/OSD-562) |
| Seriousness | 1 |
| Where the error is | NASA's record |
| What is built on it | a NASA processed result |
| Script on the live record | [OSD-561_562_euthanasia_location_wrong_for_8_rows.py](../../verification-kit/OSD-561_562_euthanasia_location_wrong_for_8_rows.py) |
| Evidence sheets | [N53.md](../evidence/second-batch/y3/claims/N53.md), [S4.md](../evidence/second-batch/x5/claims/S4.md) |

## What is wrong

In the sample tables of OSD-561 and OSD-562, animals of the on-orbit euthanasia cohort (ISS-T) are recorded 'On Earth' in seven rows (five in OSD-561, two in OSD-562), and one ground control animal is recorded 'On ISS' in OSD-562; together these are the eight rows. NASA's own protocol text for both studies says the ISS-T animals were euthanised on the International Space Station, and the same animals are recorded 'On ISS' in other rows of the two studies (FO11, FO12, FO13 and FO15 in OSD-562, FY10 in OSD-561) and, for FO11, FO13 and FO15, in OSD-580 and OSD-771. NASA's ground controls are animals on Earth, and the same animal GO20 is 'On Earth' in OSD-561. NASA's processed groups are named by this value, so animals from two different cohorts share a group.

## Where

Sample tables s_OSD-561.txt and s_OSD-562.txt, column 'Factor Value[Euthanasia Location]', 8 rows. OSD-561, 5 rows: RRRM2_Cb_FLT_ISS-T_OLD_FO11 (Source Name RRRM-2_FL_ISS_11), RRRM2_Cb_FLT_ISS-T_OLD_FO12 (RRRM-2_FL_ISS_12), RRRM2_Cb_FLT_ISS-T_OLD_FO13 (RRRM-2_FL_ISS_13), RRRM2_Cb_FLT_ISS-T_OLD_FO15 (RRRM-2_FL_ISS_15), RRRM2_Cb_FLT_ISS-T_OLD_FO18 (RRRM-2_FL_ISS_18). OSD-562, 3 rows: RRRM2_HPC_FLT_ISS-T_OLD_FO18 (RRRM-2_FL_ISS_18), RRRM2_HPC_FLT_ISS-T_YNG_FY10 (RRRM-2_FL_ISS_10), RRRM2_HPC_GC_ISS-T_OLD_GO20 (RRRM-2_HGC_ISS_20). The same values give the groups of the processed files GLDS-556_rna_seq_SampleTable_GLbulkRNAseq.csv and GLDS-557_rna_seq_SampleTable_GLbulkRNAseq.csv (column 'condition'); these are the SampleTable files that NASA's file lists carry for OSD-561 and OSD-562, under the names GLDS-556 and GLDS-557.

## What NASA's record says

In s_OSD-561.txt the five old ISS-T flight rows listed above have 'Factor Value[Spaceflight]' 'Space Flight' and 'Factor Value[Euthanasia Location]' 'On Earth' (euthanasia dates 18-Sep-2019 for FO11, FO12, FO13, FO15 and 19-Sep-2019 for FO18), while the five young ISS-T flight rows (FY3, FY4, FY6, FY9, FY10) have 'On ISS'. In s_OSD-562.txt the same animals FO11, FO12, FO13 and FO15 have 'On ISS' with the same dates, FO18 has 'On Earth', FY10 has 'On Earth' (17-Sep-2019) while FY3, FY4, FY6 and FY9 have 'On ISS', and the ground control animal GO20 has 'Ground Control' and 'On ISS' (20-Sep-2019). In s_OSD-561.txt GO20 is 'On Earth' and FY10 is 'On ISS'. The protocol text in i_Investigation.txt of OSD-561 says: 'For ISS terminal (ISS-T) group, mice were anesthetized with ketamine/xylazine and euthanized by means of cardiac puncture blood draw (exsanguination) and double thoracotomy.' and 'The right brain hemisphere was dissected and placed directly in a cryotube and rapidly frozen using the ISS rapid freeze system.' It also says: 'half of the young and old mice (10 old, 10 young) were sacrificed on-orbit after 55-58 days (ISS Terminal, ISS-T), while the other half (10 old, 10 young) were returned live to Earth after 32 days and allowed to recover for 24 days (Live Animal Return, LAR) before sacrifice.' In s_OSD-580.txt and s_OSD-771.txt, FO11, FO13 and FO15 (Source Names RRRM-2_FL_ISS_11, RRRM-2_FL_ISS_13 and RRRM-2_FL_ISS_15) have 'On ISS'.

## What the independent source says

No source outside NASA's records is used. The decisive records are NASA's own: the protocol text of OSD-561, the 'On ISS' values of the same animals in OSD-562, OSD-580 and OSD-771, and the ground control definition (ground controls are on Earth).

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

The values contradict NASA's own protocol text and, for FO11, FO12, FO13, FO15, FY10 and GO20, the record of the same animal in the other of the two studies; for FO11, FO13 and FO15 they also contradict OSD-580 and OSD-771. We have no record from the depositors that settles where these animals were euthanised; the contradiction inside NASA's records is the basis, not an outside deposit.

## What is built on it

A NASA processed result is built on it: In OSD-561, GLDS-556_rna_seq_SampleTable_GLbulkRNAseq.csv (26 samples) puts the four processed old ISS-T flight animals (FO12, FO13, FO15, FO18) with the three old live-return flight animals (FO2, FO3, FO5) in one group, '29 week & Space Flight & On Earth' with 7 samples, and has no '29 week & Space Flight & On ISS' group; 8 of the 20 contrasts in GLDS-556_rna_seq_contrasts_GLbulkRNAseq.csv involve it. In OSD-562, GLDS-557_rna_seq_SampleTable_GLbulkRNAseq.csv (27 samples) has a group '29 week & Ground Control & On ISS' with 1 sample (GO20), and 6 of its 7 groups would change membership under the correction (the groups that contain FO18, FY10 or GO20 as recorded, and the groups that lack them), so each of its 42 contrasts involves at least one of those 6 groups; 12 of the 42 involve the one-sample group. FO11 is not among the processed samples of GLDS-556. We did not show that a gene list changes.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. The eight rows carry the locations listed above; FO11, FO13 and FO15 are 'On ISS' in OSD-580 and OSD-771, and FO11, FO12, FO13 and FO15 are 'On ISS' in OSD-562. |
| Second, independent check | Confirmed. A separate run of the tool found the same rows and the same mixed groups in the processed tables. It also recomputed the differential expression of OSD-561 from NASA's RSEM counts with the groups as NASA built them: the log2 fold changes of three contrasts correlated with NASA's file at 0.93, 0.92 and 0.93. The recomputation of OSD-562 was not completed. |
| Defence review | Stands. The defence review, a separate run of the tool arguing NASA's side, found the same four animals (FO11, FO12, FO13, FO15) 'On Earth' in OSD-561 and 'On ISS' in OSD-562 with the same euthanasia date, and the study text saying that ISS-T animals were killed on orbit; it found nothing that would change the finding except a flight manifest showing the cohort was killed after return. |
| Reprocessing with corrected labels | Could not decide. A route signature (a gene-expression score separating the on-orbit cohort from the live-return cohort) was fixed beforehand on the undisputed samples, with a limit of 25% for its leave-one-out error. In OSD-561 the error was 2 of 7 and only 8 of 15 held-out samples were classified correctly; in OSD-562 the error was 4 of 6 and 18 of 18 held-out samples were classified correctly, but the ISS-T ground controls also scored on the on-orbit side. The signature failed its gate in both studies and separates the cohorts, not the location, so it neither supports nor contradicts the correction. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service: 8 rows (5 in OSD-561, 3 in OSD-562) have a euthanasia location that contradicts the animal's cohort or ground-control group; for FO11, FO13 and FO15 the record in OSD-580 and OSD-771 agrees with the correction. |

## Limits

Expression data cannot separate the ISS-T cohort from the live-return cohort by location, so the finding rests on NASA's protocol text and on the records of the same animals in four NASA studies, not on expression. The animals FO12, FO18, FY10 and GO20 are not in OSD-580 or OSD-771, so for them the evidence is the protocol text and the other rows of the same cohort. The recomputation of differential expression in the second check covered OSD-561 only.

## Check it yourself

1. Open s_OSD-561.txt and find Source Name RRRM-2_FL_ISS_12 (Sample Name RRRM2_Cb_FLT_ISS-T_OLD_FO12): 'Factor Value[Euthanasia Location]' is 'On Earth'.
2. Open s_OSD-562.txt and find the same Source Name (RRRM2_HPC_FLT_ISS-T_OLD_FO12): the value is 'On ISS', with the same euthanasia date 18-Sep-2019.
3. In s_OSD-580.txt find Source Name RRRM-2_FL_ISS_13 (FO13): 'On ISS'; in s_OSD-562.txt find RRRM-2_HGC_ISS_20 (GO20, a ground control): 'On ISS'.
4. Open GLDS-556_rna_seq_SampleTable_GLbulkRNAseq.csv: the group written '29 week & Space Flight & On Earth' in the contrasts file (with dots in place of spaces in this table) contains the four ISS-T animals FO12, FO13, FO15, FO18 together with the three LAR animals FO2, FO3, FO5.

## Correction requested

In s_OSD-561.txt, column 'Factor Value[Euthanasia Location]': rows Sample Name RRRM2_Cb_FLT_ISS-T_OLD_FO11, RRRM2_Cb_FLT_ISS-T_OLD_FO12, RRRM2_Cb_FLT_ISS-T_OLD_FO13, RRRM2_Cb_FLT_ISS-T_OLD_FO15 and RRRM2_Cb_FLT_ISS-T_OLD_FO18, present 'On Earth', requested 'On ISS'. In s_OSD-562.txt, same column: rows RRRM2_HPC_FLT_ISS-T_OLD_FO18 and RRRM2_HPC_FLT_ISS-T_YNG_FY10, present 'On Earth', requested 'On ISS'; row RRRM2_HPC_GC_ISS-T_OLD_GO20, present 'On ISS', requested 'On Earth'. Make the same changes in column 'Factor Value[Euthanasia Location]' of GLDS-556_rna_seq_bulkRNASeq_v2_runsheet.csv and GLDS-557_rna_seq_bulkRNASeq_v2_runsheet.csv, and regenerate the SampleTable, contrasts and differential expression files of GLDS-556 and GLDS-557 (for example GLDS-556_rna_seq_SampleTable_GLbulkRNAseq.csv and GLDS-557_rna_seq_SampleTable_GLbulkRNAseq.csv), and any other processed file built on this field.

## Open for the depositing laboratory

Whether animals FO11, FO12, FO13, FO15 and FO18 and the young animal FY10 were euthanised on orbit or after return; NASA's protocol text says the ISS-T cohort was euthanised on orbit.

## Script and evidence

Script on the live record: [OSD-561_562_euthanasia_location_wrong_for_8_rows.py](../../verification-kit/OSD-561_562_euthanasia_location_wrong_for_8_rows.py). Evidence sheets: [N53.md](../evidence/second-batch/y3/claims/N53.md), [S4.md](../evidence/second-batch/x5/claims/S4.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
