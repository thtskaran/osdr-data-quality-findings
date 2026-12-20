# R2-050, Nine ISS-T baseline rows of OSD-244 carry the ground-control euthanasia date 16-Jan-2018, not 09-Dec-2017

*Finding R2-050 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-050 |
| Working id (needed only to find the evidence files) | N28 |
| Studies | [OSD-244](https://osdr.nasa.gov/bio/repo/data/studies/OSD-244) |
| Seriousness | 2 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-244_baseline_euthanasia_date_is_the_ground_date.py](../../verification-kit/OSD-244_baseline_euthanasia_date_is_the_ground_date.py) |
| Evidence sheets | [N28.md](../evidence/second-batch/y2/claims/N28.md), [S7.md](../evidence/second-batch/x5/claims/S7.md) |

## What is wrong

In s_OSD-244.txt all nine 'ISS-T Baseline' rows give Comment[Euthanasia Date] '16-Jan-2018'. The same table gives '09-Dec-2017' for its ten 'LAR Baseline' rows, the study description says the baseline groups were sacrificed on 12/9/17, and the 37 'ISS-T Baseline' rows of OSD-243, 245, 246, 247 and 248 all give 09-Dec-2017 (written '9-Dec-17' in the 3 rows of OSD-246). The value '16-Jan-2018' is the euthanasia date of the 'LAR GC' ground-control rows of OSD-244.

## Where

Study OSD-244, sample table s_OSD-244.txt, column 'Comment[Euthanasia Date]', 9 of 57 rows: 'ISS-T Baseline 1', 'ISS-T Baseline 2', 'ISS-T Baseline 3', 'ISS-T Baseline 4', 'ISS-T Baseline 5', 'ISS-T Baseline 6', 'ISS-T Baseline 7', 'ISS-T Baseline 8', 'ISS-T Baseline 9' (Sample Names 'Mmus_C57-6T_TMS_BSL_ISS-T_Rep1_B1' to 'Mmus_C57-6T_TMS_BSL_ISS-T_Rep9_B9').

## What NASA's record says

In s_OSD-244.txt the nine rows have Comment[Launch Date] '09-Dec-2017' and Comment[Euthanasia Date] '16-Jan-2018'. The ten 'LAR Baseline' rows of the same table have '09-Dec-2017' in both columns, and the nine 'LAR GC' rows have Comment[Euthanasia Date] '16-Jan-2018'. In i_Investigation.txt the Study Description says: 'There were two Baseline groups of animals sacrificed (LAR Baseline & FLT Baseline; N=20; 40 animals; ~36 weeks old) at Kennedy Space Center (KSC; 12/9/17).' (the Study Protocol Description of the same file names the groups 'LAR Baseline & ISS-T Baseline' and gives no date). The 'ISS-T Baseline' rows of the sibling tables give Comment[Euthanasia Date] '09-Dec-2017' in OSD-243 (6 rows), OSD-245 (10 rows), OSD-247 (9 rows) and OSD-248 (9 rows), and '9-Dec-17' in OSD-246 (3 rows).

## What the independent source says

The paper 'Spaceflight alters host-gut microbiota interactions' (npj Biofilms and Microbiomes, PMID 39209868, PMC11362537), on the Rodent Research 6 mission, gives the ground-control date: 'After 29 days of flight onboard the ISS, FLT_LAR mice were returned to earth as part of the Live Animal Return (13/1/18) and sacrificed alongside GC_LAR using common processing at ages of 41 weeks old (16/1/18).' It gives no baseline date. No GEO record was used.

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

The value contradicts three records that agree with each other: the LAR Baseline rows of the same table, the study description, and the baseline rows of five sibling studies. The date 16-Jan-2018 is the one that the 'LAR GC' ground-control rows of the same table carry.

## What is built on it

No NASA processed table uses this value.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed: all 9 'ISS-T Baseline' rows of OSD-244 give '16-Jan-2018', while the 37 'ISS-T Baseline' rows of the sibling tables (OSD-243 6, OSD-245 10, OSD-246 3, OSD-247 9, OSD-248 9) give 09-Dec-2017 (written '9-Dec-17' in the 3 rows of OSD-246); 34 of those 37 rows carry the animal tag of one of the nine OSD-244 animals (OSD-243 6, OSD-245 9, OSD-246 3, OSD-247 8, OSD-248 8). |
| Second, independent check | Confirmed: a separate run of the tool matched the 9 animals to the sibling studies by animal tag, found 16-Jan-2018 only in OSD-244, and found that the 10 'LAR Baseline' rows of OSD-244 agree with the siblings. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service: 9 of 9 'ISS-T Baseline' rows of OSD-244 give '16-Jan-2018' and every 'ISS-T Baseline' row of OSD-243, 245, 246, 247 and 248 gives 09-Dec-2017 (written '9-Dec-17' in OSD-246); reproduced. |

## Limits

The correction rests on agreement between NASA's own tables and the study description. No source outside NASA gives the baseline euthanasia date.

## Check it yourself

1. Open s_OSD-244.txt, filter 'Source Name' on 'ISS-T Baseline' and read 'Comment[Euthanasia Date]': '16-Jan-2018' in all 9 rows.
2. Open s_OSD-248.txt and do the same: '09-Dec-2017' in all 9 rows.
3. Search i_Investigation.txt of OSD-244 for '12/9/17': the Study Description places the baseline sacrifice at Kennedy Space Center on that date.

## Correction requested

In s_OSD-244.txt, column 'Comment[Euthanasia Date]', in the 9 rows with Source Name 'ISS-T Baseline 1' to 'ISS-T Baseline 9' (Sample Names 'Mmus_C57-6T_TMS_BSL_ISS-T_Rep1_B1' to 'Mmus_C57-6T_TMS_BSL_ISS-T_Rep9_B9'), replace '16-Jan-2018' with '09-Dec-2017'. No processed table needs to be regenerated.

## Open for the depositing laboratory

Nothing.

## Script and evidence

Script on the live record: [OSD-244_baseline_euthanasia_date_is_the_ground_date.py](../../verification-kit/OSD-244_baseline_euthanasia_date_is_the_ground_date.py). Evidence sheets: [N28.md](../evidence/second-batch/y2/claims/N28.md), [S7.md](../evidence/second-batch/x5/claims/S7.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
