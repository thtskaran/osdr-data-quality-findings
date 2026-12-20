# R2-052, 28 of 80 dissection dates in OSD-254 carry year 2020 or 2021 instead of 2019

*Finding R2-052 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-052 |
| Working id (needed only to find the evidence files) | N35 |
| Studies | [OSD-254](https://osdr.nasa.gov/bio/repo/data/studies/OSD-254) |
| Seriousness | 2 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-254_dissection_dates_in_wrong_year.py](../../verification-kit/OSD-254_dissection_dates_in_wrong_year.py) |
| Evidence sheets | [N35.md](../evidence/second-batch/y2/claims/N35.md), [S9.md](../evidence/second-batch/x5/claims/S9.md) |

## What is wrong

In s_OSD-254.txt, 28 of 80 rows give Comment[BSP Dissection Date] in the year 2020 (7 rows) or 2021 (21 rows); the other 52 rows give 2019. The study's own text says the dissections were completed in February 2019, its public release date is 08-Nov-2019, and 27 of the 28 animals appear in OSD-253 with the same day and month in 2019.

## Where

Study OSD-254, sample table s_OSD-254.txt, column 'Comment[BSP Dissection Date]', 28 of 80 rows. Source Names: B17, B18, B19, B20, F14, F15, F16, F17, F18, F19, F20, GC11, GC13, GC15, GC16, GC17, GC18, GC19, GC20, V9, V10, V13, V15, V16, V17, V18, V19, V20. Values: '06-Feb-2021' (21 rows), '05-Feb-2020' (4 rows: F14, GC11, GC13, V13), '04-Feb-2020' (2 rows: V9, V10), '06-Feb-2020' (1 row: B17). The sample names of the 28 rows are listed in the table of affected rows in the repository, further-findings/tables/R2-052_OSD-254_dissection_dates.csv.

## What NASA's record says

s_OSD-254.txt gives the 28 values above. The other 52 rows give '01-Feb-2019' (16 rows), '04-Feb-2019' (18 rows) and '05-Feb-2019' (18 rows). The investigation file i_Investigation1.txt of OSD-254 says 'Dissections for tissues from all experimental groups were completed at Northwestern University by the PI groups along with NASA's Biospecimen Sharing Program in February 2019.' and gives 'Study Submission Date' '21-Oct-2019' and 'Study Public Release Date' '08-Nov-2019'. In s_OSD-253.txt, column 'Comment[BSP Dissection Date]', 27 of the 28 animals (all except GC11) have the same day and month in 2019; for example B18 is '06-Feb-2019' in OSD-253 and '06-Feb-2021' in OSD-254.

## What the independent source says

No source outside NASA's records gives these dissection dates. The comparison is with NASA's own OSD-253, which lists the same Source Names, and with the study text above. The match with OSD-253 is by Source Name: the two tables share 77 Source Names, and 'Factor Value[Strain]' agrees in all 77; 27 of the 28 affected Source Names are among them.

## Table of the affected rows

One row for each affected row of NASA's file: the row key, the column, the present value and the requested value. The same table is in [tables/R2-052_OSD-254_dissection_dates.csv](../tables/R2-052_OSD-254_dissection_dates.csv).

| row_key_sample_name | source_name | study | file | column | present_value | requested_value | value_in_OSD-253_for_the_same_source_name |
|---|---|---|---|---|---|---|---|
| Mmus_C57-6J_SKN_BSL_0days_Rep9_B17 | B17 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 06-Feb-2020 | 06-Feb-2019 | 06-Feb-2019 |
| Mmus_C57-6J_SKN_BSL_0days_Rep10_B19 | B19 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 06-Feb-2021 | 06-Feb-2019 | 06-Feb-2019 |
| Mmus_C57-6J_SKN_FLT_25days_Rep5_F17 | F17 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 06-Feb-2021 | 06-Feb-2019 | 06-Feb-2019 |
| Mmus_C57-6J_SKN_FLT_75days_Rep4_F15 | F15 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 06-Feb-2021 | 06-Feb-2019 | 06-Feb-2019 |
| Mmus_C57-6J_SKN_FLT_75days_Rep5_F19 | F19 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 06-Feb-2021 | 06-Feb-2019 | 06-Feb-2019 |
| Mmus_C57-6J_SKN_GC_25days_Rep4_G13 | GC13 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 05-Feb-2020 | 05-Feb-2019 | 05-Feb-2019 |
| Mmus_C57-6J_SKN_GC_25days_Rep5_G17 | GC17 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 06-Feb-2021 | 06-Feb-2019 | 06-Feb-2019 |
| Mmus_C57-6J_SKN_GC_75days_Rep3_G15 | GC15 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 06-Feb-2021 | 06-Feb-2019 | 06-Feb-2019 |
| Mmus_C57-6J_SKN_GC_75days_Rep4_G11 | GC11 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 05-Feb-2020 | 05-Feb-2019 | (animal not in OSD-253) |
| Mmus_C57-6J_SKN_GC_75days_Rep5_G19 | GC19 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 06-Feb-2021 | 06-Feb-2019 | 06-Feb-2019 |
| Mmus_C57-6J_SKN_VIV_25days_Rep3_V9 | V9 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 04-Feb-2020 | 04-Feb-2019 | 04-Feb-2019 |
| Mmus_C57-6J_SKN_VIV_25days_Rep4_V13 | V13 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 05-Feb-2020 | 05-Feb-2019 | 05-Feb-2019 |
| Mmus_C57-6J_SKN_VIV_25days_Rep5_V17 | V17 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 06-Feb-2021 | 06-Feb-2019 | 06-Feb-2019 |
| Mmus_C57-6J_SKN_VIV_75days_Rep4_V15 | V15 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 06-Feb-2021 | 06-Feb-2019 | 06-Feb-2019 |
| Mmus_C57-6J_SKN_VIV_75days_Rep5_V19 | V19 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 06-Feb-2021 | 06-Feb-2019 | 06-Feb-2019 |
| Mmus_C3H-HeJ_SKN_BSL_0days_Rep9_B18 | B18 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 06-Feb-2021 | 06-Feb-2019 | 06-Feb-2019 |
| Mmus_C3H-HeJ_SKN_BSL_0days_Rep10_B20 | B20 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 06-Feb-2021 | 06-Feb-2019 | 06-Feb-2019 |
| Mmus_C3H-HeJ_SKN_FLT_25days_Rep4_F14 | F14 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 05-Feb-2020 | 05-Feb-2019 | 05-Feb-2019 |
| Mmus_C3H-HeJ_SKN_FLT_25days_Rep5_F18 | F18 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 06-Feb-2021 | 06-Feb-2019 | 06-Feb-2019 |
| Mmus_C3H-HeJ_SKN_FLT_75days_Rep4_F16 | F16 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 06-Feb-2021 | 06-Feb-2019 | 06-Feb-2019 |
| Mmus_C3H-HeJ_SKN_FLT_75days_Rep5_F20 | F20 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 06-Feb-2021 | 06-Feb-2019 | 06-Feb-2019 |
| Mmus_C3H-HeJ_SKN_GC_25days_Rep5_G18 | GC18 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 06-Feb-2021 | 06-Feb-2019 | 06-Feb-2019 |
| Mmus_C3H-HeJ_SKN_GC_75days_Rep4_G16 | GC16 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 06-Feb-2021 | 06-Feb-2019 | 06-Feb-2019 |
| Mmus_C3H-HeJ_SKN_GC_75days_Rep5_G20 | GC20 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 06-Feb-2021 | 06-Feb-2019 | 06-Feb-2019 |
| Mmus_C3H-HeJ_SKN_VIV_25days_Rep3_V10 | V10 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 04-Feb-2020 | 04-Feb-2019 | 04-Feb-2019 |
| Mmus_C3H-HeJ_SKN_VIV_25days_Rep5_V18 | V18 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 06-Feb-2021 | 06-Feb-2019 | 06-Feb-2019 |
| Mmus_C3H-HeJ_SKN_VIV_75days_Rep4_V16 | V16 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 06-Feb-2021 | 06-Feb-2019 | 06-Feb-2019 |
| Mmus_C3H-HeJ_SKN_VIV_75days_Rep5_V20 | V20 | OSD-254 | s_OSD-254.txt | Comment[BSP Dissection Date] | 06-Feb-2021 | 06-Feb-2019 | 06-Feb-2019 |

Table file: [R2-052_OSD-254_dissection_dates.csv](../tables/R2-052_OSD-254_dissection_dates.csv)

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

The values contradict the study's own text, which gives February 2019, and the dissection dates that OSD-253 gives for the same animals; every value that can be compared equals the OSD-253 value with the year changed. We cannot see whether the error arose at NASA or in the file NASA received.

## What is built on it

No NASA processed table uses this value.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. 28 of 80 rows have the year 2020 or 2021, and every comparable row in OSD-253 has the same day and month in 2019. |
| Second, independent check | Confirmed: a separate run of the tool found the same 28 rows (21 in 2021, 7 in 2020) and the same match with OSD-253. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service: 28 of 80 rows have a year other than 2019, 27 of them are in OSD-253, and in all 27 OSD-253 gives the same day and month in 2019; reproduced. |

## Limits

GC11 is not in OSD-253, so its year rests on the pattern of the other 27 rows and on the study text. OSD-253 contains other dates in 2021 ('28-Jul-2021', '29-Jul-2021') in its 35 rows named 'GCRerun_' (a separate ground-control rerun group that OSD-254 does not contain), which fall after OSD-253's public release on 08-Nov-2019; a date after the release therefore does not by itself show an error, and for the 28 rows the evidence is the study text and OSD-253's dates for the same animals. The 'GCRerun_' dates are not part of this finding.

## Check it yourself

1. Open s_OSD-254.txt and sort the column 'Comment[BSP Dissection Date]': 7 rows end in 2020 and 21 rows end in 2021, for example B18 '06-Feb-2021'.
2. Open s_OSD-253.txt and read the same column for Source Name 'B18': '06-Feb-2019'.
3. Open i_Investigation1.txt of OSD-254 and read 'Study Public Release Date' ('08-Nov-2019') and the sentence ending 'in February 2019'.

## Correction requested

In s_OSD-254.txt, column 'Comment[BSP Dissection Date]', change the year to 2019 in the 28 rows below, keeping day and month (row key: Source Name). '06-Feb-2021' to '06-Feb-2019' in B18, B19, B20, F15, F16, F17, F18, F19, F20, GC15, GC16, GC17, GC18, GC19, GC20, V15, V16, V17, V18, V19 and V20 (21 rows); '05-Feb-2020' to '05-Feb-2019' in F14, GC11, GC13 and V13; '04-Feb-2020' to '04-Feb-2019' in V9 and V10; '06-Feb-2020' to '06-Feb-2019' in B17. For 27 of the 28 rows OSD-253 gives the 2019 date; for GC11, which is not in OSD-253, the 2019 date rests on the pattern of the other rows and on the study text, so we ask NASA to confirm it against its own dissection records. The 28 rows are also listed in further-findings/tables/R2-052_OSD-254_dissection_dates.csv. No processed table needs to be regenerated.

## Open for the depositing laboratory

Nothing.

## Script and evidence

Script on the live record: [OSD-254_dissection_dates_in_wrong_year.py](../../verification-kit/OSD-254_dissection_dates_in_wrong_year.py). Evidence sheets: [N35.md](../evidence/second-batch/y2/claims/N35.md), [S9.md](../evidence/second-batch/x5/claims/S9.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
