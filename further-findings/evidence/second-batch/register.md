# Second batch: register of unverified candidate errors in NASA's OSDR records

Compiled 19 December 2026 from working notes only. Nothing here is verified. Each entry gives the claim as a note made it, the quoted passage, and a first look (is the quoted value really in the named local file; nothing more). No entry has been decided. 71 candidates. Columns of `register.csv` carry the same content; `ranking.md` orders them lists repeats, probable misunderstandings and passages left out.

First-look scale: YES = the quoted value is in the named file and field; PARTLY = some of the quoted values found, others not read or not as quoted; NOT CHECKABLE / FILE NOT FOUND = could not be looked at locally in a few minutes.


## MHU-1 (JAXA, SpaceX-9)

### N01  OSD-532  (tier 1; package 1)

- **Record and field:** s_OSD-532.txt, Factor Value[Spaceflight] and Factor Value[Altered Gravity], Source Name MHU1_MG6
- **Value in the record:** Space Flight + '1G on Earth' for MHU1_MG6 (other MG animals: Space Flight + 'uG')
- **Should be / conflicts with:** Tag MG = microgravity; the Altered Gravity value should be uG (or the tag/group is wrong)
- **Kind:** group label. **Checkable from:** local files.
- **Quoted from the note:** "Note for later: it holds 17 animals, 8 more than the tissue studies ... and animal MG6 is recorded as Space Flight with Altered Gravity "1G on Earth", which contradicts its tag (MG = microgravity): a probable record error (ESTABLISHED value, cause unknown)."
- **Overlap with the first 42:** C5 (sister: group label contradicts tag; OSD-532 not in C5)
- **If true:** One of 17 plasma samples sits in the wrong gravity group (flown microgravity animal counted as a 1 g Earth sample) in a 6 v 6 v 5 design
- **First look:** YES: s_OSD-532.txt: MHU1_MG1 and MG5 = 'Space Flight | uG'; MHU1_MG6 = 'Space Flight | 1G on Earth'

### N02  OSD-714  (tier 3; package 1)

- **Record and field:** s_OSD-714.txt, Comment[Experiment Start Date] / Comment[Experiment End Date], rows MHU1_GC1-3
- **Value in the record:** start 31-Aug-2016, end 11-Mar-2016
- **Should be / conflicts with:** End date precedes start date by almost six months
- **Kind:** date. **Checkable from:** local files.
- **Quoted from the note:** "Dates conflict ... OSD-714: flight 18-Jul / habitation 21-Jul / end 26-Aug-2016; controls start 31-Aug-2016, end 11-Mar-2016 (an end before the start: probable record error)."
- **Overlap with the first 42:** C12 (sister: dates that cannot be right; OSD-714 not in C12)
- **If true:** Cosmetic for expression work; misleads anyone computing duration or timing of the ground controls
- **First look:** YES: s_OSD-714.txt MHU1_GC1 row: start 31-Aug-2016, habitation start 'Not Available', end 11-Mar-2016

### N03  OSD-289; OSD-714  (tier 3; package 1)

- **Record and field:** s_OSD-289.txt Comment[Initiation Date]/[Completion Date] versus s_OSD-714.txt Experiment Start/End Date, MHU-1 ground controls
- **Value in the record:** OSD-289: 25-Sep-2016 to 30-Oct-2016; OSD-714: start 31-Aug-2016
- **Should be / conflicts with:** Two sister studies of the same MHU-1 ground controls give different windows
- **Kind:** date. **Checkable from:** local files.
- **Quoted from the note:** "OSD-289: flight 18-Jul to 26-Aug-2016 ("completion" = splashdown, not dissection), controls 25-Sep to 30-Oct-2016. OSD-714: ... controls start 31-Aug-2016, end 11-Mar-2016."
- **Overlap with the first 42:** none found
- **If true:** Control timing unknowable from the record; no expression consequence
- **First look:** YES: OSD-289 MHU1_GC1-3: 25-Sep-2016 / 30-Oct-2016; OSD-714 MHU1_GC1: start 31-Aug-2016


## MHU-2 (JAXA, SpaceX-12)

### N04  OSD-289 (thymus; sister OSD-238, 239, 686)  (tier 1; package 1)

- **Record and field:** s_OSD-289.txt, Source Name MHU2_F10 (two rows)
- **Value in the record:** MHU2_F10 appears twice: once as 1G (Rep3, Mmus_C57-6J_TMS_MHU2_FLT_1G_Rep3) and once as uG (Rep3, ..._FLT_uG_Rep3)
- **Should be / conflicts with:** One tag cannot be both a 1G centrifuge and a microgravity animal; in OSD-238/239 F10 is a 1G animal, so the uG Rep3 sample belongs to another uG animal (F3, F7, F8 or F9)
- **Kind:** animal identity. **Checkable from:** local files.
- **Quoted from the note:** "Hand decision, new record error: OSD-289 lists Source Name MHU2_F10 twice, once as 1G (Rep3) and once as uG (Rep3). In OSD-238/239 F10 is a 1G animal, so the uG Rep3 sample belongs to another uG animal."
- **Overlap with the first 42:** none found
- **If true:** One thymus sample cannot be attached to its animal; per-animal joins across MHU-2 tissues break for that sample
- **First look:** YES: s_OSD-289.txt has MHU2_F10 | ...FLT_1G_Rep3 and MHU2_F10 | ...FLT_uG_Rep3

### N05  OSD-238; OSD-239  (tier 3; package 1)

- **Record and field:** s_OSD-238.txt and s_OSD-239.txt, Parameter Value[Carcass Weight], animal MHU2_F7
- **Value in the record:** 22.4 g (OSD-238); 24 g (OSD-239)
- **Should be / conflicts with:** Same animal, two weights (all 62 other values agree)
- **Kind:** numeric value. **Checkable from:** local files.
- **Quoted from the note:** "Carcass weight of F7: 22.4 g in OSD-238 and 24 g in OSD-239 (all other 62 values agree). Kept as recorded per study; OSD-686/289 rows copy OSD-238's value."
- **Overlap with the first 42:** none found
- **If true:** Trivial; one of two weights is wrong for one animal
- **First look:** YES: OSD-238 F7 = 22.4; OSD-239 F7 = 24

### N06  OSD-238; OSD-239; OSD-289; OSD-686  (tier 3; package 1)

- **Record and field:** Euthanasia/Initiation/Completion dates and i_Investigation text of four MHU-2 studies
- **Value in the record:** Flight euthanasia 18-Sep-2017 (OSD-238/239) vs completion 17-Sep-2017 (OSD-289); ground windows 14 Feb-23 Mar 2018 (OSD-238), 18 Feb-20 Mar 2018 (OSD-289), 'January 18 to March 22, 2018' (OSD-686 text)
- **Should be / conflicts with:** One ground-control period should have one window; flight completion date is the splashdown date, not the euthanasia date
- **Kind:** date. **Checkable from:** local files.
- **Quoted from the note:** "Euthanasia date of flight animals: 2017-09-18 (238, 239) vs "completion date" 17-Sep-2017 in OSD-289; ... The record gives three different ground windows."
- **Overlap with the first 42:** C12 (sister: date problems)
- **If true:** Ground timing of MHU-2 cannot be reconstructed from the record; matters for any time-of-day or delay analysis
- **First look:** PARTLY: OSD-289 18-Feb/20-Mar-2018 yes; OSD-238 euthanasia 23-Mar-2018 and OSD-686 text 'January 18 to March 22, 2018' yes; OSD-238 start 14-Feb not displayed

### N07  OSD-289  (tier 2; package 1)

- **Record and field:** s_OSD-289.txt, Sample Name token 'GC' vs Factor Value[Spaceflight], animals MHU2_G1-G3
- **Value in the record:** Sample names ...GC_1G... with Factor Value 'Vivarium Control'
- **Should be / conflicts with:** Sample-name token says ground control; the factor says vivarium control (OSD-238 agrees with the factor)
- **Kind:** group label. **Checkable from:** local files.
- **Quoted from the note:** "OSD-289 names the vivarium animals G1-G3 "GC" in the sample name but "Vivarium Control" in the factor; OSD-238 agrees with the factor."
- **Overlap with the first 42:** none found
- **If true:** Someone grouping by sample name would pool vivarium animals with habitat ground controls
- **First look:** YES: s_OSD-289.txt MHU2_G1-G3: sample name 'Mmus_C57-6J_TMS_MHU2_GC_1G_Rep1..3', Factor Value 'Vivarium Control'

### N08  OSD-238; OSD-239; OSD-686  (tier 3; package 1)

- **Record and field:** Age: Characteristics[Age at Launch] (9) vs i_Investigation text of OSD-686 ('Five-week-old ... at purchase') and OSD-238/239 ('Twelve 16-18 week old male mice')
- **Value in the record:** 9 weeks (field); 5 weeks at purchase (OSD-686 text); 16-18 weeks (OSD-238, 239 text)
- **Should be / conflicts with:** Three different ages for the same mice (they could be different time points; the notes call them 'the record's words')
- **Kind:** protocol text. **Checkable from:** local files.
- **Quoted from the note:** "SpaceX-12, launch 2017-08-14 ... 9 weeks at launch (OSD-686 text says "five-week-old at purchase"; OSD-238 summary says 16-18 weeks at study; both are the record's words)."
- **Overlap with the first 42:** none found
- **If true:** Age of MHU-2 mice ambiguous for anyone using age as a covariate
- **First look:** YES: OSD-686 text 'Five-week-old C57BL/6J male mice'; OSD-238 and 239 text 'Twelve 16-18 week old male C57BL/6J mice'; field Age at Launch = 9


## MHU-8 (JAXA, SpaceX-27)

### N09  OSD-758; OSD-759  (tier 3; package 1)

- **Record and field:** s_OSD-758.txt vs s_OSD-759.txt, Parameter Value[Euthanasia Date], animal MHU-8_HGC01
- **Value in the record:** 19-Apr-2023 (OSD-758) vs 16-Apr-2023 (OSD-759)
- **Should be / conflicts with:** Same animal, two dates; every other habitat ground control (HGC) is 19-Apr-2023
- **Kind:** date. **Checkable from:** local files.
- **Quoted from the note:** "HGC1's date is 2023-04-19 in 758 (like every other HGC) and 2023-04-16 in 759 (a new small record error, see below)."
- **Overlap with the first 42:** C2 (sister: one group's date three days off)
- **If true:** One ground-control animal has a date three days off (matters for day-level delay analysis only)
- **First look:** YES: OSD-758 HGC01 19-Apr-2023; OSD-759 HGC01 16-Apr-2023, HGC02 19-Apr-2023

### N10  OSD-758; OSD-759; OSD-1003  (tier 3; package 1)

- **Record and field:** Factor Value[Altered Gravity] in s_OSD-758.txt and s_OSD-759.txt vs s_OSD-1003.txt
- **Value in the record:** '0.66G by centrifugation' (758, 759) vs '0.67G by centrifugation' (1003)
- **Should be / conflicts with:** Same six animals, two-thirds g written two ways; the investigation text of 758/759 itself says 0.67
- **Kind:** group label. **Checkable from:** local files.
- **Quoted from the note:** "Raw values: uG (5 animals), 0.33G by centrifugation (6), 0.66G (758, 759) or 0.67G (1003) (6) ... 0.66 is normalised to 0.67."
- **Overlap with the first 42:** F3 (sister: F3 names OSD-758/759; OSD-1003 carries the other spelling)
- **If true:** A gravity-axis analysis would treat 0.66 and 0.67 as different levels across sister studies
- **First look:** YES: OSD-1003 6 x '0.67G by centrifugation'; OSD-758 6 x '0.66G by centrifugation'

### N11  OSD-758; OSD-759  (tier 2; package 1)

- **Record and field:** s_OSD-758/759.txt Parameter Value[Euthanasia Date] vs i_Investigation text ('Within 6 hours of splashing down ... April 15, 2023')
- **Value in the record:** 3 flight animals dated 15-Apr-2023, 20 dated 16-Apr-2023; text says euthanasia within 6 h of splashdown on 15 April
- **Should be / conflicts with:** Text and dates fit only if splashdown was late on 15 April and dissections ran past midnight, or the date is UTC/JST
- **Kind:** protocol text. **Checkable from:** local files.
- **Quoted from the note:** "Tension: 20 of 23 flight animals carry euthanasia date 2023-04-16, i.e. the day after the splashdown date (2023-04-15) given in the same text. "Within 6 hours" can hold only if splashdown was late on 15 April and dissections ran past midnight (or the dates are in different time zones)."
- **Overlap with the first 42:** none found
- **If true:** Hours between return and kill for MHU-8 flight animals not derivable from the record
- **First look:** YES: OSD-758 dates 3 x 15-Apr, 20 x 16-Apr, 12 x 19-Apr (HGC); text 'Within 6 hours of splashing down, mice were euthanized' and 'splashed down in the Atlantic Ocean on April 15, 2023'

### N65  OSD-759  (tier 2; package 1)

- **Record and field:** s_OSD-759.txt sample MHU-8_HGC07 (optic nerve, habitat ground control, recorded Male) and its count column
- **Value in the record:** Recorded Male; Xist at 9.6 (log2) with normal Y genes
- **Should be / conflicts with:** A male with a female-level Xist: RNA of another animal or sex mixed in (as in B6, OSD-240 F8 and OSD-566)
- **Kind:** sex. **Checkable from:** needs raw reads (counts are local).
- **Quoted from the note:** "Mixed sex signal: Xist at the labelled female level with Y genes 6.8-9.1 (OSD-240 F8), or Xist 9.6 in a male with normal Y (OSD-759 HGC07)"
- **Overlap with the first 42:** B6 (sister: RNA of both sexes; OSD-759 not in B6)
- **If true:** One control optic-nerve sample may not be one animal's RNA
- **First look:** YES for the record side: s_OSD-759.txt MHU-8_HGC07 Sex = Male; Xist value not re-computed


## RR-1 (SpaceX-4)

### N12  OSD-702  (tier 1; package 1)

- **Record and field:** s_OSD-702.txt, Factor Value[Spaceflight], Source Names M24, M25, M34, M40
- **Value in the record:** M24: 'Ground Control' in all 5 rows; M25: one row 'Ground Control' (others Space Flight); M34 and M40: one row each 'Space Flight' (others Ground Control)
- **Should be / conflicts with:** Number range of the mission: flight = M21-M30, ground = M31-M40; M24 is flight in every other study (subject 426)
- **Kind:** group label. **Checkable from:** local files.
- **Quoted from the note:** "The 4 remaining numbers (24, 25, 34, 40) have conflicting group labels only in OSD-702 ... M24 is "Ground Control" in all 5 of its rows (flight in every other study, subject 426); M25 one row "Ground Control"; M34 and M40 one row each "Space Flight"."
- **Overlap with the first 42:** C5 (sister: a row labelled with the wrong group; OSD-702 not in C5)
- **If true:** Flight and ground swapped for 8 of 20 tendon AFM rows in a 4-animal subset; any flight-versus-ground AFM comparison is contaminated
- **First look:** YES: s_OSD-702.txt M24 x5 'Ground Control'; M25 trial6_1 'Ground Control'; M34 trial3_1 and M40 trial6_1 'Space Flight'

### N13  OSD-48  (tier 3; package 1)

- **Record and field:** s_OSD-48.txt pool rows RR1_FLT_NASA_LVR_POOL, RR1_BA_CASIS_LVR_POOL (two rows, one with sample name RR1_BSL_VIV_NASA_LVR_POOL), Characteristics[Strain] / Age at Launch
- **Value in the record:** FLT NASA pool: age 8 (the CASIS cohort's age); BA CASIS pool: strain C57BL/6J with age 8 and the same Source Name used twice (once with sample name RR1_BSL_VIV_NASA_LVR_POOL, age 16)
- **Should be / conflicts with:** Pools of the two RR-1 cohorts carry each other's attributes (NASA: C57BL/6J, 16 wk; CASIS: C57BL/6NTac, 8 months)
- **Kind:** sample identity. **Checkable from:** local files.
- **Quoted from the note:** "OSD-48 pool rows (not in the count table) mix the cohorts: `RR1_FLT_NASA_LVR_POOL` carries Taconic, 8 months (the CASIS values); `RR1_BA_CASIS_LVR_POOL` carries strain C57BL/6J with Taconic and appears twice as Source Name."
- **Overlap with the first 42:** (note says V6-C = C11; not the same studies: unresolved)
- **If true:** Pool rows are not in count tables; misleads only runs of the sample table about which cohort a pool is
- **First look:** PARTLY: s_OSD-48.txt: RR1_FLT_NASA_LVR_POOL age 8; RR1_BA_CASIS_LVR_POOL strain C57BL/6J age 8; Source Name RR1_BA_CASIS_LVR_POOL appears twice (second with sample name RR1_BSL_VIV_NASA_LVR_POOL, age 16); supplier column not displayed

### N14  OSD-397; OSD-419; OSD-164  (tier 2; package 1)

- **Record and field:** i_Investigation.txt of OSD-397 (protocol text) vs s_OSD-419.txt Comment[Euthanasia Date]
- **Value in the record:** Text: ground control mice 'were simultaneously euthanized and frozen'; dates: flight 28-Oct-2014 (4 animals), ground 01-Nov-2014 (8 animals)
- **Should be / conflicts with:** Ground arm was euthanised four days after flight (also OSD-164: a four-day delay)
- **Kind:** protocol text. **Checkable from:** local files.
- **Quoted from the note:** "OSD-397 says ground controls "were simultaneously euthanized and frozen"; OSD-419 gives flight 28 Oct 2014 and ground 1 Nov 2014 (four days later), and OSD-164 says the ground CASIS tissues were processed on a four-day delay."
- **Overlap with the first 42:** none found
- **If true:** Runs of the text assume matched kill times; the dated field says four days apart (relevant to any time-of-day comparison)
- **First look:** PARTLY: OSD-397 text 'ground control mice were simultaneously euthanized and frozen under identical conditions' yes; OSD-419 dates 4 x 28-Oct-2014 / 8 x 01-Nov-2014 yes; OSD-164 text not located (file name differs)

### N15  OSD-47  (tier 3; package 1)

- **Record and field:** s_OSD-47.txt, Comment[Initiation Date] / Comment[Completion Date]
- **Value in the record:** 20-Sep-2014 / 16-Oct-2014 for basal, ground and flight rows alike
- **Should be / conflicts with:** Basal mice were euthanised the day after launch and flight at launch + 21/22 days, so these cannot be euthanasia dates
- **Kind:** date. **Checkable from:** local files.
- **Quoted from the note:** "OSD-47 `Initiation Date` 20-Sep-2014 and `Completion Date` 16-Oct-2014 are identical for basal, ground and flight rows. Basal mice were euthanized the day after launch and flight at launch + 21/22 days, so these are NOT euthanasia dates."
- **Overlap with the first 42:** none found
- **If true:** A user taking Completion Date as euthanasia date gets wrong dates for every group
- **First look:** YES: s_OSD-47.txt: 5 Basal, 5 Ground, 5 Flight rows all '20-Sep-2014' / '16-Oct-2014'

### N70  OSD-48  (tier 2; package 1)

- **Record and field:** LSDS-2_Histology_OSD_48_Histology (slide file M21-M22_HE.tiff) vs the histology table (animals M21, M22)
- **Value in the record:** Slide for flight animals M21-M22 shows three tissue sections on one scan: two liver-like, the third a layered wall with glandular tissue (not liver)
- **Should be / conflicts with:** A liver slide should carry only liver sections for the named animals
- **Kind:** tissue. **Checkable from:** needs the image file (not on this machine) or a live download.
- **Quoted from the note:** "three tissue sections on one scan (two look like liver and the third, lower one, a different tissue with a layered wall and glandular tissue; its identity is not stated in the file, so the slide-to-animal mapping from the table cannot be checked from pixels)."
- **Overlap with the first 42:** B-group (sister idea: sample not the tissue it is labelled; image not RNA)
- **If true:** Image-based phenotype of the two on-orbit-dissected flight animals may include another tissue
- **First look:** FILE NOT FOUND LOCALLY: data/OSD-48 holds LSDS-2_Histology_OSD_48_Histology_TRANSFORMED.csv but not the TIFF/JPG slides


## RR-3 (SpaceX-8)

### N16  OSD-270; OSD-352 (siblings OSD-137, 161, 162)  (tier 2; package 1)

- **Record and field:** s_OSD-270.txt and s_OSD-352.txt, Parameter Value[Carcass Weight], animals RR3_GC_G7, G8, G9
- **Value in the record:** G7 20.1, G8 18.8, G9 19.5
- **Should be / conflicts with:** Sibling studies give G7 22.1, G8 20, G9 23.2; the OSD-270/352 values equal baseline B7 (20.1), B8 (18.8), B9 (19.5) in OSD-161
- **Kind:** numeric value. **Checkable from:** local files.
- **Quoted from the note:** "Carcass weights of G7, G8, G9 in OSD-270 and OSD-352 are the baseline weights. G7: 22.1 g in OSD-137, 161, 162; 20.1 g in 270 and 352 ... The values in 270/352 are exactly the weights recorded for baseline B7 (20.1), B8 (18.8), B9 (19.5) in OSD-161."
- **Overlap with the first 42:** none found
- **If true:** Three ground animals carry a baseline animal's weight in two studies; weight-normalised analyses of heart/brain would be off
- **First look:** YES: OSD-161 B7/B8/B9 20.1/18.8/19.5 and G7/G8/G9 22.1/20/23.2; OSD-270 G7 20.1, G8 18.8; OSD-352 G7 20.1, G8 18.8, G9 19.5

### N17  OSD-270  (tier 2; package 1)

- **Record and field:** s_OSD-270.txt, Comment[Dissection date], rows of F9, G7, G8 (bulk vs spatial rows)
- **Value in the record:** Bulk rows: 13-Sep-2016 for F9, G7, G8; spatial rows: F9 16-Sep, G7 and G8 15-Sep
- **Should be / conflicts with:** Siblings OSD-137, 161, 162 give G7 and G8 15-Sep-2016
- **Kind:** date. **Checkable from:** local files.
- **Quoted from the note:** "OSD-270 dissection dates of the bulk samples are wrong or the spatial ones are. Bulk rows of OSD-270 carry 13 Sep 2016 for F1, F2, F9, G7 and G8; the same study's spatial rows give F9 16 Sep, G7 and G8 15 Sep."
- **Overlap with the first 42:** none found
- **If true:** Dissection date is the only order information for RR-3; wrong date for 3 animals' heart samples shifts them by 2-3 days
- **First look:** YES: OSD-270: F9 one row 13-Sep and 6 rows 16-Sep; G7 one row 13-Sep and 8 rows 15-Sep; G8 one row 13-Sep and 6 rows 15-Sep; OSD-137/161/162 G7 15-Sep, OSD-161 G8 15-Sep

### N18  OSD-162  (tier 3; package 1)

- **Record and field:** s_OSD-162.txt, Parameter Value[Duration] and Comment[Completion Date], ground animals G1-G7
- **Value in the record:** Duration 42 (G1-G3), 43 (G4, G5), 44 (G6, G7); G7 completion 21-May-2016
- **Should be / conflicts with:** 39-41 days in every other study and 39-40 from OSD-162's own initiation/completion dates; G7 completion 22-May in OSD-137, 161, 270, 352
- **Kind:** numeric value. **Checkable from:** local files.
- **Quoted from the note:** "OSD-162 ground duration: 42-44 days (G1, G2: 42; G4, G5: 43; G7: 44) against 39-41 in every other study for the same animals ... Also G7: completion date 21 May in OSD-162 against 22 May in 137, 161, 270, 352."
- **Overlap with the first 42:** C4 (same study, different fields)
- **If true:** Duration of ground controls overstated by 2-3 days in one study
- **First look:** YES: OSD-162 G1-G3 42, G4-G5 43, G6-G7 44; G4-G7 completion 21-May-2016; initiation 11-Apr-2016; OSD-137 G7 completion 22-May-2016

### N19  OSD-137; OSD-163; OSD-161  (tier 3; package 1)

- **Record and field:** s_OSD-137.txt vs s_OSD-163.txt / s_OSD-161.txt, Comment[Completion Date], animal F6
- **Value in the record:** 18-May-2016 (OSD-137) vs 19-May-2016 (OSD-163, OSD-161)
- **Should be / conflicts with:** OSD-137's own duration of 41 days agrees with 19 May
- **Kind:** date. **Checkable from:** local files.
- **Quoted from the note:** "OSD-137 F6 completion date 2016-05-18 against 2016-05-19 in OSD-163 (and OSD-161); the 41 days recorded in OSD-137 agree with 19 May."
- **Overlap with the first 42:** none found
- **If true:** One-day error for one animal
- **First look:** YES: OSD-137 F6 duration 41, completion 18-May-2016; OSD-163 F6 41, 19-May-2016; OSD-161 F6 19-May-2016

### N20  OSD-163 (RR-3); OSD-245 vs five sister studies (RR-6)  (tier 3; package 1)

- **Record and field:** Parameter Value[Duration] of basal animals: s_OSD-163.txt vs s_OSD-161.txt; OSD-245 vs OSD-243/244/246/247/248
- **Value in the record:** RR-3 baseline duration 1 (OSD-163) vs 0 (OSD-161, 137); RR-6 baseline duration 1 in five studies and 0 in OSD-245
- **Should be / conflicts with:** A convention for baseline (killed the day after launch) is not applied consistently across sister studies
- **Kind:** numeric value. **Checkable from:** local files.
- **Quoted from the note:** "OSD-163 `Duration` of baseline animals is 1 day, all others 0. ... (RR-6) The study records basal duration as 1 in five studies and 0 in OSD-245: not used."
- **Overlap with the first 42:** none found
- **If true:** Cosmetic; basal animals appear to have different exposure durations across sister studies
- **First look:** PARTLY: OSD-163 baseline duration 1 and OSD-161 baseline duration 0 confirmed; the note's 'all others 0' is not what OSD-163 shows (flight/ground 39-41); RR-6 five-versus-one pattern not re-read

### N21  OSD-270  (tier 2; package 1)

- **Record and field:** GLDS-270_rna_seq_bulkRNASeq_v2_runsheet.csv, columns 'Source Name' and 'Has Tech Reps'
- **Value in the record:** Source Name column holds 'False'; Has Tech Reps column holds 'RR3_FLT_F1'
- **Should be / conflicts with:** Values of the two columns are exchanged
- **Kind:** file content. **Checkable from:** local files.
- **Quoted from the note:** "(the run sheet of OSD-270 has the values of `Source Name` and `Has Tech Reps` exchanged; read from the other column; nothing else is affected)"
- **Overlap with the first 42:** A10 (sister: run sheet inconsistent with assay table; different fault)
- **If true:** Software reading the run sheet gets wrong animal names (processing pipelines key on this sheet)
- **First look:** YES: runsheet header '...,Factor Value[Spaceflight],Source Name,Has Tech Reps,Original Sample Name'; first row ...,Space Flight,False,RR3_FLT_F1,RR3_HRT_FLT_F1

### N22  OSD-270  (tier 3; package 1)

- **Record and field:** s_OSD-270.txt, Habitat, ground-control rows G7, G8, G9
- **Value in the record:** 'Rodent Flight Hardware (Transporter and Habitat)' for ground controls as for flight
- **Should be / conflicts with:** Ground controls were in the ISS Environment Simulator; the field is identical for flight and ground
- **Kind:** other. **Checkable from:** local files.
- **Quoted from the note:** "OSD-270 animals G7, G8 `Habitat` says Rodent Flight Hardware (Transporter and Habitat) for flight and ground rows alike; kept in `arm`."
- **Overlap with the first 42:** none found
- **If true:** Cosmetic; habitat field cannot discriminate flight from ground
- **First look:** YES: s_OSD-270.txt Habitat = 'Rodent Flight Hardware (Transporter and Habitat)' for RR3_GC_G7, G8, G9 and RR3_FLT_*

### N23  OSD-137  (tier 3; package 1)

- **Record and field:** i_Investigation.txt (husbandry text) vs sample table collection fields
- **Value in the record:** Text: basal mice 'dissected at time of launch'; table: frozen carcass, euthanised 2016-04-09, dissected 13-16 Sep 2016
- **Should be / conflicts with:** Basal mice were dissected months after euthanasia like the rest
- **Kind:** protocol text. **Checkable from:** local files.
- **Quoted from the note:** ""dissected at time of launch" in the husbandry text but their carcasses were also dissected on the ground months later"
- **Overlap with the first 42:** none found
- **If true:** Runs of the text think basal tissue is fresh; it was carcass tissue
- **First look:** PARTLY: text 'Mice from the same cohort were dissected at time of launch and used as basal controls' found in OSD-137 i_Investigation.txt; table side (carcass/dissection dates) not re-read


## RR-5 (SpaceX-11)

### N24  OSD-240  (tier 3; package 2)

- **Record and field:** s_OSD-240.txt, Comment[Date of UCLA Arrival], all 20 samples
- **Value in the record:** 04-Jun-2017 (flight) and 05-Jun-2017 (ground)
- **Should be / conflicts with:** 04-Jul-2017 / 05-Jul-2017 (OSD-241 records July; the OSD-240 protocol text says July 4th); the flight left the station in July, so June is before the flight even reached orbit
- **Kind:** date. **Checkable from:** local files.
- **Quoted from the note:** "Date of UCLA arrival: OSD-240 records 04-Jun-2017 (flight) and 05-Jun-2017 (ground), before the flight even reached the station; OSD-241 records 04-Jul and 05-Jul-2017 and the OSD-240 protocol text says July 4th."
- **Overlap with the first 42:** C12 (sister: dates that cannot be right)
- **If true:** Return timeline for RR-5 live-return animals misstated by one month in one study
- **First look:** YES: s_OSD-240.txt F*-LAR 04-Jun-2017; s_OSD-241.txt F*-LAR 04-Jul-2017

### N25  OSD-240; OSD-241  (tier 2; package 2)

- **Record and field:** Comment[ALSDA Source Name] (RFID), animal GC1-LAR
- **Value in the record:** 645 (OSD-240) vs 646 (OSD-241)
- **Should be / conflicts with:** Same animal, two chip numbers (the other 18 shared animals agree); the animal is also the Xist-low one
- **Kind:** identifier. **Checkable from:** local files.
- **Quoted from the note:** "RFID, animal GC1 (`LAR_G1`): OSD-240 `645`, OSD-241 `646` (the other 18 shared animals agree). Both are recorded as given ... Which is right is unknown."
- **Overlap with the first 42:** C6 (sister: a mistyped identifier)
- **If true:** RFID is the identity key between the two skin studies; one animal's key is ambiguous
- **First look:** YES: s_OSD-240.txt GC1-LAR = 645; s_OSD-241.txt GC1-LAR = 646

### N26  OSD-240; OSD-241  (tier 3; package 2)

- **Record and field:** Comment[ALSDA Source Name] (4-hex RFID) read as numbers: GC5, GC10, F8
- **Value in the record:** GC5 '6.00E+50' in both studies; GC10 '302'; F8 '23'
- **Should be / conflicts with:** GC5 = 6E50 (hex string read as scientific notation); GC10 = 0302; F8 = 0023
- **Kind:** identifier. **Checkable from:** local files.
- **Quoted from the note:** "RFID formatting damage (the RFIDs are 4-hex strings treated as numbers): GC5 `6.00E+50` in both studies (repaired to `6E50`, PLAUSIBLE ...), GC10 `302` (repaired `0302`), F8 `23` (repaired `0023`)."
- **Overlap with the first 42:** F5 (sister: lost leading zeros; OSD-240/241 not in F5)
- **If true:** Identifier matching by RFID breaks for three animals
- **First look:** YES: s_OSD-240.txt GC5-LAR 6.00E+50, GC10-LAR 302, F8-LAR 23; OSD-241 GC5 6.00E+50

### N27  OSD-240; OSD-241; OSD-401  (tier 3; package 2)

- **Record and field:** Characteristics[Age at Launch] vs i_Investigation text of OSD-401
- **Value in the record:** 30 weeks (field, all three studies); '32-week-old female BALB/c mice' (OSD-401 text)
- **Should be / conflicts with:** One age in the field, another in the text
- **Kind:** protocol text. **Checkable from:** local files.
- **Quoted from the note:** "Age: the field says 30 weeks in all three studies; the OSD-401 text says "32-week-old". Recorded as 30."
- **Overlap with the first 42:** none found
- **If true:** Age covariate uncertain by 2 weeks
- **First look:** YES: OSD-240 GC1-LAR age 30; OSD-401 GC2-ISST age 30; OSD-401 text 'Twenty 32-week-old female BALB/c mice'


## RR-6 (SpaceX-13)

### N28  OSD-244 (siblings OSD-243, 245, 246, 247, 248)  (tier 2; package 2)

- **Record and field:** s_OSD-244.txt, Comment[Euthanasia Date], the nine ISS-T basal animals B1-B9
- **Value in the record:** 16-Jan-2018
- **Should be / conflicts with:** 09-Dec-2017 in the other studies and in the study text (baseline sacrificed at KSC 9 Dec 2017); 16-Jan-2018 is the LAR ground-control date
- **Kind:** date. **Checkable from:** local files.
- **Quoted from the note:** "Euthanasia date, OSD-244 gives 2018-01-16 (the LAR ground-control date) for the nine ISS-T basal animals ISS-T_B1..B9; the other studies, and the study text (baseline sacrificed at KSC 9 Dec 2017), give 2017-12-09. ... NEW record error."
- **Overlap with the first 42:** C2 (sister: euthanasia date off for one group; OSD-244 not in C2); A3 touches the same study
- **If true:** Basal thymus samples dated five weeks after euthanasia; a time-of-death analysis would misplace them
- **First look:** YES: s_OSD-244.txt ISS-T Baseline 1: 16-Jan-2018; s_OSD-245.txt and s_OSD-247.txt ISS-T Baseline 1: 09-Dec-2017

### N29  OSD-243  (tier 3; package 2)

- **Record and field:** s_OSD-243.txt, Comment[Euthanasia Date], ISS-T flight and ground animals
- **Value in the record:** One date per group: flight 06-Feb-2018, ground 03-Feb-2018
- **Should be / conflicts with:** The other five studies give four-day windows (flight 06-09 Feb, ground 03-06 Feb); the single date equals the window's first day
- **Kind:** date. **Checkable from:** local files.
- **Quoted from the note:** "Euthanasia date, OSD-243 gives a single date for all ISS-T flight (2018-02-06) and ground (2018-02-03) animals, where the other five studies give the four-day window."
- **Overlap with the first 42:** none found
- **If true:** Reader would take the first day as every animal's kill date
- **First look:** YES: OSD-243 ISS-T Flight rows all '06-Feb-2018'; OSD-245 same animals '06-Feb-2018 to 09-Feb-2018'

### N30  OSD-246 (siblings OSD-243, 244, 245, 247, 248)  (tier 2; package 2)

- **Record and field:** s_OSD-246.txt, Parameter Value[Carcass Weight], animals ISS-T Flight 7 and ISS-T GC 6
- **Value in the record:** ISS-T F7 36.7 g; ISS-T G6 22.3 g
- **Should be / conflicts with:** 28.8 g and 28.0 g in the other five studies of the same animals
- **Kind:** numeric value. **Checkable from:** local files.
- **Quoted from the note:** "Carcass weight, OSD-246: ISS-T_F7 36.7 g and ISS-T_G6 22.3 g against 28.8 g and 28.0 g in the other five studies of the same animals."
- **Overlap with the first 42:** A9 (same study, different fault)
- **If true:** Two spleen samples carry another weight; weight-normalised analyses of spleen are affected for two animals
- **First look:** YES: OSD-246 F7 36.7, G6 22.3; OSD-243-245, 247, 248 F7 28.8, G6 28

### N31  OSD-244; OSD-245; OSD-246; OSD-247  (tier 2; package 2)

- **Record and field:** Comment[Dissection Date] in s_OSD-244.txt (ISS-T B1, B5-B9, G4), s_OSD-247.txt (B3, B4), s_OSD-245.txt (ISS-T F3, F7), s_OSD-246.txt (F7)
- **Value in the record:** 244: 22-May-2018; 247: 21-May-2018; 245: F3 = 15-Dec-2017 (launch day), F7 = 23-May-2018; 246: F7 = 23-May-18
- **Should be / conflicts with:** Majority of the other studies for the same animals (21 to 24 May 2018 per animal)
- **Kind:** date. **Checkable from:** local files.
- **Quoted from the note:** "Dissection date (used in `collection`; not a column): 12 rows disagree with the other studies of the same animal (OSD-244 lists 22 May for ISS-T_B1,B5-B9,G4 where the others give 21 to 24 May; OSD-247 21 May for B3,B4; OSD-245 `2017-12-15` (the launch day) for ISS-T_F3; OSD-245 and 246 23 May for ISS-T_F7)."
- **Overlap with the first 42:** none found
- **If true:** Dissection date is the only per-animal ordering information for the carcass groups; wrong dates distort order-based timing analysis
- **First look:** YES: OSD-245 ISS-T Flight 3 = 15-Dec-2017, Flight 7 = 23-May-2018; OSD-246 F7 23-May-18; OSD-244 B1, B5, G4 = 22-May-2018; OSD-247 B3, B4 = 21-May-2018; the 'others give' values not re-read

### N32  OSD-243; OSD-244; OSD-245; OSD-246; OSD-247; OSD-248  (tier 3; package 2)

- **Record and field:** Characteristics[Age at Launch] vs i_Investigation text of OSD-243 and OSD-244
- **Value in the record:** 36 weeks (field, all six studies); 'forty 32-weeks-old female C57BL/6NTac mice' (text)
- **Should be / conflicts with:** One age in the field, another in the text
- **Kind:** protocol text. **Checkable from:** local files.
- **Quoted from the note:** "Age at launch: the field says 36 weeks in all six studies; the study descriptions say "32-weeks-old" (OSD-243, 244). Kept as recorded (36)."
- **Overlap with the first 42:** none found
- **If true:** Age covariate uncertain by 4 weeks
- **First look:** YES: s_OSD-243.txt LAR Baseline 1 age 36; text in OSD-243 and OSD-244 i_Investigation.txt 'forty 32-weeks-old female C57BL/6NTac mice'

### N33  OSD-243; OSD-244; OSD-245; OSD-246; OSD-247; OSD-248  (tier 1; package 2)

- **Record and field:** Comment[Launch Date] and Comment[Euthanasia Date], ISS-T ground-control rows (and LAR ground)
- **Value in the record:** ISS-T ground: launch 12-Dec-2017, kills 03-06 Feb 2018; ISS-T flight: launch 15-Dec-2017, kills 06-09 Feb 2018; LAR ground kill 16-Jan, LAR flight 17-Jan
- **Should be / conflicts with:** In every other mission the ground arm follows flight by 3-4 days; a ground arm cannot replay telemetry from a period that has not happened yet. Candidate: ground arm started to the earlier planned launch (12 Dec) and not re-timed
- **Kind:** date. **Checkable from:** local files (dates); needs KSC logs to settle.
- **Quoted from the note:** "the dates are not a single-field typo. In OSD-243 to 248 every ground row carries Launch Date 12-Dec-2017 (flight 15-Dec-2017), ISS-T ground kills 03-Feb to 06-Feb-2018, flight 06-Feb to 09-Feb-2018 ... OSD-243/244 (RR-6 ISS-T): ground controls are dated 2018-02-03..06, three days before flight ... SPECULATIVE that this is an error; needs the KSC log."
- **Overlap with the first 42:** C12 (sister: dates that cannot be right)
- **If true:** If the ground dates are wrong, the largest flight-minus-ground time gap of the clock project (RR-6, -5.8 h) rests on mis-dated controls; if they are right, the ground arm was not a replay of flight
- **First look:** YES: s_OSD-243.txt ISS-T GC 1: launch 12-Dec-2017, euthanasia 03-Feb-2018; ISS-T Flight 1: launch 15-Dec-2017, euthanasia 06-Feb-2018; LAR Flight 1 17-Jan-2018


## RR-7 (SpaceX-15)

### N34  OSD-254 (sister OSD-253)  (tier 2; package 2)

- **Record and field:** s_OSD-254.txt, Comment[Euthanasia Date], five C3H/HeJ flight 25-day animals (F2, F6, F10, F14, F18)
- **Value in the record:** 27-Jul-2018
- **Should be / conflicts with:** 25-Jul-2018 in OSD-253 (the 27 July date is the C57 ground date); ISS daily summary reports give two flight kill days, 24 and 25 July
- **Kind:** date. **Checkable from:** local files (OSD-253 vs OSD-254); an outside page for the daily reports.
- **Quoted from the note:** "Euthanasia date of the five C3H flight 25-day animals (F2, F6, F10, F14, F18): OSD-254 says 2018-07-27, OSD-253 2018-07-25. Used 2018-07-25 (OSD-253)."
- **Overlap with the first 42:** C2 (sister: euthanasia date off by days; OSD-254 not in C2)
- **If true:** Five skin samples dated two days late; day-level timing and order wrong for a flight group
- **First look:** YES: OSD-253 F2 (C3H) 25-Jul-2018; OSD-254 F2 (C3H) 27-Jul-2018

### N35  OSD-254 (sister OSD-253)  (tier 2; package 2)

- **Record and field:** s_OSD-254.txt, Comment[BSP Dissection Date], 28 samples
- **Value in the record:** 06-Feb-2021 (21 samples), 05-Feb-2020 (4), 04-Feb-2020 (2), 06-Feb-2020 (1)
- **Should be / conflicts with:** 2019 in OSD-253 for the same animals; day and month fit the 2019 pattern (1, 4, 5, 6 Feb)
- **Kind:** date. **Checkable from:** local files.
- **Quoted from the note:** "BSP dissection date in OSD-254 carries the wrong year for 27 samples: 06-Feb-2021 (21), 05-Feb-2020, 04-Feb-2020, 06-Feb-2020; the same animals have 2019 in OSD-253 and day and month fit the 2019 pattern (1, 4, 5, 6 Feb)."
- **Overlap with the first 42:** C12 (sister: dates that cannot be right)
- **If true:** Skin dissection dates impossible (dissection after the 2019 return or 2021); the dissection date is RR-7's only per-animal order information
- **First look:** YES: s_OSD-254.txt BSP dates: 2 x 04-Feb-2020, 4 x 05-Feb-2020, 1 x 06-Feb-2020, 21 x 06-Feb-2021 (28), versus OSD-253 all 2019

### N36  OSD-253  (tier 2; package 2)

- **Record and field:** s_OSD-253.txt, Comment[RFID (last 4 digit)], animals GCRerun_14 and GCRerun_39
- **Value in the record:** 4E12 for both (GCRerun_14: C3H, 75 d, blue light; GCRerun_39: C57, 75 d, white light)
- **Should be / conflicts with:** One chip number cannot belong to two animals; one is wrong
- **Kind:** identifier. **Checkable from:** local files.
- **Quoted from the note:** "Duplicate RFID in OSD-253: `4E12` for both `GCRerun_14` (C3H, 75 d, blue light) and `GCRerun_39` (C57, 75 d, white light). Not corrected ... One of the two is wrong."
- **Overlap with the first 42:** C6 (sister: identifier problem)
- **If true:** RFID-based identity matching across studies ambiguous for two rerun animals
- **First look:** YES: s_OSD-253.txt GCRerun_14 and GCRerun_39 both 4E12

### N37  OSD-253; OSD-254  (tier 3; package 2)

- **Record and field:** i_Investigation.txt protocol text ('euthanized, and dissected at KSC') vs Comment[BSP Dissection Date] (Feb 2019)
- **Value in the record:** Text: basal, ground, vivarium 'euthanized, and dissected at Kennedy Space Center'; field: BSP dissection 1-6 Feb 2019
- **Should be / conflicts with:** Compatible only if 'dissected' means carcass segmentation at KSC
- **Kind:** protocol text. **Checkable from:** local files.
- **Quoted from the note:** "The protocol says "euthanized, and dissected at KSC"; the study description and the `BSP Dissection Date` field say dissections were done in Feb 2019 by BSP."
- **Overlap with the first 42:** none found
- **If true:** Runs of the text think tissue was fresh-dissected at kill time
- **First look:** YES: OSD-253 text '... maintained, euthanized, and dissected at Kennedy Space Center (KSC)'; BSP dates Feb 2019 in the table


## RR-8 / RRRM-1 (SpaceX-16)

### N38  OSD-379; OSD-511  (tier 2; package 2)

- **Record and field:** s_OSD-511.txt Comment[Dissection Date] vs s_OSD-379.txt Comment[Euthanasia Dates], flight LAR animals FL3, FL11, FL17
- **Value in the record:** OSD-511: 18-Jan-2019 for FL3, FL11, FL17 (16 Jan for the other flight animals); OSD-379: 16-Jan-19 for every flight LAR animal
- **Should be / conflicts with:** Either a real two-day gap between killing and mammary dissection (not stated) or a date error in one study
- **Kind:** date. **Checkable from:** local files.
- **Quoted from the note:** "Three flight-LAR animals (FL3, FL11, FL17): OSD-379 (liver) has euthanasia 2019-01-16 for all flight LAR animals; OSD-511 (mammary) gives dissection date 2019-01-18 for these three (and 16 Jan for the 7 other flight animals with a mammary sample)."
- **Overlap with the first 42:** C2 (sister: euthanasia date off by days; RR-8 not in C2)
- **If true:** Three animals' mammary samples may be two days later than their livers; per-animal timing for RR-8 flight LAR hinges on it
- **First look:** YES: OSD-511 FL3, FL11, FL17 = 18-Jan-2019, FL5 = 16-Jan-2019; OSD-379 flight LAR animals 16-Jan-19

### N39  OSD-379; OSD-511  (tier 3; package 2)

- **Record and field:** Duration: s_OSD-511.txt Parameter Value[exposure duration] vs s_OSD-379.txt Factor Value[Duration]
- **Value in the record:** 39 (OSD-511) vs '~40' (OSD-379)
- **Should be / conflicts with:** One flight duration for one cohort
- **Kind:** numeric value. **Checkable from:** local files.
- **Quoted from the note:** "Duration: OSD-511 says 39 days (exposure duration parameter) where OSD-379 says ~40; the table uses ~40 for both."
- **Overlap with the first 42:** none found
- **If true:** Trivial
- **First look:** YES: OSD-511 flight LAR rows exposure duration 39; OSD-379 46 rows '~40'

### N40  OSD-379  (tier 3; package 2)

- **Record and field:** s_OSD-379.txt, Comment[Euthanasia Dates], ISS-T ground control (HC_ISS) animals
- **Value in the record:** 29-Dec-18 for all 20 HC_ISS animals; flight 27-Dec-18 to 28-Dec-18
- **Should be / conflicts with:** Flight needed two days for 20 animals; ground with the same animals count is dated one day. Group start date, or an error
- **Kind:** date. **Checkable from:** local files.
- **Quoted from the note:** "ISS-T: DSR 12-27 'Day 1 of Rodent Research operations', 12-28 'day 2' ... 20 animals in two days. Ground ISS-T given as one date (29 Dec) in OSD-379: 20 animals in 1 day vs 2 for flight, or the date is a group start."
- **Overlap with the first 42:** none found
- **If true:** Day-level control timing for RR-8 ISS-T ground is a group start rather than per-animal
- **First look:** YES: s_OSD-379.txt HC_ISS 20 x '29-Dec-18'; FL_ISS 20 x '27-Dec-18 to 28-Dec-18'; VC_ISS 17 x '28-Dec-18'

### N41  OSD-793; OSD-904 to OSD-933 (28 RRRM-1 studies; OSD-905 read)  (tier 3; package 2)

- **Record and field:** Parameter/Comment 'Time between landing to euthanasia' in the sample tables
- **Value in the record:** '2 - 4' (days) filled for ground-control and vivarium rows as well as flight rows (OSD-905); '2' for OSD-793 flight and ground
- **Should be / conflicts with:** Ground and vivarium animals never landed; the value cannot be a per-animal landing interval
- **Kind:** group label. **Checkable from:** local files.
- **Quoted from the note:** "28 studies "Time between landing to euthanasia" (RRRM-1 OSD-793, 904-933: "2 - 4" days for flight AND ground rows, so not per animal)"
- **Overlap with the first 42:** none found
- **If true:** Misleading field for anyone computing recovery time: ground controls appear to have a landing
- **First look:** YES: OSD-905: Ground Control rows '2 - 4' (13), Vivarium '2 - 4' (10), Space Flight '2 - 4' (14); OSD-793: Ground Control '2', Space Flight '2'


## RR-9 (SpaceX-12)

### N42  OSD-242 (siblings OSD-420, OSD-421)  (tier 3; package 2)

- **Record and field:** s_OSD-242.txt vs s_OSD-420.txt / s_OSD-421.txt, Parameter Value[Carcass Weight], animal F1
- **Value in the record:** 23.9 g (OSD-242) vs 23.6 g (OSD-420, 421)
- **Should be / conflicts with:** Same animal, two weights (all other shared animals agree to rounding)
- **Kind:** numeric value. **Checkable from:** local files.
- **Quoted from the note:** "Carcass weight of F1: 23.9 g in OSD-242, 23.6 g in OSD-420 and 421 (all other shared animals agree to rounding ...). This is the only disagreement; it was already named in the findings repository (summary of v6) as unresolved."
- **Overlap with the first 42:** (note says it was already in the v6 summary; not one of the 42)
- **If true:** Trivial
- **First look:** YES: OSD-242 F1 23.9; OSD-420 F1 23.6; OSD-421 F1 23.6

### N43  OSD-242; OSD-420; OSD-421  (tier 3; package 2)

- **Record and field:** i_Investigation.txt study description, 'euthanasia and dissection on 9/18/2018'
- **Value in the record:** 9/18/2018
- **Should be / conflicts with:** Flight was launched 8/14/2017 and dissected 18 Sep 2017 (sample tables say 18-Sep-2017)
- **Kind:** protocol text. **Checkable from:** local files.
- **Quoted from the note:** "OSD-242, OSD-420, OSD-421, study description: "euthanasia and dissection on 9/18/2018" for the flight animals, which were launched 8/14/2017 and dissected 18 Sep 2017 (the sample tables say 18-Sep-2017). Year typo."
- **Overlap with the first 42:** C12 (sister: dates that cannot be right)
- **If true:** Misdates the flight dissection by one year
- **First look:** YES: '9/18/2018' found in i_Investigation.txt of OSD-242, OSD-420 and OSD-421; OSD-255 none

### N44  OSD-242  (tier 3; package 2)

- **Record and field:** s_OSD-242.txt, Comment[Euthanasia Date], vivarium animal V3 (Source Name Viv3)
- **Value in the record:** 18-Jun-2018
- **Should be / conflicts with:** Study description: vivarium group euthanised and dissected 22-23 Jun 2018; OSD-568 records 22 Jun 2018 for V15-V20; 18-Jun is the ground-control date
- **Kind:** date. **Checkable from:** local files (OSD-568 for the cross-check).
- **Quoted from the note:** "OSD-242, sample `Mmus_C57-6J_LVR_VIV_C2_Rep1_V3` (Source Name Viv3): `Euthanasia Date` 18-Jun-2018, while the same study's description says the vivarium group was euthanised and dissected 22-23 Jun 2018 ..."
- **Overlap with the first 42:** C2 (sister: a group carrying another group's date)
- **If true:** One liver sample's kill date three to four days wrong
- **First look:** YES: s_OSD-242.txt Viv3 = 18-Jun-2018; the OSD-242 description text not re-read for 22-23 Jun

### N45  OSD-242; OSD-420; OSD-421  (tier 3; package 2)

- **Record and field:** Comment[Euthanasia Date] / [Euthanasia and Dissection Date], all ground rows (4 in OSD-242, 10 in OSD-420, 10 in OSD-421)
- **Value in the record:** 18-Jun-2018 for every ground animal
- **Should be / conflicts with:** Descriptions give the ground group window 18-20 Jun 2018
- **Kind:** date. **Checkable from:** local files.
- **Quoted from the note:** "Every ground row (4 in OSD-242, 10 in OSD-420, 10 in OSD-421) has 18-Jun-2018 while the descriptions give 18-20 Jun for the group."
- **Overlap with the first 42:** none found
- **If true:** Per-animal dates absent; a group date is shown as an animal date
- **First look:** YES: OSD-421 GC rows all 18-Jun-2018; OSD-242 'GC was euthanized and dissected 6/18/2018 - 6/20/2018' in text; OSD-420/242 ground rows not re-read

### N46  OSD-242; OSD-478; OSD-583  (tier 3; package 2)

- **Record and field:** RFID fields: s_OSD-242.txt Comment[LSDA Source Name] animal B1; OSD-478/583 animal f20
- **Value in the record:** OSD-242 B1 '906' (3 characters); OSD-478 f20 '455' vs OSD-583 '0455'
- **Should be / conflicts with:** RFIDs are four hex characters: 0906 and 0455 (leading zero lost)
- **Kind:** identifier. **Checkable from:** local files.
- **Quoted from the note:** "OSD-242 B1 has `906`, three characters, no other animal does; padded to `0906` and flagged `rfid_padded` (PLAUSIBLE: leading zero lost, as in RR-23 F5)."
- **Overlap with the first 42:** F5 (sister: lost leading zeros; OSD-242 and OSD-478 f20 not listed in F5; C6 covers the f4 typo)
- **If true:** RFID matching misses these animals
- **First look:** YES (B1 part): s_OSD-242.txt B1 = 906 while B2 = 6C2B, B3 = 4A22; the f20 part not re-read


## RR-10 (SpaceX-21)

### N47  OSD-612  (tier 3; package 3)

- **Record and field:** s_OSD-612.txt, Comment[Euthanasia Time (hh:mm:ss)], ten wild-type animals
- **Value in the record:** Flight '09:34:00 GMT' ... '14:09:00 GMT'; ground '04:34:00 EST' ... '09:10:00 EST' (G9)
- **Should be / conflicts with:** Time zone differs between groups inside one column (a reader dropping the suffix is 5 h wrong for ground); converted, G9 = 14:10 UTC against F9 14:09
- **Kind:** other. **Checkable from:** local files.
- **Quoted from the note:** "The time zone is written inside the value and differs between groups (flight GMT, ground EST); a reader that drops the suffix gets the ground times wrong by 5 h."
- **Overlap with the first 42:** none found
- **If true:** The only kill-clock-time field in the repository can be misread by 5 h; not an error in the strict sense
- **First look:** YES: s_OSD-612.txt F9 '14:09:00 GMT'; G9 '09:10:00 EST'

### N48  OSD-612 (sister OSD-563, 564, 462)  (tier 3; package 3)

- **Record and field:** s_OSD-612.txt sample row RR10_BRN_FLT_WT_F9 vs the count table (GLDS-588_..._RSEM_Unnormalized_Counts_GLbulkRNAseq.csv)
- **Value in the record:** F9 has a sample-table row and a euthanasia time but no count column (nine sample columns: F1, F3, F5, F7 flight)
- **Should be / conflicts with:** Study text says four wild-type flight animals; the table lists five
- **Kind:** file content. **Checkable from:** local files.
- **Quoted from the note:** "OSD-612: sample table lists 10 animals (F9 included) but the count table has 9 columns; F9 has no column (the study text says 4 wild-type flight animals)."
- **Overlap with the first 42:** A9 (sister: sample sets differ between tables; A9 is OSD-246)
- **If true:** A row that appears to be data is not; counts of animals per group differ between text, table and counts
- **First look:** YES: s_OSD-612.txt has RR10_BRN_FLT_WT_F9 (14:09:00 GMT); count header has F1, F3, F5, F7 only (10 columns incl. gene id, 5 ground + 4 flight)

### N49  OSD-462  (tier 3; package 3)

- **Record and field:** a_OSD-462_..._illumina-upx.txt (40 data rows) vs GLDS-462_rna_seq_RSEM_Unnormalized_Counts_UPX_GLbulkRNAseq.csv (46 sample columns)
- **Value in the record:** UPX assay table 40 samples; UPX count table 46 columns
- **Should be / conflicts with:** Animals V7-V12 have count columns but no assay rows
- **Kind:** file content. **Checkable from:** local files.
- **Quoted from the note:** "The assay tables disagree with the count tables: the UPX assay table lists 40 samples but the count table has 46 columns (V7-V12 have no assay row, so their `library_batch` is empty)."
- **Overlap with the first 42:** A9 (sister: table sample sets differ)
- **If true:** Library batch and assay metadata missing for six animals' UPX libraries
- **First look:** YES: assay table rows = 40; UPX RSEM count table sample columns = 46

### N50  OSD-563; OSD-564; OSD-612 vs OSD-899; OSD-900  (tier 3; package 3)

- **Record and field:** Parameter Value[Age at Euthanasia], ground-control animals
- **Value in the record:** '18 - 19' / '18 -19' (OSD-563, 564, 612) vs '19-20' (OSD-899, 900)
- **Should be / conflicts with:** Ground animals were killed three days after flight; 19-20 in the two studies with all groups; the 563/564/612 value looks copied from flight
- **Kind:** numeric value. **Checkable from:** local files.
- **Quoted from the note:** "Age at euthanasia of ground animals: 18-19 weeks in OSD-563, 564, 612 but 19-20 in OSD-899, 900. PLAUSIBLE ... the 563/564/612 ground value is the flight value copied."
- **Overlap with the first 42:** C3 (same pattern: age copied from another group; C3 is OSD-667)
- **If true:** Age covariate wrong by one week for 15 ground samples in three studies
- **First look:** YES: ground rows OSD-563 5 x '18 - 19', OSD-564 5 x '18 - 19', OSD-612 5 x '18 -19'; OSD-899 10 x '19-20', OSD-900 10 x '19-20'

### N51  OSD-900; OSD-612; OSD-462; others of RR-10  (tier 3; package 3)

- **Record and field:** Date and age field formats across the seven RR-10 studies
- **Value in the record:** OSD-900 writes dates 'Jan-02-2021'; others '02-Jan-2021'; OSD-612 writes '18 -19' with spaces; genotype is a Factor Value in 667/899/900 and a Characteristic in 462/563/564/612; OSD-462 has no Euthanasia Date or Age at Euthanasia field
- **Should be / conflicts with:** One format per field across sister studies
- **Kind:** other. **Checkable from:** local files.
- **Quoted from the note:** "Differences in recording format only: OSD-900 writes dates as `Jan-02-2021` (everyone else `02-Jan-2021`); OSD-612 writes `18 -19` with spaces; genotype is Factor Value in three studies, Characteristic in four."
- **Overlap with the first 42:** F1 (sister: formatting that breaks matching)
- **If true:** Breaks automatic matching; no value is wrong
- **First look:** YES: OSD-900 dates '13-Dec-2020', 'Jan-02-2021', 'Jan-05-2021', 'Jan-06-2021'; OSD-612 age '14 - 15' / '18 -19'; OSD-462 headers: no Euthanasia Date and no Age at Euthanasia


## RR-23 (SpaceX-21)

### N52  OSD-515; OSD-512 (other RR-23 studies)  (tier 2; package 3)

- **Record and field:** Count-table columns RR23_TMS_GC_G7, RR23_TMS_VIV_V7, RR23_TMS_VIV_V9 (OSD-515); RR23_ADR_FLT_F5, F7, GC_G1, GC_G9, VIV_V1, V4, V5 (OSD-512)
- **Value in the record:** Labelled thymus / adrenal; our tier-2 'indicative' marker calls show admixture (thymus: foreign tissue; adrenal: adipose up to 0.35, in 8 of 30 samples)
- **Should be / conflicts with:** Sister of A4 (OSD-515 F7-F9 thymus) and A5 (OSD-576 V1): lower-confidence tissue admixture, 'caution flags, not exclusions'
- **Kind:** tissue. **Checkable from:** needs raw counts (local) and the earlier marker scripts.
- **Quoted from the note:** "Further flags from our tissue-identity table ... `admixture:v2B` OSD-515 G7 and V9, `admixture:v2Bt2` OSD-515 V7; `admixture:v2At2` OSD-512 F5 (adrenal 16 %), `admixture:v2Ct2` OSD-512 F7, G1 (both replicates), G9, V1, V4, V5. Treat as caution flags, not exclusions."
- **Overlap with the first 42:** A4, A5 (sister samples/studies, lower confidence); V2 tier-2 was deliberately not reported
- **If true:** Thymus and adrenal samples with some foreign tissue enter flight-versus-ground comparisons; effect small per sample
- **First look:** YES for existence: all ten column names are in the count tables; the admixture values not re-computed in this first look


## RRRM-2 / RR-17 (SpaceX-18)

### N53  OSD-561; OSD-562  (tier 1; package 3)

- **Record and field:** Factor Value[Euthanasia Location], ISS-T flight animals FO12, FO13, FO15, FO18 (OSD-561) and FO18, FY10 (OSD-562), ground-control animal GO20 (OSD-562)
- **Value in the record:** OSD-561: 'On Earth' for four old ISS-T flight animals; OSD-562: 'On Earth' for ISS-T flight FO18 and FY10 and 'On ISS' for ground-control GO20
- **Should be / conflicts with:** ISS-T flight animals were euthanised on the ISS ('On ISS' in OSD-580 and 771); ground controls on Earth
- **Kind:** group label. **Checkable from:** local files.
- **Quoted from the note:** "OSD-561 records `On Earth` for four old ISS-T flight animals (FO12, FO13, FO15, FO18 ...) while 580 and 771 say `On ISS`. OSD-562 records `On Earth` for ISS-T flight FO18 and FY10 and `On ISS` for the **ground-control** animal GO20."
- **Overlap with the first 42:** A6 (same mission; OSD-771 age factor)
- **If true:** Euthanasia Location is a Factor Value that defines NASA's comparison groups: 7 samples sit in the wrong location group in two brain studies (a ground control inside the on-ISS group)
- **First look:** YES: s_OSD-561.txt FO12, FO13, FO15, FO18 'On Earth'; s_OSD-562.txt FO18 and FY10 (ISS-T) 'On Earth', GO20 'On ISS'

### N54  OSD-613 (sister OSD-580, OSD-771)  (tier 3; package 3)

- **Record and field:** s_OSD-613.txt, Parameter Value[duration], nine ISS-T flight animals
- **Value in the record:** 53 for all nine
- **Should be / conflicts with:** 54 to 56 for the same animals in OSD-580 and OSD-771 (FO17 and FO19 56, FY7 54), in step with their euthanasia dates (16-19 Sep = 53-56 days)
- **Kind:** numeric value. **Checkable from:** local files.
- **Quoted from the note:** "OSD-613 days in flight: the exposure-duration field is 53 for all nine ISS-T flight animals, whereas the same animals carry 54 to 56 in 580/771 (FO17 and FO19 56, FY7 54), in step with their euthanasia dates."
- **Overlap with the first 42:** none found
- **If true:** Flight duration understated by up to 3 days for some animals; matters for dose-response by duration
- **First look:** YES: OSD-613 9 x 53; OSD-771 ISS-T 53 (3), 54 (2), 55 (3), 56 (2); OSD-580 same

### N55  OSD-771 (siblings OSD-561, 562, 580)  (tier 3; package 3)

- **Record and field:** s_OSD-771.txt, Parameter Value[duration] for live-return flight animals, and i_Investigation.txt protocol text
- **Value in the record:** 32 (OSD-771) vs 33 (OSD-561, 562, 580); text: 'returned live to Earth after 3 days'
- **Should be / conflicts with:** Same animals; the other studies say 32 days in text and 33 in the field
- **Kind:** protocol text. **Checkable from:** local files.
- **Quoted from the note:** "LAR days in flight: 33 in 561, 562 and 580, 32 in 771 for the same animals; and the OSD-771 protocol text says the animals "returned live to Earth after 3 days" where the other studies say 32."
- **Overlap with the first 42:** A6 (same study)
- **If true:** Duration of the live-return exposure misread (3 vs 32 days) from text; field differs by one day
- **First look:** YES: OSD-771 text 'returned live to Earth after 3 days and allowed to recover for 24 days'; OSD-771 10 LAR flight rows duration 32; OSD-580/561/562 LAR duration 33

### N56  OSD-771 (and OSD-580, 561, 562, 613)  (tier 3; package 3)

- **Record and field:** Per-animal duration field of ISS-T flight animals (53-56 days) vs i_Investigation.txt text
- **Value in the record:** Field 53-56 days (rising with euthanasia date 16-19 Sep); text 'sacrificed on-orbit after 55-58 days'
- **Should be / conflicts with:** Text and field differ by two days
- **Kind:** protocol text. **Checkable from:** local files.
- **Quoted from the note:** "per-animal dates **2019-09-16 to 09-19**, recorded days in flight 53 to 56 (rising with the date; the study text says 55-58: a two-day difference, not resolved)."
- **Overlap with the first 42:** none found
- **If true:** Flight length misstated by two days
- **First look:** YES: OSD-771 text '... were sacrificed on-orbit after 55-58 days (ISS Terminal, ISS-T)'; field 53-56

### N57  OSD-561; OSD-580; OSD-771  (tier 1; package 3)

- **Record and field:** GLDS-556/573/674_rna_seq_contrasts_GLbulkRNAseq.csv and *_differential_expression_*: condition names 'Space Flight & 12 week & On Earth', 'Ground Control & 12 week & On Earth'
- **Value in the record:** Conditions defined by treatment, age and euthanasia location only; ISS-T and live-return ground controls (GC_ISS-T, GC_LAR) both fall into 'Ground Control & ... & On Earth'; live-return flight into 'Space Flight & ... & On Earth'
- **Should be / conflicts with:** A contrast should compare matched cohorts (ISS-T flight vs ISS-T ground; LAR flight vs LAR ground); cohort is not in the group definition
- **Kind:** file content. **Checkable from:** local files.
- **Quoted from the note:** "NASA's RRRM-2 DE tables (OSD-561, 580, 771) define conditions by age and location only ("On Earth" for both live-return and ground), so a NASA contrast mixes cohorts ... Candidate record issue, not verified."
- **Overlap with the first 42:** A6 (OSD-771: same study; the age mix and this cohort mix both define NASA's ten groups)
- **If true:** Anyone using NASA's contrasts for RRRM-2 compares groups that pool two cohorts killed under different procedures and 24+ days apart
- **First look:** YES for the structure: s_OSD-771.txt Factor Value[Euthanasia Location] 'On Earth' for GC_ISS-T (10) and GC_LAR (10) and FLT_LAR (10); contrasts file names groups like '(Basal Control & 12 week & On Earth)v(Space Flight & 12 week & On ISS)'; whether NASA's analysis pooled the cohorts not computed


## Ground preservation studies (OSD-49, 235, 236, 272, 273, 274)

### N58  OSD-235; OSD-236 (and OSD-272, 273, 274)  (tier 2; package 3)

- **Record and field:** GLDS-235/236 differential-expression tables vs the published Tables 2 and 3
- **Value in the record:** Deposited tables: liver 7203 / 9199 / 3413 and quadriceps 778 / 2979 / 10 genes (ERCC-normalised 97/369/7)
- **Should be / conflicts with:** Paper: liver 3798 / 784 / 2118; quadriceps 2 / 36 / 2
- **Kind:** file content. **Checkable from:** needs a paper (and recomputation from counts).
- **Quoted from the note:** "Record anomaly (published numbers): the deposited NASA DE tables do not reproduce the paper's Tables 2 and 3. Liver carcass dry ice vs immediate LN2: paper 3798 DEG; NASA table GLDS-235 7203 (my re-analysis 8781)."
- **Overlap with the first 42:** none found
- **If true:** Anyone using the deposited tables to check the published preservation effect gets numbers an order of magnitude different
- **First look:** NOT CHECKABLE in a few minutes: needs the paper's tables and a differential-expression run; files exist locally

### N59  OSD-273 (siblings OSD-272, 274)  (tier 3; package 3)

- **Record and field:** i_Investigation.txt protocol text 'Dissection times were recorded' vs sample/assay tables
- **Value in the record:** Text says times were recorded; no time column exists (only Comment[Euthanasia Date], Comment[Liver Collection Date])
- **Should be / conflicts with:** The recorded dissection times are absent from the deposit
- **Kind:** protocol text. **Checkable from:** local files.
- **Quoted from the note:** "Duration per animal: OSD-273 text says "Dissection times were recorded" but the record carries no such column."
- **Overlap with the first 42:** none found
- **If true:** The per-animal timing needed to test time-of-day confounding is missing though the text says it exists
- **First look:** YES: OSD-273 text contains 'Dissection times were recorded, and all tissues were weighed ...'; s_OSD-273.txt has only Euthanasia Date and Liver Collection Date as time/date columns

### N60  OSD-273  (tier 3; package 3)

- **Record and field:** Count/DE tables, column Mmus_C57-6J_LVR_Wcar_CryoC_FourthSet_Rep2_M53
- **Value in the record:** 'Wcar'
- **Should be / conflicts with:** All other whole-carcass samples are spelled 'WCar'
- **Kind:** identifier. **Checkable from:** local files.
- **Quoted from the note:** "Record anomaly (new, harmless): OSD-273 column `Mmus_C57-6J_LVR_Wcar_CryoC_FourthSet_Rep2_M53` is spelled "Wcar", all other whole-carcass samples "WCar"."
- **Overlap with the first 42:** F1 (sister: naming damage that breaks matching)
- **If true:** Case-sensitive grouping drops one sample from its group
- **First look:** YES: GLDS-273_rna_seq_RSEM_Unnormalized_Counts header has Mmus_C57-6J_LVR_Wcar_CryoC_FourthSet_Rep2_M53; 22 other 'WCar' columns


## Cross-study metadata and tables (from the label audit)

### N61  OSD-74; OSD-117 (and two further dose columns)  (tier 2; package 3)

- **Record and field:** s_OSD-74.txt Factor Value[Absorbed Radiation Dose] + Unit; s_OSD-117.txt Parameter Value[absorbed radiation dose] + Unit
- **Value in the record:** OSD-74: 0 'gray' (18 rows) beside 30/10/80 'centigray'; OSD-117: 90 'centigray' (12) beside 0 'gray' (3)
- **Should be / conflicts with:** One unit per dose column (the catalogue string drops the unit, so '50' is 50 Gy, cGy or mGy by study)
- **Kind:** numeric value. **Checkable from:** local files.
- **Quoted from the note:** "Dose units (D14): 266 dose columns in 205 studies; units milligray 137, gray 84, centigray 30, none 6, mixed within a column 4, plus non-radiation (microgram per ml in OSD-95), millisievert (OSD-225); catalogue group strings drop the unit."
- **Overlap with the first 42:** F4 (sister: mixed units in one dose column; F4 names OSD-92 only)
- **If true:** A reader or program taking the numbers without units mis-scales doses by 100x within one study
- **First look:** YES: OSD-74 values 0 (gray) and 30/10/80 (centigray); OSD-117 90 (centigray) and 0 (gray); the two further columns are not named in the note

### N62  OSD-95; OSD-225  (tier 3; package 3)

- **Record and field:** s_OSD-95.txt Factor Value[Dose] + Unit; s_OSD-225.txt Parameter Value[absorbed radiation dose] + Unit
- **Value in the record:** OSD-95: 25/50/75 'microgram per milliliter' in a dose column; OSD-225: 50 'millisievert' in an absorbed-dose column
- **Should be / conflicts with:** Absorbed dose should be in gray (or submultiple); sievert is an equivalent dose; microgram/ml is a drug concentration
- **Kind:** numeric value. **Checkable from:** local files.
- **Quoted from the note:** "Dose units (D14): ... plus non-radiation (microgram per ml in OSD-95), millisievert (OSD-225)"
- **Overlap with the first 42:** F4 (sister)
- **If true:** Unit-blind pooling of dose columns mixes drug and radiation doses
- **First look:** YES: OSD-95 8/7/6 rows with 25/75/50 microgram per milliliter; OSD-225 3 rows 50 millisievert

### N63  OSD-97; OSD-131; OSD-158; OSD-232; OSD-161; and OSD-98, 102, 103, 105  (tier 3; package 3)

- **Record and field:** Characteristics[Organism] in the sample tables
- **Value in the record:** r7: blank organism in OSD-97, 131, 158, 232 (and OSD-190 and 2 samples of OSD-161); 'Not Applicable' in OSD-98, 102, 103, 105 and others
- **Should be / conflicts with:** A mouse study should say Mus musculus (some Not Applicable rows are legitimate pools)
- **Kind:** other. **Checkable from:** local files.
- **Quoted from the note:** "Missing organism: 5 studies blank (OSD-97, 131, 158, 190, 232), 12 'Not Applicable' (OSD-98, 102, 103, 105, 138, 277, 574, 734, 832-834, 890; some are legitimate non-organism samples), 2 with partial blanks (OSD-161 2 samples, OSD-190 18)."
- **Overlap with the first 42:** E1 (OSD-190 part: the live web service omits fields present in the file)
- **If true:** Organism filters on the web service drop these samples
- **First look:** PARTLY: OSD-161 2 blank organism rows yes; OSD-98 2, OSD-102 4, OSD-103 1, OSD-105 1 'Not Applicable' rows yes; OSD-190 organism is present in the local file (C. elegans x18), so that item is the E1 web-service effect; OSD-97/131/158/232 ISA files sit in a sub-folder and were not read

### N64  OSD-374  (tier 3; package 3)

- **Record and field:** s_OSD-374.txt (16 sample rows) vs count tables of GLDS-374 (8 sample columns, e.g. 'Mouse_hippocampus_1-2')
- **Value in the record:** 16 catalogue/sample-table rows; 8 pooled columns
- **Should be / conflicts with:** Each count column pools two samples, so sample counts differ between tables
- **Kind:** file content. **Checkable from:** local files.
- **Quoted from the note:** "6,786 sample columns, 6,779 matched to `catalogue/samples.csv` (the 7 unmatched are OSD-374: 8 pooled columns against 16 catalogue rows)."
- **Overlap with the first 42:** A9 (sister: sample sets differ between tables)
- **If true:** n is half of what the sample table suggests; pooled samples cannot be treated as independent replicates
- **First look:** YES: s_OSD-374.txt 16 rows; RSEM count table 9 columns (gene id + 8); trimming reports named 'hippocampus_1-2', '3-4', ...

### N69  OSD-65  (tier 3; package 3)

- **Record and field:** s_OSD-65.txt, collection date field (all 46 samples)
- **Value in the record:** '04-MAR-2015 and 15-MAY-2015' for every sample; sample names ambiguous (only 30 of 46 parse as location x flight)
- **Should be / conflicts with:** One collection date per sample (sessions F1 on 2015-03-04 and F2 on 2015-05-15)
- **Kind:** date. **Checkable from:** local files.
- **Quoted from the note:** "BUT sample names are ambiguous (only 30 of 46 parse as location x flight; control and relabelled samples), the ISA lists one collection-date string "04-MAR-2015 and 15-MAY-2015" for all"
- **Overlap with the first 42:** none found
- **If true:** Samples cannot be assigned to the two sampling sessions from the record
- **First look:** YES: s_OSD-65.txt 46 rows all with '04-MAR-2015 and 15-MAY-2015'


## Plant records

### N66  OSD-480  (tier 2; package 3)

- **Record and field:** s_OSD-480.txt, Characteristics[Run Number] (runs 1-4) vs the paper's supplement Fig. S4 (five runs A-E) and its ANOVA (four runs)
- **Value in the record:** Sheet runs 1 (64 rows), 2 (176), 3 (128), 4 (40); run 4 = 6-day seedlings at 0.29 and 0.38 g
- **Should be / conflicts with:** Fig. S4 lists five runs A-E with no counterpart to sheet run 4: either Fig. S4 omits a repeat of the D range or the sheet's run 4 label is wrong
- **Kind:** other. **Checkable from:** needs a paper (supplement Fig. S4); sheet side local.
- **Quoted from the note:** "Sheet run 4 (6 d, 0.29 and 0.38 g only) has no counterpart in Fig. S4. So either Fig. S4 omits a repeat of the D range, or the sheet's run 4 label is wrong."
- **Overlap with the first 42:** none found
- **If true:** Gravity level is aliased with run and seedling age (5 vs 6 days); a mislabelled or unreported run changes whether the 0.29-0.526 g expression 'jump' is real
- **First look:** YES for the record side: run numbers 1-4 with 64/176/128/40 rows; paper side not checked

### N67  OSD-480  (tier 3; package 3)

- **Record and field:** i_Investigation.txt protocol text '5-day (120 h) experiment' vs s_OSD-480.txt Parameter Value[Growth Time]; sample rows vs raw files
- **Value in the record:** Text: 5-day experiment; sheet: growth time 6 d for runs 3 and 4 (168 rows); 408 sample rows but 400 FASTQ pairs (800 FASTQ files listed)
- **Should be / conflicts with:** Growth time and library counts should agree between text, sheet and file list
- **Kind:** protocol text. **Checkable from:** local files.
- **Quoted from the note:** "Run 2 ... Images were captured at various points during the experiment and at the conclusion of the 5-day growth period ... 408 libraries in the sheet; the manifest lists 800 FASTQ files (400 pairs)."
- **Overlap with the first 42:** none found
- **If true:** Seedling age and library count misread; eight sample rows have no raw reads
- **First look:** YES: text 'At the end of the 5-day (120 h) experiment'; sheet growth time 5 d (240 rows), 6 d (168 rows); 408 sample rows; manifest 800 FASTQ entries for OSD-480

### N68  OSD-223  (tier 3; package 3)

- **Record and field:** s_OSD-223.txt, Factor Value[Altered Gravity]
- **Value in the record:** 14 flight samples '0.76G by centrifugation' (pooled); 16 'uG'; 10 ground '1G on Earth'
- **Should be / conflicts with:** The paper (Sheppard 2021) resolves the cassettes into 0.53, 0.65 and 0.88 g
- **Kind:** group label. **Checkable from:** local files (sheet); a paper for the cassette values.
- **Quoted from the note:** "NASA sheet: microgravity, "0.76 g" (pooled), 1 g ground. The paper (Sheppard 2021) resolves cassettes into 0.53, 0.65, 0.88 g; that resolution is lost in NASA's labels"
- **Overlap with the first 42:** none found
- **If true:** Gravity-dose analyses see one level where the experiment had three
- **First look:** YES: s_OSD-223.txt 14 rows '0.76G by centrifugation'


## Other (NASA web service, histology, habitat survey)

### N71  NASA Environmental Data Application (EDA) API, mission RR-7 telemetry  (tier 3; package 3)

- **Record and field:** https://visualization.osdr.nasa.gov/eda/api/missions/<m>/telemetry_data/ (JSON rows)
- **Value in the record:** 43,898 rows for 21,948 unique times (temperature repeated on the second row); radiation units not stated; telemetry empty for RR-4, RR-8, RR-17, RR-22
- **Should be / conflicts with:** One row per time stamp; units stated
- **Kind:** other. **Checkable from:** needs live NASA service.
- **Quoted from the note:** "rows duplicated in the RR-7 JSON: 43,898 rows for 21,948 times, with temperature repeated on the second row."
- **Overlap with the first 42:** E1 (sister: the web service returns something other than the downloadable tables say)
- **If true:** Anyone averaging telemetry from the API double-counts half of the rows; some missions return nothing
- **First look:** NOT CHECKABLE locally: saved samples are under <downloaded copy, not redistributed> (not read in this first look)

