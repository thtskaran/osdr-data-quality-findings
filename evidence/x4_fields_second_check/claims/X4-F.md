# X4-F. OSD-478 (tag 2C38 / 2C39) and OSD-343 (sample 22)

## Claim as given
OSD-478: the same animal carries tag 2C38 in one record and 2C39 in another. OSD-343: of two measurements of one sample (NEG and POS, animal number 22) one is labelled Space Flight and the other Ground Control; the animal is a ground control.

## What I would see if it were false
(478) Two different animals sharing a source name, or the deposit also listing two tags. (343) A flight animal measured in two modes labelled consistently, or the two rows being different samples.

## What NASA's record says today
Live ISA zips of OSD-478 and OSD-343 (2026-12-18) identical to local.
OSD-478 `s_OSD-478.txt`, `Comment[RFID]`: animal F4: rows F4_LH_Pre and F4_LF_Pre = 2C38; F4_LH_Post and F4_LF_Post = 2C39 (Pre = Launch-8, Post = Launch+36). All other 33 animals have exactly one RFID; no RFID is shared between animals (`checks/f1_478.out`).
OSD-343 `s_OSD-343.txt`: `20181018_lia_tissues_beh_POS_22` Source GC2, Quadriceps femoris, Ground Control; `20181018_lia_tissues_beh_NEG_22` Source GC2, Comment[Animal ID] GC2, Quadriceps femoris, Space Flight. It is the only one of 80 rows whose factor contradicts its Source Name (39 GC rows and 40 F rows agree) (`f3_343b.out`). Consequence: quadriceps has 19 Ground Control and 21 Space Flight rows instead of 20/20; every other sample number has its NEG and POS partner with the same label.

## What the original deposit and paper say
OSD-478 raw files in the study folder: `LSDS-34_Gait_Left_Fore_GOOD_RAW_with_RFIDs.xlsx` and `..._Left_Hind_...`: RFID is written once per animal on its Pre row; for flight animal Group 1 ID 3 (= F4) it is "2C38"; the Post row is blank. The value 2C39 appears nowhere in the raw workbooks (53 RFIDs listed per workbook, all unique). `LSDS-34_Gait_willeyTRANSFORMED.csv` (NASA-derived) has 2C39 on the Post rows. So 2C39 is introduced during transformation or curation. No source for OSD-343 beyond the table was found.

## Method
Tabulated RFID by Source Name; opened both raw workbooks with openpyxl; for 343 cross-checked Source Name prefix against Factor Value.

## Result
478: 1 animal, 4 rows (2 of 4 carry 2C39). 343: 1 row of 80.

## Innocent explanations considered
478: a replaced tag between pre and post flight (tag swap is a real husbandry event); against: the raw deposit lists one tag, and the study documents no re-tagging; 2C39 is a one-character neighbour of 2C38 (typo-like) and unique to the transformed file. 343: a true flight/ground split of one animal is impossible, and the sample number pairs NEG/POS of one extract.

## Verdict
478: CONFIRMED (inconsistency); correct tag most probably 2C38 (CONFIRMED IN PART as to which value is right, medium confidence). 343: CONFIRMED.

## Who appears to be wrong
478: NASA's transformation/curation of RFID (not the depositor's raw workbook). 343: NASA's sample table (or the depositor's file, not independently available).

## Correction to request
OSD-478 `s_OSD-478.txt`, `Comment[RFID]`, rows F4_LH_Post and F4_LF_Post: 2C39 -> 2C38 (and the two F4 Post rows of `LSDS-34_Gait_willeyTRANSFORMED.csv`). OSD-343 `s_OSD-343.txt`, `Factor Value[Spaceflight]` of `20181018_lia_tissues_beh_NEG_22`: Space Flight -> Ground Control (and check the processed data file for the same label).

## Five-minute check
478: filter Source Name = F4, compare the RFID column of Pre and Post rows. 343: filter Sample Name ends "_22"; compare the two Spaceflight values and the Source Name GC2.

## Confidence
478: high that it is inconsistent, medium on 2C38. 343: high.

## Scripts and outputs
`checks/f1_478.py/.out`, `f2_478.py/.out`, `f3_343.py/.out`, `f3_343b.py/.out`.
