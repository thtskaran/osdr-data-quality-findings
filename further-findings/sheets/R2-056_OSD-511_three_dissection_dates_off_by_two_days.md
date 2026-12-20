# R2-056, OSD-511 gives 18-Jan-2019 as the dissection date of three flight animals; OSD-379 gives 16-Jan-2019

*Finding R2-056 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-056 |
| Working id (needed only to find the evidence files) | N38 |
| Studies | [OSD-511](https://osdr.nasa.gov/bio/repo/data/studies/OSD-511) |
| Seriousness | 2 |
| Where the error is | Side not determined |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-511_three_dissection_dates_off_by_two_days.py](../../verification-kit/OSD-511_three_dissection_dates_off_by_two_days.py) |
| Evidence sheets | [N38.md](../evidence/second-batch/y2/claims/N38.md), [S10.md](../evidence/second-batch/x5/claims/S10.md) |

## What is wrong

In s_OSD-511.txt, three of the ten 'FL_LAR' rows (FL_LAR_03, FL_LAR_11, FL_LAR_17) have Comment[Dissection Date] '18-Jan-2019' and the other seven have '16-Jan-2019'. OSD-379 has liver samples from animals with the same names and age labels and gives '16-Jan-19' for both euthanasia and dissection in all 15 of its 'FL_LAR' rows. The protocol of OSD-511 says the tissues were frozen within 10 to 16 minutes of thoracotomy and that all groups were treated identically, which is hard to reconcile with a dissection two days after the euthanasia date of 16-Jan-19 that OSD-379 gives for these animals. The protocol text gives no dates; the records alone do not show which date is right.

## Where

Study OSD-511, sample table s_OSD-511.txt, column 'Comment[Dissection Date]', 3 of 43 rows (3 of 10 'FL_LAR' rows): Source Name 'FL_LAR_03' (Sample Name 'RRRM1_MG_FLT_LAR_OLD_FL3'), 'FL_LAR_11' ('RRRM1_MG_FLT_LAR_OLD_FL11') and 'FL_LAR_17' ('RRRM1_MG_FLT_LAR_YNG_FL17'). For comparison: study OSD-379, sample table s_OSD-379.txt, columns 'Comment[Euthanasia Dates]' and 'Comment[Dissection Dates]', rows 'FL_LAR_03' ('RR8_LVR_FLT_LAR_OLD_FL3'), 'FL_LAR_11' ('RR8_LVR_FLT_LAR_OLD_FL11') and 'FL_LAR_17' ('RR8_LVR_FLT_LAR_YNG_FL17').

## What NASA's record says

s_OSD-511.txt gives '18-Jan-2019' for FL_LAR_03, FL_LAR_11 and FL_LAR_17 and '16-Jan-2019' for the other seven 'FL_LAR' rows; its 18 'VC_LAR' (vivarium control) rows all give '18-Jan-2019'. The table has no euthanasia date column. s_OSD-379.txt gives '16-Jan-19' in both date columns for all 15 'FL_LAR' rows, including these three. The Study Protocol Description 'sample collection' in i_Investigation.txt of OSD-511 says: 'Mice were anesthetized with gas anesthesia (isoflurane) and euthanized by means of cardiac puncture blood draw (exsanguination) and double thoracotomy. The mammary glands were removed, weighed, and snap frozen on liquid nitrogen. Tissues were frozen within 10-16 minutes of thoracotomy procedure. All groups (baseline, flight, habitat and vivarium ground controls) were treated identically.' The Study Description says the live-return animals were 'returned live to Earth after 40 days and allowed to recover for 2 days (Live Animal Return, LAR) before sacrifice'.

## What the independent source says

No source outside NASA's records gives these dates. The comparison is with NASA's own OSD-379 and with the protocol text above.

## Where the error is, in our judgement

**Side not determined.**

Basis: NASA's own files contradict each other.

## How we know

The three values disagree with NASA's OSD-379 record of the same animals (16-Jan-19) and are not consistent with the OSD-511 protocol text, and they equal the dissection date of the vivarium control group in the same table. NASA's records alone cannot show which side is wrong: if the depositors recorded '18-Jan-2019' for these three animals, the table is a faithful copy. The depositors' dissection log for these animals would decide it.

## What is built on it

No NASA processed table uses this value.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed: three of ten 'FL_LAR' rows of OSD-511 carry '18-Jan-2019' and the other seven '16-Jan-2019', while OSD-379 gives '16-Jan-19' for all 15 'FL_LAR' rows. |
| Second, independent check | Confirmed: a separate run of the tool found the same three rows, noted that the 'VC_LAR' rows carry '18-Jan-2019', and found nothing in the record that supports a later dissection. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service: exactly 'FL_LAR_03', 'FL_LAR_11' and 'FL_LAR_17' differ, '18-Jan-2019' in OSD-511 against '16-Jan-2019' in OSD-379; reproduced. |

## Limits

The identity of the animals in OSD-511 and OSD-379 rests on their names, age labels and the shared mission, not on a shared animal tag. OSD-511 holds mammary gland and OSD-379 liver from the animals of these names. Differences of one to three days in dissection or euthanasia dates for the same animals between sibling studies occur elsewhere in NASA's records (for example the animal RRRM-2_HGC_LAR_14 has '19-Sep-2019' in OSD-404 and '18-Sep-2019' in OSD-402, OSD-403 and OSD-405), and the files do not say which study is right; here the protocol text of OSD-511 and OSD-379 point to 16-Jan, which is the only support. OSD-511 has no euthanasia date column, so the two-day gap is shown against OSD-379 and the protocol, not within OSD-511.

## Check it yourself

1. Open s_OSD-511.txt, filter 'Source Name' on 'FL_LAR' and read 'Comment[Dissection Date]': '18-Jan-2019' for FL_LAR_03, FL_LAR_11 and FL_LAR_17, '16-Jan-2019' for the other seven.
2. Open s_OSD-379.txt and read 'Comment[Euthanasia Dates]' and 'Comment[Dissection Dates]' for the same three Source Names: '16-Jan-19' in both.
3. Open i_Investigation.txt of OSD-511 and read the Study Protocol Description 'sample collection': tissues frozen within 10 to 16 minutes of thoracotomy.

## Correction requested

First ask the depositors for the dissection date of the three animals. If it is 16-Jan-2019: in s_OSD-511.txt, column 'Comment[Dissection Date]', rows with Source Name 'FL_LAR_03' (Sample Name 'RRRM1_MG_FLT_LAR_OLD_FL3'), 'FL_LAR_11' ('RRRM1_MG_FLT_LAR_OLD_FL11') and 'FL_LAR_17' ('RRRM1_MG_FLT_LAR_YNG_FL17'), replace the present value '18-Jan-2019' with '16-Jan-2019'. If it is 18-Jan-2019: add a note to the study description of OSD-511 and, in s_OSD-379.txt, rows with Source Name 'FL_LAR_03' ('RR8_LVR_FLT_LAR_OLD_FL3'), 'FL_LAR_11' ('RR8_LVR_FLT_LAR_OLD_FL11') and 'FL_LAR_17' ('RR8_LVR_FLT_LAR_YNG_FL17'), replace the present value '16-Jan-19' in 'Comment[Dissection Dates]' with '18-Jan-19', and do the same in 'Comment[Euthanasia Dates]' if the depositors give 18-Jan-19 as the euthanasia date. No processed table needs to be regenerated.

## Open for the depositing laboratory

On which date the three animals FL_LAR_03, FL_LAR_11 and FL_LAR_17 were dissected: 16-Jan-2019, as OSD-379 and the protocol text of OSD-511 give for the flight live-return group, or 18-Jan-2019, as s_OSD-511.txt gives for these three rows.

## Script and evidence

Script on the live record: [OSD-511_three_dissection_dates_off_by_two_days.py](../../verification-kit/OSD-511_three_dissection_dates_off_by_two_days.py). Evidence sheets: [N38.md](../evidence/second-batch/y2/claims/N38.md), [S10.md](../evidence/second-batch/x5/claims/S10.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
