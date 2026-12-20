# R2-031, 'Source Name' and 'Has Tech Reps' values are exchanged in all 5 OSD-270 run-sheet rows

*Finding R2-031 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands**.*

| | |
|---|---|
| Public id | R2-031 |
| Working id (needed only to find the evidence files) | N21 |
| Studies | [OSD-270](https://osdr.nasa.gov/bio/repo/data/studies/OSD-270) |
| Seriousness | 2 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-270_run_sheet_source_name_and_tech_reps_exchanged.py](../../verification-kit/OSD-270_run_sheet_source_name_and_tech_reps_exchanged.py) |
| Evidence sheets | [N21.md](../evidence/second-batch/y1/claims/N21.md), [S12.md](../evidence/second-batch/x5/claims/S12.md) |

## What is wrong

In the run sheet, 'Source Name' holds 'False' and 'Has Tech Reps' holds the animal name in every row. The columns are named for the opposite content: 'Source Name' should hold the animal name and 'Has Tech Reps' a True/False value, as NASA's own sample table for OSD-270 and NASA's run sheet for OSD-289 have them. The raw-data links ('read1_path' and 'read2_path') in the same rows name the files of the sample in that row.

## Where

Study OSD-270, run sheet GLDS-270_rna_seq_bulkRNASeq_v2_runsheet.csv, columns 'Source Name' and 'Has Tech Reps'. 5 of 5 rows: RR3_HRT_FLT_F1, RR3_HRT_FLT_F2, RR3_HRT_FLT_F9, RR3_HRT_GC_G7, RR3_HRT_GC_G8.

## What NASA's record says

'Source Name' is 'False' in all 5 rows. In the rows RR3_HRT_FLT_F1, RR3_HRT_FLT_F2, RR3_HRT_FLT_F9, RR3_HRT_GC_G7 and RR3_HRT_GC_G8, in that order, 'Has Tech Reps' is 'RR3_FLT_F1', 'RR3_FLT_F2', 'RR3_FLT_F9', 'RR3_GC_G7' and 'RR3_GC_G8'.

## What the independent source says

The run sheet is a file NASA generates, so there is no independent deposit to compare. NASA's own sample table s_OSD-270.txt gives 'Source Name' as 'RR3_FLT_F1', 'RR3_FLT_F2', 'RR3_FLT_F9', 'RR3_GC_G7' and 'RR3_GC_G8' for the same animals. NASA's run sheet GLDS-289_rna_seq_bulkRNASeq_v2_runsheet.csv has 'Source Name' 'MHU1_AG1' and 'Has Tech Reps' 'False' in its first row.

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

A True/False flag cannot be an animal name, and the animal names in 'Has Tech Reps' are the 'Source Name' values that NASA's own sample table gives for the same five samples. The two columns therefore hold each other's content in all 5 rows.

## What is built on it

No NASA processed table uses this value. A tool that reads 'Has Tech Reps' as a True/False flag or 'Source Name' as the animal key would read this file wrongly.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed: all 5 data rows have 'False' in 'Source Name' and an animal name in 'Has Tech Reps'. |
| Second, independent check | Confirmed for the run sheet: columns exchanged in 5 of 5 rows. A further statement by that check, that sample names sit against wrong animals, was not borne out and is not part of this finding. |
| Script on the live record | Script run on 20 December 2026 (UTC) against NASA's live service: 5 of 5 rows have 'False' in 'Source Name' and an animal name in 'Has Tech Reps'. |

## Limits

None.

## Check it yourself

1. Open GLDS-270_rna_seq_bulkRNASeq_v2_runsheet.csv in a spreadsheet and read columns H ('Source Name') and I ('Has Tech Reps'): H is 'False' in all 5 rows and I holds names such as 'RR3_FLT_F1'.
2. Open s_OSD-270.txt and read 'Source Name' on the rows whose 'Sample Name' is 'RR3_HRT_FLT_F1' and 'RR3_HRT_GC_G7': they are 'RR3_FLT_F1' and 'RR3_GC_G7'.

## Correction requested

In GLDS-270_rna_seq_bulkRNASeq_v2_runsheet.csv, columns 'Source Name' and 'Has Tech Reps', rows keyed by 'Sample Name'. Row RR3_HRT_FLT_F1: 'Source Name' present 'False', requested 'RR3_FLT_F1'; 'Has Tech Reps' present 'RR3_FLT_F1', requested 'False'. Row RR3_HRT_FLT_F2: 'Source Name' present 'False', requested 'RR3_FLT_F2'; 'Has Tech Reps' present 'RR3_FLT_F2', requested 'False'. Row RR3_HRT_FLT_F9: 'Source Name' present 'False', requested 'RR3_FLT_F9'; 'Has Tech Reps' present 'RR3_FLT_F9', requested 'False'. Row RR3_HRT_GC_G7: 'Source Name' present 'False', requested 'RR3_GC_G7'; 'Has Tech Reps' present 'RR3_GC_G7', requested 'False'. Row RR3_HRT_GC_G8: 'Source Name' present 'False', requested 'RR3_GC_G8'; 'Has Tech Reps' present 'RR3_GC_G8', requested 'False'. Then republish the run sheet. No processed table needs regenerating on account of this fault.

## Open for the depositing laboratory

Nothing.

## Script and evidence

Script on the live record: [OSD-270_run_sheet_source_name_and_tech_reps_exchanged.py](../../verification-kit/OSD-270_run_sheet_source_name_and_tech_reps_exchanged.py). Evidence sheets: [N21.md](../evidence/second-batch/y1/claims/N21.md), [S12.md](../evidence/second-batch/x5/claims/S12.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
