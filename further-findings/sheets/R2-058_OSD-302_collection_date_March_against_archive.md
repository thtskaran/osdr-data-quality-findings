# R2-058, Three OSD-302 isolates have collection date 15-Mar-2015; the BioSample says 2015-03-04, sibling studies 2015-05-15

*Finding R2-058 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-058 |
| Working id (needed only to find the evidence files) | LB25 |
| Studies | [OSD-302](https://osdr.nasa.gov/bio/repo/data/studies/OSD-302) |
| Seriousness | 2 |
| Where the error is | Not determined |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-302_collection_date_March_against_archive.py](../../verification-kit/OSD-302_collection_date_March_against_archive.py) |
| Evidence sheets | [LB25.md](../evidence/label-reading/verification_B/claims/LB25.md) |

## What is wrong

In s_OSD-302.txt the isolates IIF5SW-B1, IIF5SW-B2 and IIF5SW-B5 have Comment[Collection Date] '15-Mar-2015' and the other 16 isolates have '04-Mar-2015'. The BioSample records of the same three isolates say 2015-03-04, so NASA's table and the archive disagree. The isolates named 'IIF' in OSD-306 and OSD-311 have 2015-05-15 in their BioSample records, so the BioSample date for these three is not supported by the sibling isolates either, and NASA's date matches no BioSample record that we read.

## Where

Study OSD-302, sample table s_OSD-302.txt, column 'Comment[Collection Date]', 3 of 19 rows: 'IIF5SW-B1' (BioSample SAMN15061185), 'IIF5SW-B2' (SAMN15061186) and 'IIF5SW-B5' (SAMN15061187), each '15-Mar-2015'.

## What NASA's record says

s_OSD-302.txt gives '15-Mar-2015' for the three isolates above and '04-Mar-2015' for the other 16. In s_GLDS-306.txt, column 'Comment[Collection Date]', the three 'IIF' isolates IIF1SW-B1, IIF1SW-B3 and IIF1SW-B4 have '15-May-15'. In s_OSD-311.txt, same column, the six 'IIF' isolates IIF5SW-P1, IIF5SW-P2, IIF5SW-P3, IIF5SW-P4, IIF5SW-P5 and IIFCSG-B1 have '15-Mar-15'.

## What the independent source says

The BioSample records SAMN15061185, SAMN15061186 and SAMN15061187 (sample names IIF5SW-B1, IIF5SW-B2, IIF5SW-B5) give 'collection date' '2015-03-04', the same as the first-flight isolates of OSD-302 that we read (for example SAMN15061179, IF5SW-B1). The BioSample records of the 'IIF' isolates of OSD-306 (SAMN15333190, SAMN15333191, SAMN15333192) and of the six 'IIF' isolates of OSD-311 (SAMN15344678 to SAMN15344683) give '2015-05-15'.

## Where the error is, in our judgement

**Not determined.**

Basis: NASA's record against the depositors' record alone.

## How we know

NASA's '15-Mar-2015' matches no BioSample record we read: not the BioSample date of these three isolates ('2015-03-04') and not the BioSample date of the 'IIF' isolates of OSD-306 and OSD-311 ('2015-05-15'). We take the BioSample record as the reference for what NASA's table should agree with, and it could itself be the side in error: its date for these three equals the date of the other OSD-302 isolates and may have been copied from them, and the 'IIF' siblings point to 2015-05-15 (we infer from the 'IIF' prefix that these isolates belong with them; no record says so). The month in NASA's value differs by one letter from '15-May-15', the value in NASA's table for OSD-306, but NASA's table for OSD-311 also gives '15-Mar-15' to its six 'IIF' isolates, so the same value recurs in nine isolates of two studies. The depositors' collection record for these three isolates would decide it.

## What is built on it

No NASA processed table uses this value.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed that NASA's '15-Mar-2015' differs from the BioSample date '2015-03-04' for three of 19 isolates; the 'IIF' isolates of OSD-306 and OSD-311 have 2015-05-15 in their BioSample records, which points to a third date. The true date is not established. |
| Blind check | Agreed in part: a separate run of the tool that was not told what we had found agreed that NASA's '15-Mar-2015' is wrong but took the BioSample date '04-Mar-2015' as correct without looking at the sibling studies, so the correct date is unresolved. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service and NCBI: 3 of 19 isolates have '15-Mar-2015' at NASA and '2015-03-04' in their BioSample records; reproduced. |

## Limits

The correct date is not established. The sibling studies point to 2015-05-15 and the BioSample records to 2015-03-04; NASA's '15-Mar-2015' is supported by neither. Which of the two the depositors recorded needs the depositors. NASA's s_OSD-311.txt gives '15-Mar-15' to six 'IIF' isolates whose BioSample records say 2015-05-15; that is a separate discrepancy of six rows and is not counted in this finding.

## Check it yourself

1. Open s_OSD-302.txt and read 'Comment[Collection Date]' for 'IIF5SW-B1', 'IIF5SW-B2' and 'IIF5SW-B5': '15-Mar-2015'; the other 16 rows read '04-Mar-2015'.
2. Open BioSample SAMN15061185 (IIF5SW-B1): collection date '2015-03-04'.
3. Open s_GLDS-306.txt and read the same column for 'IIF1SW-B1': '15-May-15'; open BioSample SAMN15333190: collection date '2015-05-15'.

## Correction requested

First ask the depositors for the collection date of IIF5SW-B1 (SAMN15061185), IIF5SW-B2 (SAMN15061186) and IIF5SW-B5 (SAMN15061187). Then, in s_OSD-302.txt, column 'Comment[Collection Date]', rows with Source Name 'IIF5SW-B1', 'IIF5SW-B2' and 'IIF5SW-B5', replace '15-Mar-2015' with '04-Mar-2015' if the depositors confirm the BioSample date, or with '15-May-2015' if they confirm the date of the sibling 'IIF' isolates (in that case the three BioSample records need correcting too). No processed table needs to be regenerated.

## Open for the depositing laboratory

Please confirm the true collection date of IIF5SW-B1, IIF5SW-B2 and IIF5SW-B5: 2015-03-04 as in their BioSample records, or 2015-05-15 as for the sibling 'IIF' isolates.

## Script and evidence

Script on the live record: [OSD-302_collection_date_March_against_archive.py](../../verification-kit/OSD-302_collection_date_March_against_archive.py). Evidence sheets: [LB25.md](../evidence/label-reading/verification_B/claims/LB25.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
