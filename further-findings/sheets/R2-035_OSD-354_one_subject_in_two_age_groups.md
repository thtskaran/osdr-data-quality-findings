# R2-035, Subject A584 of OSD-354 is in two age groups, '18-39' and '40-60'

*Finding R2-035 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

> **Note of 28 December 2026.** We have amended the request in this sheet. Read it together with the amendment in the last section of [CORRECTIONS.md](../../CORRECTIONS.md). This note is about our request, not about a change in NASA's record.

| | |
|---|---|
| Public id | R2-035 |
| Working id (needed only to find the evidence files) | LA35 |
| Studies | [OSD-354](https://osdr.nasa.gov/bio/repo/data/studies/OSD-354) |
| Seriousness | 2 |
| Where the error is | The original deposit, copied by NASA |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-354_one_subject_in_two_age_groups.py](../../verification-kit/OSD-354_one_subject_in_two_age_groups.py) |
| Evidence sheets | [LA35.md](../evidence/label-reading/verification_A/claims/LA35.md) |

## What is wrong

The two samples of subject A584, taken before and after training, are placed in different age groups by NASA's sample table, in the columns 'Characteristics[developmental stage]' and 'Factor Value[Age]': 'Young Adult' and '18-39' for the post-training sample, 'Middle Adult' and '40-60' for the pre-training sample. One person cannot be in both groups, and here the sample taken later (day 56) is in a younger age group than the sample taken earlier (day 0). The original deposit of the pre-training sample (GSM2793249) gives 'middle aged adult'. A smaller fault in the same table: for subject C600 the developmental stage says 'Middle Adult' while the age factor says '18-39'.

## Where

Study OSD-354, sample table s_OSD-354.txt, columns 'Characteristics[developmental stage]' and 'Factor Value[Age]'. A584: 2 of 230 rows, 'Sample Name' GSM4716101 (Source Name 'A584_post') and 'Sample Name' GSM4716231 (Source Name 'A584'), both with 'Characteristics[Study Subject]' 'A584'. C600: 1 of 230 rows, GSM4716215.

## What NASA's record says

GSM4716101 (A584_post, 'day 56'): 'Young Adult', '18-39'. GSM4716231 (A584, 'day 0'): 'Middle Adult', '40-60'. GSM4716215 (C600): 'Characteristics[developmental stage]' 'Middle Adult', 'Factor Value[Age]' '18-39'.

## What the independent source says

Read on 20 December 2026 (UTC). Gene Expression Omnibus (GEO) GSM4716101: 'age group: young adult'. GEO GSM4716231 (title 'A584', 'training status: PRE'): 'age group: middle aged adult'. The original deposit GSM2793249 ('In vivo human muscle [A584]', series GSE104235), listed by GEO as alternative to GSM4716231: 'developmental stage: middle aged adult'. GEO GSM4716215: 'age group: young adult'; its original deposit GSM2793622 ('In vivo human muscle [C600]'): 'developmental stage: young adult'.

## Where the error is, in our judgement

**The original deposit, copied by NASA.**

Basis: NASA's own files contradict each other.

## How we know

For A584, NASA's values for both samples equal the GEO values for the same samples, so the contradiction is in the deposit as NASA copied it. Which A584 sample is wrong is open. The original deposit of the pre-training sample says 'middle aged adult', which suggests that the value of the post-training sample is the wrong one; this is our inference. The judgement above is for A584. For C600 the deposit and NASA's age factor agree and only NASA's stage cell differs, so that smaller fault is in NASA's table alone.

## What is built on it

No NASA processed table uses this value. The study files are raw CEL files with the ISA archive. A user who groups by age puts one subject's two samples in different groups.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed: A584 is the only one of 171 subjects recorded in two age groups ('18-39' and '40-60'), and GEO records the post-training sample as young adult. |
| Blind check | Confirmed in part by a blind check (a separate run of the tool that was not told our finding). The blind check agreed on the C600 stage cell and on the contradiction for A584, but could not say which of GSM4716101 and GSM4716231 has the wrong age group. |
| Script on the live record | Script run on 20 December 2026 (UTC) against NASA's live service and the archive: A584 is the only subject in two age groups and GEO's record of GSM4716101 says 'young adult'. |

## Limits

Which of the two A584 samples carries the wrong age group is not settled by the files we compared. We name GSM4716101 as the probable error only because the original deposit of the pre-training sample (GSM2793249) says 'middle aged adult'. The C600 stage cell is a separate, smaller inconsistency (1 of 230 rows).

## Check it yourself

1. Open s_OSD-354.txt and filter 'Characteristics[Study Subject]' for 'A584': GSM4716101 shows 'Young Adult' and '18-39', GSM4716231 shows 'Middle Adult' and '40-60'.
2. Open GEO GSM4716231 and GSM2793249: both say middle aged adult. Open GEO GSM4716101: 'age group: young adult'.
3. In s_OSD-354.txt open the row with 'Sample Name' GSM4716215 (C600): 'Characteristics[developmental stage]' is 'Middle Adult' next to 'Factor Value[Age]' '18-39'.

## Correction requested

In s_OSD-354.txt, rows keyed by 'Sample Name'. Row GSM4716215 (subject C600), column 'Characteristics[developmental stage]': present 'Middle Adult', requested 'Young Adult' (GEO and the row's own 'Factor Value[Age]' '18-39' agree). Rows GSM4716101 and GSM4716231 (subject A584) must carry the same age group; we ask first for the depositing laboratory's value for A584 (see the open question). If the original deposit GSM2793249 ('middle aged adult') is taken as right: row GSM4716101, column 'Characteristics[developmental stage]' present 'Young Adult', requested 'Middle Adult'; column 'Factor Value[Age]' present '18-39', requested '40-60'. No processed table needs regenerating.

## Open for the depositing laboratory

The age group of subject A584, which decides which of GSM4716101 and GSM4716231 is wrong.

## Script and evidence

Script on the live record: [OSD-354_one_subject_in_two_age_groups.py](../../verification-kit/OSD-354_one_subject_in_two_age_groups.py). Evidence sheets: [LA35.md](../evidence/label-reading/verification_A/claims/LA35.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
