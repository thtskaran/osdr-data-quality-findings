# R2-004, Two OSD-455 samples carry a neighbour's array file; their processed columns are exact copies

*Finding R2-004 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-004 |
| Working id (needed only to find the evidence files) | A04 |
| Studies | [OSD-455](https://osdr.nasa.gov/bio/repo/data/studies/OSD-455) |
| Seriousness | 1 |
| Where the error is | NASA's record |
| What is built on it | a NASA processed result |
| Script on the live record | [OSD-455_two_processed_columns_copy_a_neighbour.py](../../verification-kit/OSD-455_two_processed_columns_copy_a_neighbour.py) |
| Evidence sheets | [A04.md](../evidence/fourth-batch/claims/A04.md), [LB21.md](../evidence/label-reading/verification_B/claims/LB21.md), [E6.md](../evidence/fourth-batch-x8/claims/E6.md) |

## What is wrong

NASA lists the same array file for two pairs of samples (GSM3537692 and GSM3537693; GSM3537707 and GSM3537708), and in NASA's normalized expression table the column of the second sample of each pair is identical to the column of the first in every row. The Gene Expression Omnibus (GEO) gives each of the four samples its own file. GSM3537708 belongs to a different time group (3 day) than the sample whose profile it carries (2 day).

## Where

Study OSD-455. Run sheet GLDS-455_array_microarray_v0_runsheet.csv and assay table a_OSD-455_transcription-profiling_dna-microarray_agilent.txt, column 'Array Data File Name' (run sheet; the columns 'Array Data File Path' and 'Comment[Array Data File Name]' of the run sheet carry the same names) or 'Array Data File' (assay table); normalized expression table GLDS-455_array_normalized_expression_GLmicroarray.csv, columns 'GSM3537692', 'GSM3537693', 'GSM3537707' and 'GSM3537708'. 2 of 248 samples: GSM3537693 and GSM3537708. Identity of the columns confirmed on 44,397 of 44,397 rows of the table.

## What NASA's record says

Run sheet and assay table: sample GSM3537693 (Source Name 'Day2 3Gy rep11') has file 'GLDS-455_microarray_GSM3537692_S_252665510220_S01_GE1_107_Sep09_1_3_2D_3Gy_9_.txt.gz', the file of GSM3537692 ('Day2 3Gy rep9'); sample GSM3537708 ('Day3 10Gy rep5', Factor Value[Time of Sample Collection after Treatment] '3 day') has 'GLDS-455_microarray_GSM3537707_S_252665510284_S01_GE1_107_Sep09_1_3_2D_10Gy_14_.txt.gz', the file of GSM3537707 ('Day2 10Gy rep14', '2 day'). Normalized expression table: the value in column 'GSM3537693' equals the value in column 'GSM3537692', and 'GSM3537708' equals 'GSM3537707', as text, in 44,397 of 44,397 rows.

## What the independent source says

GEO sample records, read on 20 December 2026 (UTC). GSM3537693 (title 'Day2 3Gy rep11') has its own supplementary file 'GSM3537693_S_252665510220_S01_GE1_107_Sep09_1_4_2D_3Gy_11_.txt.gz'; GSM3537692 (title 'Day2 3Gy rep9') has 'GSM3537692_S_252665510220_S01_GE1_107_Sep09_1_3_2D_3Gy_9_.txt.gz'. GSM3537708 (title 'Day3 10Gy rep5') has 'GSM3537708_S_252665510191_S01_GE1_107_Sep09_1_1_3D_10Gy_5_.txt.gz'; GSM3537707 (title 'Day2 10Gy rep14') has 'GSM3537707_S_252665510284_S01_GE1_107_Sep09_1_3_2D_10Gy_14_.txt.gz'.

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

GEO lists a separate file for each of the four samples, and the file names of GSM3537693 and GSM3537708 carry their own group and replicate labels ('2D_3Gy_11' and '3D_10Gy_5'), whereas NASA names one file twice. The archive could in principle be the side in error only if two samples had been scanned from one array, which GEO's distinct file names do not suggest.

## What is built on it

A NASA processed result is built on it: in GLDS-455_array_normalized_expression_GLmicroarray.csv the columns 'GSM3537693' and 'GSM3537708' hold the values of 'GSM3537692' and 'GSM3537707' (identical in 44,397 of 44,397 rows). GLDS-455_array_SampleTable_GLmicroarray.csv puts GSM3537708 in the group '(Cesium-137 gamma radiation & 10 gray & 3 day)', and its column holds the values of a 2 day sample. Contrasts in GLDS-455_array_contrasts_GLmicroarray.csv that include the groups '(Cesium-137 gamma radiation & 3 gray & 2 day)' or '(Cesium-137 gamma radiation & 10 gray & 3 day)' may therefore use these columns in the differential expression table GLDS-455_array_differential_expression_GLmicroarray.csv (2.4 GB); we did not open that table and did not recompute any comparison.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. The run sheet names one file for each of two pairs of samples (2 file names used twice among 248 rows), and in the first 2,500 rows of the normalized expression table that this check read, the two columns equal their neighbours in every row (the whole table is read in the checks below). |
| Second, independent check | Confirmed. The duplicated file names and the identical columns were found again, and GSM3537708 lies in a different time group ('3 day') from the sample whose column it carries ('2 day'). |
| Defence review | Stands. No objection found: two files are listed twice and the columns are equal. |
| Reprocessing with corrected labels | Confirmed. Prediction written before the computation: the two columns are copies, the samples' own files differ, and GSM3537708's own array is a day 3 profile. Result: the two NASA columns are identical in each pair (largest difference 0); the rank correlation between the own GEO files is 0.93 for GSM3537692 and GSM3537693 and 0.81 for GSM3537707 and GSM3537708. A day score trained on the undisputed day 2 and day 3 arrays (positive means day 3; mean +6.4 for day 3 arrays and -7.25 for day 2 arrays; leave-one-out error 16 of 96 arrays, 17%) gives +6.7 for the own GEO file of GSM3537708 and -28.7 for NASA's column 'GSM3537708'. |
| Script on the live record | Script run on 20 December 2026 (UTC) against NASA's live service and the archive: 2 file names used twice among 248 rows, and both column pairs equal in all 44,397 rows of the table (the script reads as many rows as its time allowance of 150 seconds permits; on this run it read the whole table). |

## Limits

The differential expression table (2.4 GB) was not opened and no comparison was recomputed, so the contrasts named under 'What is built on it' are named from the contrasts file and not tested. In the reprocessing test the own GEO files are on a different scale from NASA's table, so a rank mapping was used to place the file of GSM3537708 on the day score (leave-one-out error 17%); that line supports the finding, and the identity of the columns does not depend on it.

## Check it yourself

1. In study OSD-455 open GLDS-455_array_microarray_v0_runsheet.csv and find the rows with 'Sample Name' GSM3537692 and GSM3537693: in columns 'Array Data File Name' and 'Comment[Array Data File Name]' both name 'GLDS-455_microarray_GSM3537692_S_252665510220_S01_GE1_107_Sep09_1_3_2D_3Gy_9_.txt.gz'.
2. In the same file find GSM3537707 and GSM3537708: both name 'GLDS-455_microarray_GSM3537707_S_252665510284_S01_GE1_107_Sep09_1_3_2D_10Gy_14_.txt.gz', while 'Factor Value[Time of Sample Collection after Treatment]' is '2 day' for GSM3537707 and '3 day' for GSM3537708.
3. On GEO open GSM3537693 and GSM3537708: each has its own supplementary file, with '1_4_2D_3Gy_11_' and '1_1_3D_10Gy_5_' in the name.
4. No short check for the identical columns of the normalized expression table (204 MB; 248 sample columns plus 10 annotation columns); run the script OSD-455_two_processed_columns_copy_a_neighbour.py.

## Correction requested

Rows are keyed by 'Sample Name'. In GLDS-455_array_microarray_v0_runsheet.csv, columns 'Array Data File Name', 'Array Data File Path' (the part after 'file=') and 'Comment[Array Data File Name]', and in a_OSD-455_transcription-profiling_dna-microarray_agilent.txt column 'Array Data File': row GSM3537693, present 'GLDS-455_microarray_GSM3537692_S_252665510220_S01_GE1_107_Sep09_1_3_2D_3Gy_9_.txt.gz', requested 'GLDS-455_microarray_GSM3537693_S_252665510220_S01_GE1_107_Sep09_1_4_2D_3Gy_11_.txt.gz'; row GSM3537708, present 'GLDS-455_microarray_GSM3537707_S_252665510284_S01_GE1_107_Sep09_1_3_2D_10Gy_14_.txt.gz', requested 'GLDS-455_microarray_GSM3537708_S_252665510191_S01_GE1_107_Sep09_1_1_3D_10Gy_5_.txt.gz' (NASA's naming pattern 'GLDS-455_microarray_' plus GEO's file name; NASA may hold the files under another exact name). Then regenerate GLDS-455_array_normalized_expression_GLmicroarray.csv and GLDS-455_array_differential_expression_GLmicroarray.csv so that columns 'GSM3537693' and 'GSM3537708' come from those files. GLDS-455_array_SampleTable_GLmicroarray.csv and GLDS-455_array_contrasts_GLmicroarray.csv do not change.

## Open for the depositing laboratory

Nothing.

## Script and evidence

Script on the live record: [OSD-455_two_processed_columns_copy_a_neighbour.py](../../verification-kit/OSD-455_two_processed_columns_copy_a_neighbour.py). Evidence sheets: [A04.md](../evidence/fourth-batch/claims/A04.md), [LB21.md](../evidence/label-reading/verification_B/claims/LB21.md), [E6.md](../evidence/fourth-batch-x8/claims/E6.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
