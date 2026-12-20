# Consolidated verification of the 71 second-batch candidates (N01-N71)

Compiled 19 December 2026 from the three first checks (y1, y2, y3), the second independent check (x5) and the checks listed in section (vii). Standard and verdict words: `how-it-was-tested/PROTOCOL.md`. Table of all 71: `consolidated.csv` (same folder). Paths are relative to `second-batch/` unless they start with `data/`.

Tier: 1 = changes which group or condition a sample belongs to, or a processed result built on a wrong value; 2 = a wrong value a careful user would trip over; 3 = cosmetic or internal inconsistency. For candidates not confirmed the tier is not given; for CANNOT DETERMINE it is the tier if the claim were true. Tiers are the checks' `tier_after_check`, except N53 (check gave 2; raised to 1 because the processed groups are built on the wrong location) and N57 (kept at 1).

Mapping of the second check's sheets to candidates (worked out from study numbers and content): S1=N12, S2=N04, S3=N01, S4=N53, S5=N57, S6=N52, S7=N28, S8=N30, S9=N34 (part a) and N35 (part b), S10=N38, S11=N36 (part 1) and N25 (part 2), S12=N16 (weights) and N21 (run sheet). Twelve sheets cover fifteen candidates.

## (i) Totals

| Final verdict | Tier 1 | Tier 2 | Tier 3 | Not given | Total |
|---|---|---|---|---|---|
| CONFIRMED | 4 | 7 | 17 | 0 | 28 |
| CONFIRMED IN PART | 1 | 5 | 21 | 0 | 27 |
| NOT CONFIRMED | - | - | - | 12 | 12 |
| CANNOT DETERMINE (tier if true) | 1 | 1 | 2 | 0 | 4 |
| All | | | | | 71 |

No candidate is ALREADY CORRECTED: every first check and x5 found the live ISA files (and, for the files they re-fetched, the processed files) byte-identical to the 17 December copies.

Of the 55 candidates confirmed or confirmed in part, these are instances of, or overlap with, findings already in the report of 18 December: N10 (F3, same 0.66G values), N26 (F5 mechanism, new studies OSD-240 and 241), N46 (f20 = C6/F5; B1 a new instance of F5), N61 (F4; the report's F4 text already says OSD-74 and OSD-117 mix units only on zero-dose rows, which is harmless), N47 and N51 (F-family conventions, no wrong value), N52 (OSD-515 F7-F9 and V9 = A4; the rest is new), N65 (category B6). N57 is related to A6 but is a different fault. All others are new to the 42.

## (ii) Confirmed, tier 1 (4)

Confirmed by the first check and, where a second check exists, by it too. All four have a second check.

### N01. OSD-532, MHU-1 plasma cell-free RNA: one flown animal recorded as '1G on Earth'

1. **What the record says.** `s_OSD-532.txt`: MHU1_MG6 has Factor Value[Spaceflight] = Space Flight and Factor Value[Altered Gravity] = 1G on Earth. MHU1_MG1-MG5 are Space Flight with uG, MHU1_AG1-6 Space Flight with 1G by centrifugation, MHU1_GC1-5 Ground Control with 1G on Earth. 'Space Flight' with '1G on Earth' occurs on no other row.
2. **What it should say.** Altered Gravity = uG for MHU1_MG6.
3. **How we know.** GEO record GSM6594654 (the sample NASA lists as MHU1_MG6) gives the treatment as Microgravity. The tag MG means microgravity. Live ISA file identical to our copy. Evidence: `y1/claims/N01.md`, `x5/claims/S3.md` (`x5/checks/s3_a.py`, `s3_a.out`).
4. **How many.** 1 of 17 samples (1 of 6 MG animals).
5. **What it does to an analysis.** A flown microgravity animal is counted with the 1 g Earth group in a 6 / 6 / 5 design (MG, AG, GC). Anyone grouping on the Altered Gravity factor puts MG6 in the wrong group. Who is wrong: NASA's metadata.
Five-minute check: open GSM6594654 on GEO (treatment: Microgravity); open `s_OSD-532.txt`, filter Source Name MHU1_MG*; MG6 alone differs.

### N04. OSD-289, MHU-1 and MHU-2 thymus: tag F10 twice, and the six MHU-2 flight samples have their microgravity and artificial-1g labels exchanged

1. **What the record says.** `s_OSD-289.txt`, MHU-2 flight rows: MHU2_F4 / F5 / F10 carry sample IDs SAMD00185347 / 348 / 349 and Altered Gravity '1G by centrifugation'; MHU2_F1 / F2 / F10 carry SAMD00185350 / 351 / 352 and 'uG'. Tag MHU2_F10 is therefore on two rows with different gravity groups.
2. **What it should say.** SAMD00185347-349 are the microgravity group (uG); SAMD00185350-352 are the 1G-by-centrifugation group. Which of the two F10 rows is the real F10 cannot be told from public data (JAXA or the Tsukuba laboratory that deposited the data could say).
3. **How we know.** The DDBJ deposit (project PRJDB8770) titles SAMD00185347-349 'mg' (microgravity) and 350-352 'ag'. Two independent readouts of NASA's own expression table agree with the deposit and not with NASA's labels: histone and cell-cycle gene scores (NASA '1G' triple lowest, as the MHU-1 microgravity group is) and projection on the MHU-1 MG-minus-AG axis (NASA '1G' triple ranks 1 of 20 partitions for microgravity-likeness). The second check tied the raw-file checksums of NASA's FLT_1G files to the DDBJ 'mg' runs. Limit: 3 v 3. Evidence: `y1/claims/N04.md` (`y1/checks/n04_thymus.py`, `.out`), `x5/claims/S2.md` (`x5/checks/s2_a_md5.out`, `s2_b_expr.out`, `s2_c_control.out`).
4. **How many.** F10: 2 rows. Labels: 6 of 6 MHU-2 flight thymus samples.
5. **What it does to an analysis.** Every microgravity v artificial-gravity contrast in OSD-289 (and the derived SampleTable, contrasts and differential-expression tables) has its sign reversed for MHU-2; one thymus sample cannot be tied to an animal. Who is wrong: NASA's metadata.
Five-minute check: filter Source Name = MHU2_F10 in `s_OSD-289.txt` (two rows); compare `Comment[Original Submitted Sample Name]` SAMD00185347-352 with the DDBJ sample titles.

### N12. OSD-702, RR-1 quadriceps tendon (atomic force microscopy): flight and ground labels contradict the animal

1. **What the record says.** `s_OSD-702.txt`, Factor Value[Spaceflight]: all five rows of M24 (M24QUL2_Trial5_1..5) are Ground Control; M25QUL2_Trial6_1 is Ground Control (its other four rows Space Flight); M34QUL2_Trial3_1 and M40QUL2_Trial6_1 are Space Flight (their other four rows Ground Control).
2. **What it should say.** M24 (5 rows) and M25_1: Space Flight. M34_1 and M40_1: Ground Control.
3. **How we know.** The depositor's own files in the study: `LSDS-99_Atomic_Force_Microscopy_Vial Naming.xlsx` (column F, Tendon Group) and `..._Master Data Sheet.xlsx` (sheet 'Sensitivity Calculations', column 'GC or SF', joined to NASA's rows by trial and micrograph number). The two sheets agree with each other and differ from NASA's table in exactly 8 of 38 rows; the other 30 agree. Evidence: `y1/claims/N12.md` (`y1/checks/n12_xlsx.py`, `n12b_groups.py`, `n12c_join.py`), `x5/claims/S1.md` (`x5/checks/s1_b.py`, `s1_b.out`).
4. **How many.** 8 of 38 sample rows; 4 of 7 animals.
5. **What it does to an analysis.** NASA's table shows 2 clean flight animals (M29, M30) and counts M24 as ground; correctly there are 4 flight animals (M24, M25, M29, M30) and 3 ground (M34, M39, M40). Any flight v ground comparison of tendon mechanics is built on the wrong groups for 4 animals. Who is wrong: NASA's metadata (curation step); the depositor's sheets are consistent.
Five-minute check: in `s_OSD-702.txt` sort by Source Name and read the Spaceflight factor for M24, M25, M34, M40; compare with the vial-naming workbook in the study files.

### N53. OSD-561 (cerebellum) and OSD-562 (hippocampus), RRRM-2: Euthanasia Location wrong for eight rows, and NASA's groups built on it

1. **What the record says.** Factor Value[Euthanasia Location]: in `s_OSD-561.txt` the five old ISS-T flight animals FO11, FO12, FO13, FO15, FO18 read 'On Earth'. In `s_OSD-562.txt` FO18 and FY10 (ISS-T flight) read 'On Earth' and ground control GO20 reads 'On ISS'.
2. **What it should say.** OSD-561: FO11, FO12, FO13, FO15, FO18 'On ISS'. OSD-562: FO18 and FY10 'On ISS'; GO20 'On Earth'.
3. **How we know.** The same animals (same Source Name) are 'On ISS' in OSD-562, 580 and 771 for the other ISS-T flight animals; the protocol text of OSD-561 and 562 says every ISS-T brain was dissected fresh on the station; FO18 and FY10 were killed on the same days as neighbours recorded 'On ISS'; ground controls are on Earth by definition. The processed groups follow the wrong values: recomputing NASA's log2 fold-change columns with the recorded groups gives |Spearman| 0.86-0.98 (62 contrasts). FO11 is in the sample table but not in NASA's processed data (26 columns in GLDS-556). Evidence: `y3/claims/N53.md` (`y3/checks/n53_n57_groups_and_effect.py`, `.out`, `n53_logfc_vs_groups_OSD-561.csv`, `-562.csv`), `x5/claims/S4.md` (`x5/checks/s4_561_groups.csv`, `s4_561.out`, `s4b_561_29.out`). Second-check limit: its recomputation was done for OSD-561 only.
4. **How many.** 8 rows in the two sample tables (OSD-561: 5; OSD-562: 3); 7 processed samples (4 of 26 in GLDS-556; 3 of 27 in GLDS-557).
5. **What it does to an analysis.** In OSD-561 the group '29 week Space Flight On Earth' holds 7 samples: 4 ISS-T animals killed in orbit and 3 live-return animals; no '29 week Space Flight On ISS' group exists, so the intended ISS-T flight v ISS-T ground comparison (4 v 3) is absent. In OSD-562 six of seven groups are mis-built and one group has a single animal (GO20). Gene lists are small either way (0-11 genes per affected NASA contrast); what changes is what the groups mean. Who is wrong: NASA's metadata and NASA's processing (which followed it).
Five-minute check: open `s_OSD-561.txt` and `s_OSD-580.txt`; compare Euthanasia Location for FO11-FO18 (same Source Name RRRM-2_FL_ISS_nn).

## (iii) Confirmed, tier 2 and tier 3

| id | studies | what is wrong | rows affected | correct value | who is wrong | tier | instance of |
|---|---|---|---|---|---|---|---|
| N02 | OSD-714 | MHU1_GC1-3 Experiment End Date 11-Mar-2016 is before the start date 31-Aug-2016 | 3 of 21 rows | 3 Nov 2016 per the paper (likely day and month swapped) | NASA metadata | 3 | no |
| N05 | OSD-238; OSD-239 | MHU2_F7 carcass weight is 22.4 in OSD-238 and 24 in OSD-239 | 1 of 23 shared animals | unknown which table is right | NASA metadata | 3 | no |
| N09 | OSD-758; OSD-759 | OSD-759 HGC01 euthanasia date 16-Apr; OSD-758 and all other HGC animals 19-Apr | 1 of 12 HGC animals | 19-Apr (as OSD-758) | NASA metadata (OSD-759, probable) | 3 | no |
| N10 | OSD-758; OSD-759; OSD-1003 | OSD-758 and 759 write 0.66G where the description and OSD-1003 say 0.67G | 6 of 6 animals in each of OSD-758 and 759 (and contrast labels) | 0.67G | NASA metadata | 3 | yes: F3 |
| N13 | OSD-48 | OSD-48 pool rows carry the other RR-1 cohort's strain, source and age (NASA pool: age 8; CASIS pool: C57BL/6J, age 8); one Source Name serves two pools | 3 defects in 3 of 6 pool rows | see y1/claims/N13.md | NASA metadata | 3 | no |
| N16 | OSD-270; OSD-352 (siblings OSD-137, 161, 162) | Ground animals G7-G9 carry the carcass weights of baseline animals B7-B9 in OSD-270 and OSD-352 | 3 animals in each of 2 studies | G7 22.1, G8 20, G9 23.2 (OSD-161) | NASA metadata | 2 | no (same kind as C1, different study) |
| N18 | OSD-162 | OSD-162 ground durations are 3-4 days too long against the study's own dates; G6 and G7 completion 21 v 22 May | 7 of 7 ground rows (duration); 2 of 7 (completion) | durations from own dates and siblings; completion 22 May | NASA metadata | 3 | no (distinct from C4) |
| N19 | OSD-137; OSD-163; OSD-161 | OSD-137 F6 completion date 18-May; its own duration of 41 days gives 19-May | 1 row | 19-May | NASA metadata | 3 | no |
| N21 | OSD-270 | OSD-270 run sheet: the values of 'Source Name' and 'Has Tech Reps' are exchanged | 5 of 5 rows | Source Name = RR3_FLT_F1 etc.; Has Tech Reps = False | NASA processing | 2 | no |
| N24 | OSD-240 | OSD-240 UCLA arrival is dated June 2017; splashdown was 3 Jul 2017 and OSD-241 and the text say July | 20 of 20 samples | 04/05 July 2017 | NASA metadata | 3 | no |
| N25 | OSD-240; OSD-241 | GC1-LAR animal tag is 645 in OSD-240 and 646 in OSD-241 | 1 of 20 samples (1 of 19 shared animals) | 0646 (OSD-417 has 0646 and no 0645; inferred, medium-high) | NASA metadata (OSD-240) | 2 | no (same mechanism as F5) |
| N26 | OSD-240; OSD-241 | RFID/ALSDA tags damaged by a spreadsheet: 6.00E+50, 302, 23 | 5 of 39 rows (3 in OSD-240; 2 in OSD-241) | 6E50, 0302, 0023 (OSD-417) | NASA metadata | 3 | yes: new instance of F5 (scientific-notation variant) |
| N27 | OSD-240; OSD-241; OSD-401 | OSD-401 text says 32-week-old animals; paper and field say 30 | text of 1 study | 30 weeks | Original deposit (GEO summary) copied by NASA | 3 | no |
| N28 | OSD-244 (siblings OSD-243, 245, 246, 247, 248) | OSD-244 ISS-T baseline animals have euthanasia date 16-Jan-2018 (the LAR ground date) instead of 09-Dec-2017 | 9 of 57 samples (9 of 9 ISS-T baseline rows) | 09-Dec-2017 | NASA metadata | 2 | no |
| N30 | OSD-246 (siblings OSD-243, 244, 245, 247, 248) | OSD-246 F7 and G6 carry the weights of absent neighbours F6 and G7 | 2 of 44 samples | F7 28.8 g; G6 28.0 g (sibling tables) | NASA metadata/processing | 2 | no |
| N35 | OSD-254 (sister OSD-253) | OSD-254 BSP dissection date has year 2020 or 2021 for 28 samples; study released 2019 | 28 of 80 samples | year 2019 (same day and month in OSD-253 for 27 of 27 comparable) | NASA metadata | 2 | no |
| N38 | OSD-379; OSD-511 | OSD-511 FL3, FL11, FL17 dissection date 18-Jan (the vivarium date) instead of 16-Jan | 3 of 43 samples (3 of 10 flight LAR rows) | 16-Jan-2019 | NASA metadata | 2 | no |
| N42 | OSD-242 (siblings OSD-420, OSD-421) | OSD-242 F1 weight 23.9 against 23.6 g in sibling | 1 sample | unknown (probably OSD-242 wrong) | NASA metadata (probably OSD-242) | 3 | no |
| N43 | OSD-242; OSD-420; OSD-421 | Study text gives 9/18/2018; should be 9/18/2017 | text of 4 studies (OSD-242, 420, 421, 250) | 9/18/2017 | NASA study description | 3 | no |
| N44 | OSD-242 | OSD-242 Viv3 dated 18-Jun (ground date); text and OSD-250 say 22-23 Jun | 1 of 23 samples | 22-23 Jun 2018 | NASA metadata | 3 | no |
| N49 | OSD-462 | OSD-462 UPX assay table lacks rows for VIV V7-V12 although NASA processed them | 6 of 46 UPX samples | add assay rows | NASA metadata | 3 | no |
| N54 | OSD-613 (sister OSD-580, OSD-771) | OSD-613 Duration is 53 days for all ISS-T flight rows; euthanasia date minus launch gives 54-56 for 7 | 7 of 9 ISS-T flight rows | per-animal value from OSD-580 and 771 | NASA metadata | 3 | no |
| N60 | OSD-273 | OSD-273 M53 sample name 'Wcar' against 'WCar' in other rows | 1 of 23 identifiers | WCar | NASA/depositor naming | 3 | no |
| N71 | NASA Environmental Data Application (EDA) API, mission RR-7 telemetry | EDA API telemetry for RR-7, RR-10 (and RR-18) returns every time stamp twice; RR-4/8/17/22 return nothing; no units | RR-7: 21,949 times each twice (43,898 rows); RR-10, RR-18 also | deduplicate; state units | NASA web service | 3 | no (new) |

Second checks of tier-2 items (N16, N21, N25, N28, N30, N35, N38) agree with the first checks on the rows and values; see section (vii) for the N21 and N25 notes.

## (iv) Confirmed in part (27)

| id | studies | part confirmed | part not confirmed | tier | rows affected |
|---|---|---|---|---|---|
| N03 | OSD-289; OSD-714 | windows of the three ground rows differ from the flight rows by convention | any wrong value other than N02 | 3 | 3 of 3 MHU-1 GC rows |
| N06 | OSD-238; OSD-239; OSD-289; OSD-686 | ground start and end dates disagree with the paper | flight dates (17 v 18 Sep are splashdown v euthanasia) | 3 | ground windows in 4 studies |
| N07 | OSD-289 | names and deposit say GC, factor says Vivarium Control | which of the two is right | 2 | 3 of 3 MHU-2 ground thymus rows |
| N08 | OSD-238; OSD-239; OSD-686 | '16-18 week old' in OSD-238/239 text | the 5-week (purchase) and 9-week statements, which are right | 3 | text of 2 studies |
| N14 | OSD-397; OSD-419; OSD-164 | the sentence 'simultaneously euthanized' conflicts with the dated fields | the dates in OSD-419 and 164, which are right | 3 | text of OSD-397 |
| N17 | OSD-270 | 3 bulk heart rows differ from other dates for the same animals | which date is true (not provable from public data) | 2 | 3 of 270 rows |
| N20 | OSD-163 (RR-3); OSD-245 vs five sister studies (RR-6) | Basal Duration differs between sister studies | that either value is wrong | 3 | 6 rows (OSD-163); 20 rows (OSD-245) |
| N23 | OSD-137 | the sentence 'dissected at time of launch' is wrong | the table, which is right | 3 | text only (table right) |
| N29 | OSD-243 | one first-day date is given for a 4-day window (19 of 53 rows) | a per-animal date (not recoverable) | 3 | 19 of 53 rows |
| N31 | OSD-244; OSD-245; OSD-246; OSD-247 | 10 dissection dates differ by 1-2 days from the majority | which date is right; F7 in OSD-245/246 left unresolved | 3 | 10 samples (7 OSD-244; 2 OSD-247; 1 OSD-245); F7 in 245/246 unresolved |
| N32 | OSD-243; OSD-244; OSD-245; OSD-246; OSD-247; OSD-248 | one record gives both 32 and 36 weeks | the field value 36, which is supported; 32 may be age on arrival | 3 | text of 7 studies |
| N34 | OSD-254 (sister OSD-253) | OSD-253 and OSD-254 disagree on the euthanasia date of exactly these 5 of 77 shared animals (27-Jul v 25-Jul-2018) | that OSD-254 is the wrong one (likely, not proved; the laboratory sheet would settle it) | 2 | 5 of 80 samples (F2, F6, F10, F14, F18) |
| N45 | OSD-242; OSD-420; OSD-421 | one first-day date for an 18-20 Jun window (24 rows) | per-animal dates (unknown) | 3 | 24 ground rows (OSD-242, 420, 421) |
| N46 | OSD-242; OSD-478; OSD-583 | f20: leading zero lost, 0455 confirmed by OSD-583 (already reported as C6/F5) | B1 (OSD-242): 0906 is inferred only | 3 | f20: 4 rows OSD-478; B1: 1 row OSD-242 |
| N47 | OSD-612 | the facts: 5 GMT and 5 EST times in one column | any wrong value (ground EST equals flight UTC within 1 minute) | 3 | 10 of 10 times (format only) |
| N50 | OSD-563; OSD-564; OSD-612 vs OSD-899; OSD-900 | same animals are '18-19' in OSD-612 and '19-20' in OSD-899/900 | which is right (both within rounding of the dates) | 3 | 15 rows |
| N51 | OSD-900; OSD-612; OSD-462; others of RR-10 | the format differences exist (dates, spellings, genotype class, OSD-462 lacks date and age fields) | any wrong value | 3 | 7 studies; 30 date rows of OSD-900 |
| N52 | OSD-515; OSD-512 (other RR-23 studies) | OSD-512: liver in 7 named adrenals (the claim said adipose, which is not supported); OSD-515: foreign muscle, heart and airway signal in 7 animals, 3 already reported | that any sample reaches 10% of reads from another tissue by our panels; the tissue identity of the contaminant is an inference | 2 | OSD-512: 7 of 27 animals (liver); OSD-515: 7 of 27 animals flagged by consolidation check, 3 of them already reported |
| N55 | OSD-771 (siblings OSD-561, 562, 580) | 'after 3 days' in OSD-771 text is a typo for 32; 33 in 561/562/580 disagrees with their own text and with 32+24=56 | certainty that 33 is wrong in 22 LAR rows (medium) | 3 | 1 sentence (771); 22 LAR flight rows in 561/562/580 |
| N56 | OSD-771 (and OSD-580, 561, 562, 613) | text 55-58 days equals fields 53-56 plus 2 days (loading v launch) | any wrong value; documentation ambiguity only | 3 | text of 5 studies v per-animal fields |
| N57 | OSD-561; OSD-580; OSD-771 | pooling of ISS-T and live-return ground, basal and vivarium controls in 4 of 4 studies; heart cohorts differ (both age strata) | any wrong value; the kidney DESeq2 result exists only as an unreviewed x5 output file; brain (3 v 3) cannot show it | 1 | 4 of 4 studies; all flight v ground contrasts of 580 and 771 |
| N59 | OSD-273 (siblings OSD-272, 274) | protocol text says dissection times were recorded but no field exists | a wrong value | 3 | 3 studies |
| N61 | OSD-74; OSD-117 (and two further dose columns) | two units (gray, centigray) in one dose column | any wrong value (only on zero-dose rows) | 3 | OSD-74 18 of 45 rows; OSD-117 3 of 15 |
| N62 | OSD-95; OSD-225 | OSD-225 gives mSv in an absorbed-dose field | an error: it is the authors' unit; OSD-95 'dose' is a drug concentration and is right | 3 | OSD-225 3 of 3 rows (OSD-95 not an error) |
| N65 | OSD-759 | HGC07 optic nerve is an outlier (Xist 9.56 v at most 5.74, normal Y genes) | that it holds another animal's RNA; cause unknown; retina of the same animal is normal | 2 | 1 of 35 optic-nerve samples |
| N67 | OSD-480 | 168 of 408 rows say 6 days growth against the record's 120 h text; 8 samples have no library | which growth time is right | 3 | 168 of 408 rows; 8 of 408 samples |
| N69 | OSD-65 | each of 46 rows holds both session dates | a wrong value; the sample's own session is not given | 3 | 46 of 46 rows |


## (v) Not confirmed and cannot determine, one line each

| id | studies | verdict | reason |
|---|---|---|---|
| N15 | OSD-47 | NOT CONFIRMED | OSD-47 dates are a study-level span (Initiation/Completion), not per-animal euthanasia dates; documentation gap only. |
| N22 | OSD-270 | NOT CONFIRMED | The habitat field names the hardware type; the text says ground used identical hardware. |
| N36 | OSD-253 | NOT CONFIRMED | The OSD-253 field holds only the last 4 characters of the tag. One duplicated value among 112 is expected about once in 10 tables of this size (about 9%); no full tag is public. First check (y2) said CONFIRMED; second check (x5) NOT CONFIRMED; weaker verdict kept (section vii). |
| N37 | OSD-253; OSD-254 | NOT CONFIRMED | The record itself explains carcass sectioning at KSC against tissue dissection in February 2019. |
| N39 | OSD-379; OSD-511 | NOT CONFIRMED | 39 against about 40 days is an explicit approximation in the text. |
| N41 | OSD-793; OSD-904 to OSD-933 (28 RRRM-1 studies; OSD-905 read) | NOT CONFIRMED | Ground and vivarium rows carry the flight-matched interval by design; ISS rows blank. Wording only. |
| N48 | OSD-612 (sister OSD-563, 564, 462) | NOT CONFIRMED | F9 is used only in the two single-nucleus assay tables; the text says so (4 flight WT for bulk, 5 for single-nucleus). |
| N58 | OSD-235; OSD-236 (and OSD-272, 273, 274) | NOT CONFIRMED | The claim compared NASA's numbers for the wrong groups; the paper's n corresponds to other groups (liver 6619/4397/2255, quadriceps 537/2553/11); NASA's log2 fold-changes follow NASA's counts. Method difference, not an error. |
| N63 | OSD-97; OSD-131; OSD-158; OSD-232; OSD-161; and OSD-98, 102, 103, 105 | NOT CONFIRMED | The sample tables of OSD-97, 131, 158, 190, 232 are filled; the 2 blanks in OSD-161 are empty pools. (The web-service JSON omits organism: section vi.) |
| N64 | OSD-374 | NOT CONFIRMED | Pooling of two hippocampi per library is in the protocol text and the assay table. |
| N68 | OSD-223 | NOT CONFIRMED | The record states 0.76 g = cassette position 3; the paper's 0.53/0.65/0.88 g are other positions and not in OSD-223. (The paper's sample numbers do not match the deposit: left open.) |
| N70 | OSD-48 | NOT CONFIRMED | The M21-M22 slide has an extra non-liver fragment, so does the M25-27 slide; no evidence of a wrong animal. |
| N11 | OSD-758; OSD-759 | CANNOT DETERMINE | Dates fit the text only under UTC; splashdown time and the laboratory's dissection times are needed. |
| N33 | OSD-243; OSD-244; OSD-245; OSD-246; OSD-247; OSD-248 | CANNOT DETERMINE | RR-6 ground dates fit the planned 12-Dec launch and the slip to 15-Dec; no primary source states the ground euthanasia dates. Tier 1 if it were an error. |
| N40 | OSD-379 | CANNOT DETERMINE | No evidence either way for the single 29-Dec date of 20 HC_ISS animals. |
| N66 | OSD-480 | CANNOT DETERMINE | Main-text ANOVA df=3 matches the four runs in the sheet; Fig. S4 (five runs A-E) could not be retrieved (PMC and journal block automated download). |

## (vi) New leads that nobody has checked to the standard (all UNVERIFIED)

Each was reported by one check only, outside its starting statement. None has a second check. None counts as a finding until it has one.

1. UNVERIFIED (y1). OSD-714, 289, 288 and 532 record the MHU-1 ground controls as C57BL/6NCrl; the paper (Shiba 2017, PMC5589811: "Stock #000664 ... Charles River Japan") and DDBJ BioSample SAMD00467143 give C57BL/6J. Not verified by y1 itself. Resembles the already reported C11 (two substrains for the same mice); not compared.
2. UNVERIFIED (y1). G9 dissection date is 15-Sep in OSD-270 and 16-Sep in OSD-161 (extra to N17).
3. UNVERIFIED (y2). OSD-249 (RR-6 fecal) ISS-T GC 2: Launch and Euthanasia both 09-Dec-2017 (baseline dates; all other ISS-T GC rows 12-Dec-2017 and 03-06 Feb 2018) and Dissection 24-May-2018 (22-May in OSD-243, 244, 245, 247, 248). Source: NEW 1. y2 says it checked the live file; there is no second check.
4. UNVERIFIED (y2). OSD-249 ISS-T GC 7 carcass weight 28 against 22.3 in OSD-243, 244, 245, 247, 248 (`y2/checks/rr6_dissection_weights.out`).
5. UNVERIFIED (y2). The text of the RR-6 investigations (OSD-243 to 249) says LAR flight and LAR ground were processed on 1/16/18; every table gives LAR flight 17-Jan-2018 and ground 16-Jan-2018. One is wrong. y2 confidence: medium.
6. UNVERIFIED (y3). The web-service JSON (`/osdr/data/osd/meta/<n>`) omits the organism characteristic for all 87 samples of OSD-97, 131, 158 and 232, although the downloadable sample tables have it (E1 type: web service returns less than the files). Source: `y3/claims/N63.md`.
7. UNVERIFIED (y3). EDA telemetry: RR-18 has 54,951 time stamps once, 45,037 twice and 813 three times; RR-20 and RR-28 have 3 and 7 duplicates; VEG-01B returns nothing (extends N71, which is confirmed for RR-7). Source: NEW-4.
8. UNVERIFIED (y3). OSD-899: all 10 flight rows read 'Not Available' for euthanasia date; OSD-667 and OSD-900 give 02/03-Jan-2021 for the same flight animals.
9. UNVERIFIED (x5). OSD-702: M24, M25 and M40 share carcass weight 20.75 g. Possibly a trace of the N12 label problem; not examined.
10. UNVERIFIED (our own, from this consolidation). In OSD-515 the unnormalised count table has 30 columns (27 animals; F6, G1, V1 each with two technical-replicate columns), but NASA's SampleTable and normalised table list 25 samples: F2 and F6 and the second replicate columns are absent (`data/OSD-515/`, header lines). Not examined beyond the headers; the report's section on samples left out of processed tables may already cover it.

Items found by checks and already folded into a candidate are not repeated here: y3 NEW-1 and NEW-2 (now N52), NEW-5 (N67), NEW-7 (N53); y1 OSD-162 G6 completion (N18); x5 spreadsheet damage in OSD-240/241 (N26) and OSD-512 contamination (N52). x5 also reports that the 2021 dates of the OSD-253 ground-control reruns are legitimate (not an error).

## (vii) Disagreements settled, and how

Scripts and outputs are in `consolidation/checks/`.

### a. OSD-515 thymus contamination (y3 claim N52 against x5 S6)

What the two said. y3 named G7, V7 and V9 (the claim's list) as carrying muscle or heart signal and added G2; it counted 7 of 25 samples. x5 named F7, F8, F9 as strong, G2, G7, V7 as weaker, and said no sample reached 10% of reads from another tissue by its panels. Reading both sets of scripts shows they do not conflict about animals: x5's first pass flagged muscle in F7, F8, F9, G2, G7, V7 and its own share table gives V9 the highest heart value (4.5 on its scale); y3 tested the claim's three samples plus the known F7-F9 and found G2 by scanning. They differ in wording and in the question asked (y3: gene-level fold change against the study median; x5: estimated share of reads from a tissue). Neither said a sample reached 10%.

Our computation (`consolidation/checks/c1_osd515_shares.py`, output `c1_osd515_shares.out` and `c1_osd515_shares.csv`). Data: `data/OSD-515/GLDS-515_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv` (current-generation unnormalised counts; 30 columns, 27 animals; each column treated on its own). Gene sets as given (all genes found): muscle Acta1, Myh1, Myh2, Myh4, Tnnt3, Ckm, Mylpf; heart Myh6, Tnnt2, Nppa; liver Alb, Apoa1, Ttr; airway Scgb1a1, Sftpc, Krt5; thymus Cd3e, Cd4, Cd8a, Rag1, Ptcra, Themis. Share = counts of the set's genes / counts of all genes in that column. Threshold fixed before looking: a sample is flagged for a foreign set if its share is more than 10 times the median of the other columns AND above 0.1% of reads. Medians of the others: muscle 0.0017%, heart 0.0030%, liver 0.0001%, airway 0.011%, thymus 0.54%.

| column | muscle % | heart % | liver % | airway % | thymus % | thymus v median | flagged for |
|---|---|---|---|---|---|---|---|
| FLT_F1 | 0.002 | 0.020 | 0.000 | 0.006 | 0.709 | 1.35 | |
| FLT_F2 | 0.002 | 0.000 | 0.000 | 0.004 | 0.660 | 1.25 | |
| FLT_F3 | 0.001 | 0.001 | 0.000 | 0.005 | 0.400 | 0.72 | |
| FLT_F4 | 0.002 | 0.015 | 0.000 | 0.011 | 0.666 | 1.27 | |
| FLT_F5 | 0.003 | 0.001 | 0.000 | 0.030 | 0.816 | 1.55 | |
| FLT_F6_techrep1 | 0.003 | 0.001 | 0.000 | 0.028 | 0.678 | 1.29 | |
| FLT_F6_techrep2 | 0.003 | 0.001 | 0.000 | 0.023 | 0.668 | 1.27 | |
| FLT_F7 | 0.098 | 0.022 | 0.000 | 0.169 | 0.059 | 0.11 | airway |
| FLT_F8 | 0.194 | 0.012 | 0.000 | 0.177 | 0.052 | 0.09 | muscle, airway |
| FLT_F9 | 0.181 | 0.101 | 0.000 | 0.175 | 0.130 | 0.23 | muscle, heart, airway |
| GC_G1_techrep1 | 0.001 | 0.002 | 0.000 | 0.005 | 0.801 | 1.52 | |
| GC_G1_techrep2 | 0.001 | 0.002 | 0.000 | 0.005 | 0.798 | 1.52 | |
| GC_G2 | 0.228 | 0.021 | 0.000 | 0.047 | 0.557 | 1.06 | muscle |
| GC_G3 | 0.008 | 0.015 | 0.000 | 0.009 | 0.606 | 1.15 | |
| GC_G4 | 0.001 | 0.001 | 0.000 | 0.071 | 0.399 | 0.72 | |
| GC_G5 | 0.001 | 0.002 | 0.000 | 0.009 | 0.788 | 1.50 | |
| GC_G6 | 0.001 | 0.000 | 0.000 | 0.005 | 0.526 | 0.95 | |
| GC_G7 | 0.120 | 0.017 | 0.000 | 0.003 | 0.262 | 0.47 | muscle |
| GC_G8 | 0.001 | 0.017 | 0.000 | 0.008 | 0.724 | 1.38 | |
| GC_G9 | 0.013 | 0.001 | 0.000 | 0.010 | 0.827 | 1.57 | |
| VIV_V1_techrep1 | 0.001 | 0.000 | 0.000 | 0.059 | 0.462 | 0.83 | |
| VIV_V1_techrep2 | 0.001 | 0.000 | 0.000 | 0.059 | 0.442 | 0.79 | |
| VIV_V2 | 0.002 | 0.027 | 0.000 | 0.011 | 0.296 | 0.53 | |
| VIV_V3 | 0.002 | 0.004 | 0.000 | 0.010 | 0.288 | 0.52 | |
| VIV_V4 | 0.001 | 0.000 | 0.000 | 0.013 | 0.594 | 1.13 | |
| VIV_V5 | 0.002 | 0.005 | 0.000 | 0.011 | 0.681 | 1.29 | |
| VIV_V6 | 0.001 | 0.000 | 0.000 | 0.012 | 0.334 | 0.60 | |
| VIV_V7 | 0.170 | 0.021 | 0.000 | 0.069 | 0.236 | 0.42 | muscle |
| VIV_V8 | 0.001 | 0.011 | 0.000 | 0.007 | 0.392 | 0.70 | |
| VIV_V9 | 0.012 | 0.079 | 0.000 | 0.122 | 0.166 | 0.30 | airway |

(Liver is below 0.001% in every column and is shown as 0.000.)

Result. Flagged: 7 of 27 animals: F7, F8, F9 (flight), G2 and G7 (ground control), V7 and V9 (vivarium). Not flagged: the other 20 animals. Three of the seven are flight animals; four are not. Details that the rule makes visible: F7 is flagged through airway genes only (its muscle share, 0.098%, is just under the 0.1% floor); V9 is flagged through airway genes only (its heart share, 0.079%, is 26 times the median but under the floor, so by this rule V9 is not flagged for heart); G4 (airway 0.071%) and V1 (0.059%) are under the floor. Thymus-gene share is 0.09 to 0.23 of the median in F7, F8, F9, 0.30 in V9, 0.42 in V7, 0.47 in G7 and 1.06 in G2 (G2 keeps its thymic signal). Whole-column shares of these few genes are at most 0.23% of reads, so no animal comes near 10% of reads from another tissue by these sets, which agrees with x5; the number is the share of seven or three marker genes and not a tissue fraction.

Settled: both first and second checks were right on the animals. The animals to name are F7, F8, F9, G2, G7, V7, V9 (7 of 27). x5's statement that none reached 10% of reads stands. The verdict for N52 is CONFIRMED IN PART (OSD-512 liver confirmed by both: the same seven animals F5, F7, G1, G9, V1, V4, V5; the claim's 'adipose' is not supported by either).

What the report of 18 December already named (A4): flight thymus samples F7, F8 and F9 carry muscle and heart transcripts and have thymus-cell genes at 12%, 10% and 23% of the study median; 3,947 significant genes fall to about 370 without them; a request for a flag on F7-F9 and 'a note on VIV_V9, which is a milder case'. New here: G2, G7 and V7 (ground and vivarium animals) carry the same kind of signal, so the foreign tissue is not confined to flight samples (4 of the 7 are not flight); V9 is measured rather than only noted; all of OSD-512 (liver in 7 of 27 adrenal animals) is not in the 42. A4's statement that the flight effect is carried by F7-F9 is not changed by this.

### b. RRRM-2 ground cohorts (y3 N57 against x5 S5)

What the two said. y3: ISS-T ground v live-return (LAR) ground, OSD-580 heart young 2,382 genes (old 22), OSD-771 kidney young 1,415 (old 258). x5: OSD-580 heart young 6,638, old 3,077. Both use the same ten animals per age stratum (5 ISS-T v 5 LAR; the names carry cohort and age). The difference is the test, not the samples.
- y3 (`y3/checks/n53_n57_effect.py`, `n57_pooled_vs_matched.py`): Welch t-test on log2(NASA normalised counts + 1), Benjamini-Hochberg FDR below 0.05, genes with median above zero over all 78 columns (22,436 genes), file `GLDS-573_rna_seq_Normalized_Counts.csv`.
- x5 (`x5/checks/s5_de.py`, `gl.py`): DESeq2 (pydeseq2) on RSEM counts (`GLDS-573_rna_seq_RSEM_Unnormalized_Counts.csv`), padj below 0.05, genes with at least 10 counts in at least 3 of the ten samples (17,315 young; 17,221 old). Both files are the older-generation tables, the only ones OSD-580 has.
Check run (`c2_rrrm2_heart_reconcile.py`, `.out`; one tissue, no new DESeq2 run): x5's stored DESeq2 results give 6,638 (young) and 3,077 (old) at padj below 0.05; y3's test reproduced exactly gives 2,382 and 22; y3's test on x5's gene filter gives 2,844 and 28. At raw p below 0.001 the Welch test gives 952 and 211 (y3 filter) and 917 and 192 (x5 filter), against 1,355 and 305 in x5's own Welch count; a permutation null (250 relabellings, x5) has median 4-5 and 95th percentile 15-25 genes. So the samples and the cohort difference agree; the large gap between 22 and 3,077 in the old stratum is the lower power of a t-test on 5 v 5 after multiple-testing correction against DESeq2's moderated count model.

The one number to quote: **in OSD-580 heart, 12-week animals, the five ISS-T ground controls differ from the five live-return ground controls in 6,638 genes (DESeq2 on the RSEM counts of GLDS-573, adjusted p below 0.05, 17,315 genes tested; 4,771 at below 0.01).** Support to state with it: a permutation test on the same animals finds 1,355 genes at p below 0.001 against a null median of 5; a more conservative Welch t-test gives 2,382 at FDR 0.05. Do not quote the old-animal number as 22 or 3,077 without the method. Kidney (OSD-771): y3's Welch figures are 1,415 (young) and 258 (old). x5's kidney DESeq2 job finished after its sheet S5 was written (so S5 says 'not run'); its output `x5/checks/s5_kidney.out` and `s5_kidney_gc_cohorts.csv` gives 3,730 (young) and 2,263 (old) genes at padj below 0.05, permutation p-count 0.004 in both; we have read these numbers but not re-run or reviewed that job, so quote them only as 'x5 output, not reviewed' and keep the heart figure as the single headline. Brain (OSD-561, 562): 3 v 3, nothing detectable by y3; x5's partial brain run gave 201 genes at 12 weeks and 13 at 29 weeks (OSD-561, unreviewed), so state only that brain is underpowered. Verdict wording for N57: CONFIRMED IN PART: the pooling is real in 4 of 4 studies and the heart cohorts differ; it is an undocumented design choice, not a wrong value.

### c. Weaker verdicts kept
- x5 S11(1) NOT CONFIRMED against y2 N36 CONFIRMED: kept NOT CONFIRMED. We checked `data/OSD-253/.../s_OSD-253.txt` column `Comment[RFID (last 4 digit)]`: 112 rows, 4E12 occurs twice, no other duplicate (`c4_note_n36.txt`). The field holds four characters only; the chance of one coincident pair among 112 is about 9% (112 x 111 / 2 / 65,536 = 0.095). y2's argument that every other rerun tag is unique is not evidence of an error. No full tag is public.
- x5 S9(a) CONFIRMED IN PART against y2 N34 CONFIRMED: kept CONFIRMED IN PART. OSD-253 and OSD-254 disagree on the euthanasia date of exactly 5 of 77 shared animals; that OSD-254 (27-Jul) is the wrong one rests on internal pattern and ISS reports, not on primary data. S9(b) (N35) CONFIRMED by both, 28 of 80.

### d. Other differences between the first checks and the second

| item | difference | which is right, and the check |
|---|---|---|
| N21 and S12 run sheet | x5 gave CONFIRMED IN PART for the run sheet because its starting statement also said sample names sit against wrong animals | Both found the same fact: 'Source Name' and 'Has Tech Reps' values exchanged in 5 of 5 rows of the OSD-270 run sheet; sample names stay on the right animal (x5) and y1 never said otherwise. The extra wording was not part of N21. Final CONFIRMED. Check: `x5/claims/S12.md`, `y1/claims/N21.md`. |
| N25 and S11(2) correct value | y2: 0646 (OSD-417 has 0646 and no 0645); x5: 'unresolved' | We counted tag strings in `data/OSD-417/OSD-417_metadata_OSD-417-ISA/s_OSD-417.txt`: 0646 appears 7 times, 0645 not at all. Correct value 0646 is probable (inferred from a third study, not from the laboratory's list). Verdict CONFIRMED either way. |
| N53 and S4 counts | y3: 8 rows wrong, 7 processed (4 of 26; 3 of 27). x5: 8 samples (561: 5; 562: 3) and processed groups | Same rows. We checked: FO11 is in `s_OSD-561.txt` but not in the GLDS-556 SampleTable (26 samples, 27 lines with header) or normalised counts, so 5 rows in the table and 4 processed. Both are right at their own level. |
| N28 and S7 | 9 of 57 samples (y2) against 9 of 9 rows (x5) | Same nine ISS-T baseline animals; different denominators. Both right. |
| N38 and S10 | 3 of 43 samples (y2) against 3 of 10 flight LAR rows (x5) | Same FL3, FL11, FL17. Both right. |
| N34/N35 and S9 | none | 5 of 80 and 28 of 80 agree. |
| N04 and S2 | y1: F10 on 2 rows, 6 of 6 labels; x5: (a) 2 of 18 rows, (b) 6 of 6 | Same finding. 'Which F10 is real' is unresolved in both. |
| N12 and S1, N01 and S3, N16 and S12 (weights), N30 and S8 | none | Rows and values identical. |
| N52 and S6 for OSD-512 | y3: 7 named plus 4 moderate (11 of 27); x5: 7 animals at 10% or more of reads, others 3-5% | Same seven animals F5, F7, G1, G9, V1, V4, V5; the four 'moderate' (V3, F2, V6, G5) are x5's 3-5% group. Both right; not recomputed here. |
| N57 and S5 | y3 CONFIRMED IN PART (tier 1); x5 CONFIRMED (design undocumented) | Weaker kept: CONFIRMED IN PART. Both agree it is a design choice with a large effect and not a wrong value. |

Limits of this consolidation: the OSD-512 shares were not recomputed; the kidney DESeq2 output of x5 (finished after its sheet) was read but not reviewed or re-run; no live service was re-queried (we relied on each check's byte comparison of the live files with the 17 December copies); candidates with a single check (56 of 71) rest on that one check's sheet, which we read for consistency with its verdict line and the register but did not re-run.

## Note added 19 December 2026: gene counts computed from published count tables

The counts of genes differing between the two RRRM-2 ground cohorts (section vii b: 6,638 and 3,077 in heart by one
test) were computed by us from NASA's published count tables. A later check (`<internal working file, not published>`)
found that analyses started from those tables report up to 1.5 times as many significant genes as NASA's own
pipeline, because NASA's pipeline uses per-gene length offsets the published counts do not carry. The direction of
the finding does not depend on this (the stricter test gives 2,382, and a permutation test puts the null at a
median of 5 genes against 1,355 observed), but the larger figures should be quoted as "up to", not as NASA-equivalent
counts.

