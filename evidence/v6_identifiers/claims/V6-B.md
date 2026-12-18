# V6-B  Rodent Research 9: tag 2C38/2C39 (f4), 455/0455 (f20), OSD-343 NEG_22/POS_22 group labels

## Claim as given
RR-9: (1) the same animal carries tag `2C38` in one record and `2C39` in another (animal f4, before vs after flight records in OSD-478); (2) a tag recorded as `455` in OSD-478 and `0455` in OSD-583 (animal f20); (3) in OSD-343 the quadriceps samples of animal 22 carry different group labels (`NEG_22` and `POS_22`, one Space Flight and its pair Ground Control).

## What I would see if it were false
(1) all rows of F4 carry 2C38; (2) 455 and 0455 different animals; (3) NEG_22/POS_22 carrying the same group, or NEG/POS being independent samples with different animals.

## What NASA's record says today
Live service = local copy for OSD-478, OSD-583, OSD-343, OSD-242 (sample tables compared with cmp, `live_vs_local.out`; ISA zips fetched 2026-12-18 11:07-11:08 UTC from `https://osdr.nasa.gov/geode-py/ws/studies/OSD-<n>/download?source=datamanager&file=OSD-<n>_metadata_..._ISA.zip`; date_updated 478: 1681181340 (2023-04-11), 583: 1790834441, 343: 1724734413 (2024-08-27), 242: 1784849863).
- OSD-478 `s_OSD-478.txt`, column `Comment[RFID]`: F4 rows `F4_LH_Pre` and `F4_LF_Pre` = 2C38; `F4_LH_Post` and `F4_LF_Post` = 2C39. F20: `F20_*_Pre/Post` = 455 (all four rows). Every other animal has one tag on all its rows (checked for all 53 Source Names; only F4 has two values).
- OSD-583 `s_OSD-583.txt`: F4 = 2C38; F20 = 0455 (column `Comment[Radio Frequency Identification (RFID) - Last 4 Digits]`).
- OSD-242 (liver): F4 `Comment[LSDA Source Name]` = 2C38.
- OSD-343 `s_OSD-343.txt` (80 rows, 40 samples x NEG/POS): row `20181018_lia_tissues_beh_NEG_22`: Source Name GC2, Comment[Animal ID] GC2, tissue Quadriceps femoris, Factor Value[Spaceflight] = Space Flight; row `..._POS_22`: GC2, GC2, Quadriceps femoris, Ground Control.

## What the original deposit and paper say
- Raw gait workbooks deposited with OSD-478 (`LSDS-34_Gait_Left_Fore_GOOD_RAW_with_RFIDs.xlsx`, `..._Left_Hind_...xlsx`, local `data/OSD-478/`): the tag is written once per animal on the *Pre* row and the *Post* row has no tag (cells empty). F4's Pre row holds ` 2C38`. F20's tag cell is the number 455 (numeric cell, leading zero lost by the spreadsheet). OSD-583's raw workbook `LSDS-16_tonometry_mao_IOPsubmitted_results.xlsx` also holds F4 = '2C38' and F20 = 455 (numeric). `checks/c1_rr9_raw.out`.
- So `2C39` does not occur in any deposited raw file, in OSD-242 or OSD-583; it is the previous value plus one in the last hexadecimal digit, the signature of a spreadsheet fill-series (drag-fill increments a trailing number) applied to the empty Post cells. This is my inference; I could not see NASA's working file.
- OSD-343's paper (Da Silveira et al., Cell 2020) was not needed; the assay table lists one NEG and one POS raw file per sample number (`a_OSD-343_metabolite-profiling_...txt`: 40 numbers, each with `GLDS-343_metabolomics_20181018_lia_tissues_beh_NEG_nn.raw.zip` and `..._POS_nn.raw.zip`).

## Method
- (1)(2): `checks/c1_rr9_raw.py` (openpyxl read of the raw workbooks) plus the scan `checks/b3_scan.py` over all RR-9 studies (tag compared per animal across 478, 583, 242).
- (3): `checks/c2_osd343_pairs.py`: pair NEG_n with POS_n; test every per-animal field for agreement within each pair; test Source-Name prefix (F/GC) against the group factor; count animals per group per tissue.
- Expression test requested for NEG_22/POS_22: not possible; OSD-343 is untargeted LC-MS metabolomics, only ~380 MB `.raw.zip` instrument files per injection are deposited (no processed table). I did not process 80 vendor raw files; I use design logic instead.

## Result
(1) F4: CONFIRMED as a record inconsistency: OSD-478 rows F4_LH_Post and F4_LF_Post say 2C39; the animal's other 4 records (478 Pre rows x2, 583, 242, raw files) say 2C38. 2C39 belongs to no animal in any record. Correct value 2C38.

(2) F20: 455 vs 0455 is a formatting difference, not a conflict. All 52 other distinct tags in OSD-478 are four characters (hex), the NASA column title says "last 4 digits", the raw workbooks store the number 455 (leading zero lost), and OSD-583 restores 0455. VERDICT: NOT CONFIRMED as an identifier conflict; CONFIRMED as a formatting defect (leading zero lost) in OSD-478. Same defect elsewhere: OSD-463 and the other RR-23 tables write 777 / 162 / 055E etc. inconsistently (`identifier_conflicts.csv`, class formatting).

(3) OSD-343: `checks/c2_osd343_pairs.out`. 40 sample numbers; every NEG/POS pair shares Source Name, Animal ID, tissue, group and material in 39 of 40 pairs; the single exception is number 22 (group only). Source name prefix disagrees with group in exactly 1 row (NEG_22: GC2 but Space Flight). Quadriceps: with NEG_22 counted as Space Flight there are 11 flight and 10 ground sample numbers; counted as ground there are 10 flight (F1-F10) and 10 ground (GC1-GC10, GC2 appearing only as sample 22), matching the 10 + 10 design of the gastrocnemius (10/10). Animal GC2 has no other quadriceps sample, so number 22 is GC2's quadriceps and NEG_22's flight label is the error. NEG/POS is a pairing of two injections of the same extract (one per ionisation polarity), the innocent explanation for the pairing, but it does not make two different groups acceptable: both injections come from the same sample.

## Innocent explanations considered
- (1) A genuine tag replacement during flight: no, 2C39 is absent from every other record and from the raw files; tags are implanted and not changed.
- (2) Different animals: no, same animal F20 in two studies of one mission, identical Source Name.
- (3) NEG/POS as independent samples (technical vs enrichment split): they share the sample number and Source Name; a pair with different groups would have to be two different animals but both rows say GC2. An enrichment split would still be the same animal and group.

## Verdict
(1) CONFIRMED. (2) NOT CONFIRMED as conflict; formatting defect only. (3) CONFIRMED (a group label error on one row, NEG_22), explanation of NEG/POS given.

## Who appears to be wrong
(1) NASA's curation of OSD-478 (an autofill artefact; raw file blank). (2) NASA's curation of OSD-478 (zero lost), originating in the laboratory spreadsheet. (3) NASA's metadata record of OSD-343 (factor value on one row).

## Correction to request
1. OSD-478 `s_OSD-478.txt`, `Comment[RFID]`, rows `F4_LH_Post` and `F4_LF_Post`: 2C39 -> 2C38.
2. OSD-478, `Comment[RFID]`, all four F20 rows: 455 -> 0455 (and enforce text format for the column).
3. OSD-343 `s_OSD-343.txt`, row `20181018_lia_tissues_beh_NEG_22`, `Factor Value[Spaceflight]`: Space Flight -> Ground Control (consistent with Source Name GC2, Animal ID GC2, and with POS_22). If NASA holds the PI's sample sheet, confirm number 22 = GC2 quadriceps.

## Five-minute check
(1) Open `s_OSD-478.txt`, filter Source Name = F4, read Comment[RFID] (Pre 2C38, Post 2C39); open OSD-583 `s_OSD-583.txt`, F4 = 2C38. (3) Open `s_OSD-343.txt`, filter Sample Name ending `_22`; two rows, both Source Name GC2, different group.

## Confidence
High for (1) and (3) as defects; medium for the autofill explanation (inferred). Would raise: NASA's source sheet.

## Scripts and outputs
`checks/c1_rr9_raw.py/.out`, `checks/c2_osd343_pairs.py/.out`, `checks/b3_scan.py`.
