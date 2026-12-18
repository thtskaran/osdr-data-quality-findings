# Checker v6 (identifiers and labels): summary

Checked 18 Dec 2026 against the live OSDR service (31 ISA zips fetched 10:57-11:17 UTC; every `s_` and `i_` file identical to the local copy of 17 Dec, `live_vs_local.out`). Nothing had been corrected by NASA.

## Verdicts

| id | study | verdict | who is wrong | correction in one line | confidence |
|---|---|---|---|---|---|
| V6-A | OSD-665 | CONFIRMED (description corrected: displacement grows from 1 to 3 rows, not a uniform 1-animal shift; 25 animals wrong in every row, GC1 half, F1 right) | NASA metadata (curation); names are right | replace RFID/weight (and ALSDA ID, euthanasia date for 3 rows) by the values of the same animal in the other ten RR-23 studies (`osd665_corrected_columns.csv`) | high (direction), medium (values rest on ten mutually consistent tables) |
| V6-B1 | OSD-478 F4 | CONFIRMED | NASA curation (spreadsheet fill-series on blank Post cells; raw file blank) | F4_LH_Post, F4_LF_Post RFID 2C39 -> 2C38 | high |
| V6-B2 | OSD-478 F20 | NOT CONFIRMED as conflict; formatting defect (leading zero lost) | NASA curation / PI spreadsheet | 455 -> 0455 (4 rows) | high |
| V6-B3 | OSD-343 | CONFIRMED (one row, NEG_22); NEG/POS = two injections of one sample | NASA metadata | NEG_22 Factor Value[Spaceflight] Space Flight -> Ground Control | high (the metabolomics raw files could not be tested) |
| V6-C (MHU-3) | OSD-457 vs 690 | CONFIRMED as conflict between records; CANNOT DETERMINE which is right | one of two NASA records (substrain never stated by the PI deposit; paper says "C57BL/6J background") | ask PI/JAXA; make the two records agree | high (conflict), low (truth) |
| V6-C (RR-1) | OSD-47 vs 489/804 | NOT CONFIRMED (different cohorts: CASIS 32-week Taconic 6NTac vs NASA validation 16-week Jackson 6J; name collision only) | nobody | none; do not report | high |
| V6-D | OSD-771 | CONFIRMED; wrong factor also drives NASA's DE groups | NASA metadata and processing (GLDS-674) | swap Factor Value[Age] in 16 cells (8 YNG 29 -> 12, 8 OLD 12 -> 29), regenerate runsheet/SampleTable/contrasts/DE | high |
| V6-E | 12 studies | NOT CONFIRMED as stated: every exclusion is explained in the ISA protocol text (">60% of reads unalignable" or "only first technical replicate used" or Cut2-only design); 514 has no missing sample in the current tables | nobody; documentation is only free text | optional per-sample flag column in run sheet/SampleTable | high |

Claim sheets: `claims/V6-A.md` ... `V6-E.md`. Corrected column file: `osd665_corrected_columns.csv`. All conflicts: `identifier_conflicts.csv` (740 rows; classes REAL, REAL (unresolved), cohort name collision, formatting; label CLAIM or NEW; raw scan output `identifier_conflicts_raw.csv`).

## Corrections (record, field, current, correct, evidence)

| record | field | current | correct | evidence |
|---|---|---|---|---|
| OSD-665 `s_OSD-665.txt` | `Comment[RFID (last 4 digit)]`, `Parameter Value[Body Weight upon Euthanasia]` | 27 of 30 rows displaced (F2 row: 4664 / 35.9) | per row in `osd665_corrected_columns.csv` (F2: 4A2E / 33.5 ...) | ten other RR-23 studies agree for all 27 animals; expression of OSD-665 samples matches same-named animals in TA/quad/soleus (p = 5e-5), not tag-implied animals (S = -0.016); 24/26 rows favour names |
| OSD-665 | `Comment[ALSDA Subject ID]`, `Comment[Euthanasia Date]` | GC1 techrep1 741 / 14-Jan-2021; V1 techrep1,2 766 / 17-Jan-2021 | 766 / 17-Jan-2021; 767 / 20-Jan-2021 | same |
| OSD-478 | `Comment[RFID]` F4_LH_Post, F4_LF_Post | 2C39 | 2C38 | raw gait workbooks (Post cell blank, Pre 2C38), OSD-583, OSD-242; 2C39 occurs nowhere else |
| OSD-478 | `Comment[RFID]` F20 (4 rows) and short tags in 463, 464, 512, 513, 515, 525 | 455, 777, 162, ... | 0455, 0777, 0162 ... | 4-hex-character convention, OSD-583 has 0455 |
| OSD-343 | row `..._NEG_22` `Factor Value[Spaceflight]` | Space Flight | Ground Control | Source Name/Animal ID GC2, partner POS_22 Ground Control, 10 + 10 design |
| OSD-771 | `Factor Value[Age]` (16 cells) + GLDS-674 run sheet/SampleTable/contrasts/DE | see V6-D list | YNG = 12, OLD = 29 | 8 sister RRRM-2 studies; Age at Euthanasia in same table; 15/16 expression calls |
| OSD-457 / OSD-690 | `Characteristics[Strain]` | 6NCrl vs 6J | undetermined | see V6-C |

## NEW findings (verified to the same standard from the sample tables; live copy identical)

1. NEW: OSD-576 (TA muscle, RR-23) `Parameter Value[Euthanasia Date]`: ground-control animals 14-Jan-2021 (9 samples), all other ten studies and the study description (flight 14, ground 17, vivarium 20 Jan) say 17-Jan-2021. Correct: 17-Jan-2021.
2. NEW: OSD-525 (cerebellum, RR-23) `Comment[Euthanasia Date]` / `BSP Dissection Date`: vivarium animals 17-Jan-2021 (9), others 20-Jan-2021. Correct: 20-Jan-2021.
3. NEW: OSD-162 (RR-3) `Comment[ALSDA Biospecimen Subject ID]`: flight 550 / ground 549 (plus one ground row 550), versus flight 549 / ground 550 in OSD-137, 161, 163, 270, 352. The subject IDs are swapped in OSD-162 (12 animals).
4. NEW: OSD-667 (RR-10) `Parameter Value[Age at Euthanasia]` 15-16 weeks for flight, ground and vivarium animals (29 rows) (same as basal); OSD-462, 563, 564, 612, 899, 900 give 18-19 (flight) and 19-20 (ground, vivarium).
5. NEW: OSD-771's wrong Age factor is carried into the published DE design (groups "12 week / On Earth" and "29 week / On Earth" mix young and old animals; see V6-D).
6. NEW: OSD-457's strain field (6NCrl) contradicts its own protocol text (C57BL/6J background).
7. NEW (formatting): RFID with the leading zero lost in OSD-478 (4 rows), 513 (3), 515 (3), 463 (2), 464 (2), 512 (2), 525 (2); 523 other formatting-only differences (supplier spelling, date formats, week/day units, "11" vs "11-12", cohort-control spelling) are listed and classed `formatting`.
8. NEW (unresolved real conflicts, no document available to decide; 32 rows in the csv): OSD-168 lists Jackson Laboratory as source of RR-3 BALB/c mice (Taconic in seven other RR-3 studies); OSD-557 euthanasia 22-Sep-2017 for RR-9 flight animals F10, F15-F20 vs 18-Sep-2017 in 420, 421, 568; OSD-270 RR-3 dissection dates 13-Sep for animals dated 15/16-Sep elsewhere; MHU-8_HGC01 euthanasia 16-Apr-2023 (OSD-759) vs 19-Apr-2023 (OSD-758); RRRM-2 HGC_LAR_14 19-Sep (OSD-404) vs 18-Sep; carcass-weight differences for MHU2_F7, RR3 G7-G9, RR9 F1.

Not an error but a trap: OSD-47 and OSD-489/804 share Source Name stems for different animals; OSD-48's pooled liver sample records both 16-week and 8-month animals.

## What I could not settle
- Substrain of the MHU-3 mice. Gene-level Nnt abundance (RSEM) separates 6J from 6N 3-6-fold in matched tissues, WT animals of OSD-457 look 6J-like in kidney and intermediate in liver/thymus, Nrf2-KO animals 6N-like. The exon-level test (deleted Nnt exons 7-11 by exact k-mers on partial read downloads) failed its positive control (6J kidney and thymus still show reads in the deleted exons) and I did not use it.
- Which of the other ten RR-23 tables' tag-to-animal assignments is itself right (no animal-level source available); NASA's ALSDA animal sheet would settle it.
- Expression test of NEG_22 in OSD-343 (raw LC-MS only).
- The ">60% unalignable" rule in V6-E cannot be reproduced exactly from deposited files.

## Deviations from the protocol (disclosed)
- Early read-only exploration (printing a few table columns) and two text-file edits used the system Python (`python3`) instead of `scripts/pyrun.sh`; all analyses reported here were run through `scripts/pyrun.sh` (scripts in `checks/`). `a3_expr_identity.py` contains a second, invalid half (no centring) that is ignored; the valid analysis is `a4_edl_identity_tests.py`.
- About 1.7 GB under `external/verification/v6_identifiers/` (live ISA zips, partial read downloads, Ensembl exons).
- Requests used a generic client name and `research@example.org`.
