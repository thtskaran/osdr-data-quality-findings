# R2-027, Flown microgravity mouse MHU1_MG6 is labelled '1G on Earth' in Altered Gravity

*Finding R2-027 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-027 |
| Working id (needed only to find the evidence files) | N01 |
| Studies | [OSD-532](https://osdr.nasa.gov/bio/repo/data/studies/OSD-532) |
| Seriousness | 1 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-532_flown_animal_recorded_1G_on_Earth.py](../../verification-kit/OSD-532_flown_animal_recorded_1G_on_Earth.py) |
| Evidence sheets | [N01.md](../evidence/second-batch/y1/claims/N01.md), [R06.md](../evidence/fourth-batch/claims/R06.md), [S3.md](../evidence/second-batch/x5/claims/S3.md) |

## What is wrong

In the OSD-532 sample table, mouse MHU1_MG6 has 'Factor Value[Spaceflight]' 'Space Flight' and 'Factor Value[Altered Gravity]' '1G on Earth'. The other five MG (microgravity) mice have 'uG', and a flown mouse is recorded as '1G by centrifugation' or 'uG', not '1G on Earth', elsewhere in the table. The depositors' GEO record gives this mouse the treatment 'Microgravity'.

## Where

Study OSD-532, sample table s_OSD-532.txt, column 'Factor Value[Altered Gravity]', 1 of 17 rows (1 of the 6 MG rows): Source Name MHU1_MG6, Sample Name GSM6594654.

## What NASA's record says

In s_OSD-532.txt, MHU1_MG6 (GSM6594654) has 'Factor Value[Spaceflight]' 'Space Flight' and 'Factor Value[Altered Gravity]' '1G on Earth'. MHU1_MG1 to MHU1_MG5 (GSM6594649 to GSM6594653) have 'Space Flight' and 'uG'. MHU1_AG1 to MHU1_AG6 (AG, artificial gravity; GSM6594643 to GSM6594648) have 'Space Flight' and '1G by centrifugation'. MHU1_GC1 to MHU1_GC5 (GSM6594655 to GSM6594659) have 'Ground Control' and '1G on Earth'.

## What the independent source says

Gene Expression Omnibus (GEO) series GSE213808: sample GSM6594654 has the title 'MG_6', the characteristic 'treatment: Microgravity' and the description 'TGB_022_12'. GSM6594649 to GSM6594653 are 'MG_1' to 'MG_5' with 'treatment: Microgravity'. The depositors' workbook of the study, GLDS-532_rna-seq_GSE213808_TGB_022_3group_N6_totalcount_quantilenormalized.xlsx, has the columns 'MG - TGB_022_12 (GE) - Expression values', 'MG - TGB_022_12 (GE) - Normalized expression values' and 'MG - TGB_022_12 (GE) - Transformed values', so it lists this sample in its MG group. GEO lists a file of the same name without the 'GLDS-532_rna-seq_' prefix, GSE213808_TGB_022_3group_N6_totalcount_quantilenormalized.xlsx, as a supplementary file of series GSE213808. Archive records read on 20 December 2026 (UTC).

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

NASA's own Source Name 'MHU1_MG6' and its own 'Factor Value[Spaceflight]' 'Space Flight' for the row agree with the depositors' record, and a flown animal cannot have the value '1G on Earth' that NASA uses for its ground controls. We found no source that gives this animal a different treatment.

## What is built on it

No NASA processed table uses this value. The live file list of OSD-532 holds the metadata archive, raw read files, a raw-read quality report and the depositors' workbook; the only group comparisons are the depositors' own, in that workbook.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. MHU1_MG6 is the only one of the six MG rows with a value other than 'uG', and its GEO treatment is 'Microgravity'. |
| Second, independent check | Confirmed. A separate run of the tool found the same row and the same GEO treatment. |
| Defence review | Stands with a caveat. The defence review, a separate run of the tool arguing NASA's side, found the sample name 'MG_6', the GEO treatment 'Microgravity' and 'Space Flight' in the same row, and noted that no NASA-computed result uses the value, so that seriousness 1 is overstated. We keep seriousness 1 because the scale counts a sample recorded in the wrong group or condition, as MHU1_MG6 is here (a flown microgravity mouse recorded as '1G on Earth'), whether or not a NASA processed result uses the value. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service and GEO: of the 17 rows, only MHU1_MG6 of the six MG animals disagrees with GEO (NASA '1G on Earth', GEO microgravity). |

## Limits

No NASA-computed result uses the value, so the fault is in the metadata only. Expression data cannot decide a single sample in this study of cell-free RNA from plasma: a leave-one-out classification of the 17 samples was correct for 10 of 12 samples (microgravity against artificial gravity), 7 of 11 (microgravity against ground control) and 7 of 11 (artificial gravity against ground control). The finding rests on NASA's own row (Source Name 'MHU1_MG6' with 'Space Flight'), on the GEO record and on the depositors' workbook.

## Check it yourself

1. Open s_OSD-532.txt in study OSD-532 and read the row MHU1_MG6 (GSM6594654): 'Factor Value[Spaceflight]' 'Space Flight', 'Factor Value[Altered Gravity]' '1G on Earth'.
2. Compare the row MHU1_MG5 (GSM6594653): 'Space Flight' and 'uG'.
3. Open GEO sample GSM6594654: the title is 'MG_6' and the characteristic is 'treatment: Microgravity'.

## Correction requested

In s_OSD-532.txt, column 'Factor Value[Altered Gravity]': row Sample Name GSM6594654 (Source Name MHU1_MG6), present '1G on Earth', requested 'uG', the value of the other five MG rows. NASA's Open Science Data Repository (OSDR) lists no processed table for OSD-532, so none needs regeneration.

## Open for the depositing laboratory

Nothing.

## Script and evidence

Script on the live record: [OSD-532_flown_animal_recorded_1G_on_Earth.py](../../verification-kit/OSD-532_flown_animal_recorded_1G_on_Earth.py). Evidence sheets: [N01.md](../evidence/second-batch/y1/claims/N01.md), [R06.md](../evidence/fourth-batch/claims/R06.md), [S3.md](../evidence/second-batch/x5/claims/S3.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
