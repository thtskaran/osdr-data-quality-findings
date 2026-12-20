# R2-020, The Time values of two samples, GSM502123 and GSM502332, are exchanged

*Finding R2-020 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands**.*

| | |
|---|---|
| Public id | R2-020 |
| Working id (needed only to find the evidence files) | LA04 |
| Studies | [OSD-128](https://osdr.nasa.gov/bio/repo/data/studies/OSD-128) |
| Seriousness | 1 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-128_time_values_exchanged.py](../../verification-kit/OSD-128_time_values_exchanged.py) |
| Evidence sheets | [LA04.md](../evidence/label-reading/verification_A/claims/LA04.md) |

## What is wrong

In the OSD-128 sample table, sample GSM502123 is named '24h-1g-A' and described as kept for 24 h, but its 'Factor Value[Time]' is '4'. Sample GSM502332 is named '4h-mmg-A' and described as incubated for 4 h, but its 'Factor Value[Time]' is '24'. Of the 48 rows that have a Time value, the other 46 agree with the time in their sample description, and 45 of those also agree with the time in their Source Name (the 46th, Sample Name GSM502988, has the Source Name '4g-mmg-G', where the other names have '4h', and its description and its Time, '4', both say 4 h).

## Where

Study OSD-128, sample table s_OSD-128.txt, column 'Factor Value[Time]' (unit column 'Unit', value 'hour'), 2 of 48 rows with a Time value (the 24 control rows CTR_* have no Time value): Source Name '24h-1g-A' (Sample Name GSM502123) and Source Name '4h-mmg-A' (Sample Name GSM502332).

## What NASA's record says

In s_OSD-128.txt, GSM502123 (Source Name '24h-1g-A') has 'Factor Value[Time]' '4' and 'Comment[Sample Description]' 'PBL of healthy donor A irradiated with gamma-rays (2.0 Gy) in parallel ground conditions (1g) for 24h.' GSM502332 (Source Name '4h-mmg-A') has 'Factor Value[Time]' '24' and 'Comment[Sample Description]' 'PBL of healthy donor A irradiated with gamma-rays (2.0 Gy) and incubated in modelled microgravity (mmg) for 4h.' PBL is peripheral blood lymphocytes, as the GEO series summary says; Gy is the gray, the unit of absorbed dose.

## What the independent source says

Gene Expression Omnibus (GEO) series GSE20120: sample GSM502123 has the title '24h-1g-A' and the source name 'PBL of healthy donor A irradiated with gamma-rays (2.0 Gy) in parallel ground conditions (1g) for 24h.' Sample GSM502332 has the title '4h-mmg-A' and the source name 'PBL of healthy donor A irradiated with gamma-rays (2.0 Gy) and incubated in modelled microgravity (mmg) for 4h.' GEO has no separate time field. Archive records read on 20 December 2026 (UTC).

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

NASA's own Source Name and sample description for each row, and the GEO title and source name, give the same time and disagree only with NASA's Time factor; the 46 other rows with a Time value agree with their sample descriptions.

## What is built on it

No NASA processed table uses this value. The only processed file listed for OSD-128, GLDS-128_microarray_GSE20120_sample_norm.csv, is the depositors' normalized data table (the assay table names it GSE20120_sample_norm.txt) and has no group or Time assignment. Anyone who filters the sample table by Time gets two wrong rows.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. The two rows carry the Time values listed above, and their names, descriptions and GEO titles give the opposite time. |
| Blind check | A separate run of the tool was asked to compare the time factor and gravity group of each of the 72 arrays with the sample title and the GEO record, without being told what we had found. That run reported a discrepancy at these two samples, and the scoring of the blind check rated the answer as agreeing with ours. |
| Defence review | Stands. The defence review, a separate run of the tool arguing NASA's side, found the same two rows in the current record, noted that the other rows with a Time value agree with their names, and found no innocent explanation. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service and GEO: of 47 rows whose Source Name carries a time token (one timed row, Source Name '4g-mmg-G', has no 'h' time token in its name and is not counted by the script), exactly GSM502123 and GSM502332 disagree with their names, and the GEO titles equal the names. |

## Limits

None.

## Check it yourself

1. Open s_OSD-128.txt in study OSD-128 and find Sample Name GSM502123: Source Name '24h-1g-A', 'Factor Value[Time]' '4'.
2. Find Sample Name GSM502332: Source Name '4h-mmg-A', 'Factor Value[Time]' '24'.
3. Open GEO samples GSM502123 and GSM502332: the titles are '24h-1g-A' and '4h-mmg-A', and the source names end 'for 24h.' and 'for 4h.' respectively.

## Correction requested

In s_OSD-128.txt, column 'Factor Value[Time]' (unit column 'Unit', value 'hour'): row Sample Name GSM502123 (Source Name '24h-1g-A'), present '4', requested '24'; row Sample Name GSM502332 (Source Name '4h-mmg-A'), present '24', requested '4'. The requested values are the times already in NASA's own Source Name and 'Comment[Sample Description]' of the same rows. No processed table uses the value, so none needs regeneration.

## Open for the depositing laboratory

Nothing.

## Script and evidence

Script on the live record: [OSD-128_time_values_exchanged.py](../../verification-kit/OSD-128_time_values_exchanged.py). Evidence sheets: [LA04.md](../evidence/label-reading/verification_A/claims/LA04.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
