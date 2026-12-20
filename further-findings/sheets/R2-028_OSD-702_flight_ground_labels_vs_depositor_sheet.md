# R2-028, OSD-702: 8 of 38 flight/ground labels contradict the depositor's vial and data sheets

*Finding R2-028 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-028 |
| Working id (needed only to find the evidence files) | N12 |
| Studies | [OSD-702](https://osdr.nasa.gov/bio/repo/data/studies/OSD-702) |
| Seriousness | 1 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-702_flight_ground_labels_vs_depositor_sheet.py](../../verification-kit/OSD-702_flight_ground_labels_vs_depositor_sheet.py) |
| Evidence sheets | [N12.md](../evidence/second-batch/y1/claims/N12.md), [S1.md](../evidence/second-batch/x5/claims/S1.md) |

## What is wrong

The OSD-702 sample table has 19 rows labelled 'Space Flight' and 19 labelled 'Ground Control'. NASA's own study description gives 'SF n equals 23; GC n equals 15', and the depositor's two workbooks give 23 flight and 15 ground rows as well. Eight rows, from four animals, carry the opposite group to the one the depositor's workbooks give for the animal.

## Where

Study OSD-702, sample table s_OSD-702.txt, column 'Factor Value[Spaceflight]', 8 of 38 rows: M24QUL2_Trial5_1, M24QUL2_Trial5_2, M24QUL2_Trial5_3, M24QUL2_Trial5_4, M24QUL2_Trial5_5 (Source Name M24), M25QUL2_Trial6_1 (M25), M34QUL2_Trial3_1 (M34) and M40QUL2_Trial6_1 (M40).

## What NASA's record says

In s_OSD-702.txt, the five M24 rows and M25QUL2_Trial6_1 have 'Factor Value[Spaceflight]' 'Ground Control'; M34QUL2_Trial3_1 and M40QUL2_Trial6_1 have 'Space Flight'. The other four rows of M25 (Trial6_2 to Trial6_5) have 'Space Flight', and the other four rows of M34 and of M40 have 'Ground Control'. The table has 19 'Space Flight' and 19 'Ground Control' rows. The study description in i_Investigation.txt says: 'The data from 17 micrographs (SF n equals 23; GC n equals 15)'.

## What the independent source says

The depositor's file LSDS-99_Atomic_Force_Microscopy_Vial Naming.xlsx, column 'Tendon Group', gives the vials 'M24 QU-L2' and 'M25 QU-L2' the group 'SF' and the vials 'M34 QU-L2' and 'M40 QU-L2' the group 'GC'. The depositor's file LSDS-99_Atomic_Force_Microscopy_Master Data Sheet.xlsx, sheet 'Combined Data', column 'Group (SF or GC)', gives the animal identifiers 'M24-QU-L2' and 'M25-QU-L2' the group 'SF' and 'M34-QU-L2' and 'M40-QU-L2' the group 'GC'. Joining the 38 samples of NASA's table LSDS-99_Atomic_Force_Microscopy_Master_Data_Sheet_Combined_Data_TRANSFORMED.csv (which gives each sample name with its micrograph number and average height) to that sheet by micrograph number and average height matches 38 of 38 rows with no duplicate, the animal in each sample name equals the animal in the sheet for 38 of 38 rows, and the sheet's groups give 23 'SF' and 15 'GC' rows. Archive records read on 20 December 2026 (UTC).

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

The sample table disagrees with two files deposited by the laboratory in the same study and with NASA's own count of 23 flight and 15 ground, while the two laboratory files agree with each other and with the animal in each sample name. We have no indication that the laboratory's group assignments are in error.

## What is built on it

No NASA processed table uses this value. The processed table of OSD-702, LSDS-99_Atomic_Force_Microscopy_Master_Data_Sheet_Combined_Data_TRANSFORMED.csv, lists the 38 samples with measurements and no group column. Anyone who groups the measurements by the sample table's 'Factor Value[Spaceflight]' compares 19 against 19 instead of 23 against 15.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. The eight rows carry the labels listed above and the depositor's vial list gives the opposite group for the animals M24, M25, M34 and M40. |
| Second, independent check | Confirmed. A separate run of the tool joined the samples to the depositor's Master Data Sheet (sheet 'Sensitivity Calculations') by trial and micrograph number and found the same eight rows. |
| Defence review | The defence review, a separate run of the tool arguing NASA's side, found the live sample table unchanged, found NASA's own description giving 23 flight and 15 ground against the table's 19 and 19, and found that the corrected labels reproduce 23 and 15; the finding stands, and it found nothing that would change it. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service: 8 of 38 rows disagree with the depositor's vial workbook, animals M24 (5 rows), M25, M34 and M40 (1 row each). |

## Limits

The study description's phrase '17 micrographs' does not match the 38 rows of the table; we read 'SF n equals 23; GC n equals 15' as the counts of those 38 rows, which both depositor workbooks reproduce.

## Check it yourself

1. Open s_OSD-702.txt in study OSD-702 and sort by Source Name: the rows M24QUL2_Trial5_1 to M24QUL2_Trial5_5 all have 'Ground Control' in 'Factor Value[Spaceflight]'.
2. Open LSDS-99_Atomic_Force_Microscopy_Vial Naming.xlsx and find the row 'M24 QU-L2': 'Tendon Group' is 'SF'.
3. Open LSDS-99_Atomic_Force_Microscopy_Master Data Sheet.xlsx, sheet 'Combined Data', and find 'M24-QU-L2': 'Group (SF or GC)' is 'SF'.
4. Count the rows of s_OSD-702.txt by 'Factor Value[Spaceflight]': 19 and 19, against '(SF n equals 23; GC n equals 15)' in i_Investigation.txt.

## Correction requested

In s_OSD-702.txt, column 'Factor Value[Spaceflight]': rows Sample Name M24QUL2_Trial5_1, M24QUL2_Trial5_2, M24QUL2_Trial5_3, M24QUL2_Trial5_4, M24QUL2_Trial5_5 and M25QUL2_Trial6_1, present 'Ground Control', requested 'Space Flight'; rows M34QUL2_Trial3_1 and M40QUL2_Trial6_1, present 'Space Flight', requested 'Ground Control'. The table then has 23 'Space Flight' and 15 'Ground Control' rows, as NASA's study description says. No processed table uses the value, so none needs regeneration; any group comparison of the measurements made from the sample table should be repeated.

## Open for the depositing laboratory

Nothing.

## Script and evidence

Script on the live record: [OSD-702_flight_ground_labels_vs_depositor_sheet.py](../../verification-kit/OSD-702_flight_ground_labels_vs_depositor_sheet.py). Evidence sheets: [N12.md](../evidence/second-batch/y1/claims/N12.md), [S1.md](../evidence/second-batch/x5/claims/S1.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
