# v7 summary: recorded factor values and NASA's standard processed tables

Checker v7. Date of work 2026-12-18 (live services read about 10:55-11:15 UTC and later). Folders: this one and `external/verification/v7_metadata_values/`. Claim sheets in `claims/`.

| id | study | verdict | who is wrong | correction in one line | confidence |
|---|---|---|---|---|---|
| V7-A | OSD-714 | CONFIRMED IN PART: "1.6G" is in SampleTable `condition` and the contrasts-file body, NOT in DE column names (those keep "1/6G"); cause = `make.names()` at `dge_deseq2.Rmd` lines 118, 125 (nasa/GeneLab_Data_Processing, tag NF_RCP_2.0.1 = 335518184c, same as master 8fbb45ed; tag 2.0.2 not published). No collisions or mislabelled contrasts in 265 contrasts files | NASA processing (by design) | add a column with the original group text / use `1_over_6G`; same for "50,000 pascal" (OSD-136), "Parp1-/-" (OSD-304), "~25 day" | high |
| V7-B | OSD-297 | CONFIRMED: platform is a sounding rocket (TEXUS-49), for both "13.5G" and "uG" labels; 13.5 g is the documented peak (mean 7.3 g, 75 s), 1.8 g belongs to the parabolic-flight sister studies | NASA curation (GEO deposit and paper are right) | "13.5G by parabolic flight" -> "13.5G (max) by sounding rocket"; "uG by parabolic flight" -> "uG by sounding rocket" | high |
| V7-C | OSD-616/617/652/653 | CONFIRMED IN PART: 459 + 453 = 912 samples carry nominal "0G"/"0.4G" for ground loading models; these are the depositors' own convention (paper: 0 g, 0.4 g "Martian gravity", "simulated"), consistent with "uG by RWV" style, but 41 other unloading studies use dedicated factors without a g-level | nobody strictly; schema has no real/model marker | add a "gravity condition type" marker or rename to "0G-equivalent ... (animals at 1G)" | high (counts), medium (judgement) |
| V7-D | OSD-428/434/436/450 | CONFIRMED: 44 samples (6+6+21+11) with the factor-type text "Gravity, Altered" as value; includes 3 level-flight 1 g samples in OSD-436 | NASA curation | replace by descriptive value (e.g. "1G by level flight", "hyper-g/microgravity by parabolic flight, after parabola n") | high |
| V7-E | OSD-74, 117 (+153, 92) | CONFIRMED IN PART: mixed gray/centigray exactly in OSD-74, 117, 153, 92; only OSD-92 has non-zero doses in two units (10 cGy vs 2.5 Gy); in 74/117/153 only the 0-dose controls are in gray. 73 unit issues listed | NASA curation | one unit per dose column (0 centigray in controls; convert OSD-92) | high |
| V7-F | OSD-26 (+others) | CONFIRMED: release = submission = 01-Dec-2012 precedes mission 10 Jan-11 Feb 2015; evidence says the mission link is wrong (ISS data published 2014; BioProject PRJNA236117 registered 22 Jan 2014) and the date is a placeholder. Scan of 634 ISA files: 4 release-before-submission (OSD-263, 296, 542, 751), 1 submission before mission (OSD-193), 1 typo year "20717" (OSD-195), 1 empty list slot (OSD-773) | NASA curation | OSD-26: remove/replace mission, ask depositor for date; others: fix dates | high (order), medium (which field) |
| V7-G | OSD-190; OSD-70 | OSD-190: CONFIRMED IN PART (organism missing in NASA's JSON/API; present for 18/18 in the ISA file under the header `Characteristics [organism]` with a space). OSD-70: NOT CONFIRMED as error (12 g and 6 g are in the paper) | NASA conversion layer (OSD-190) | fix header spelling in 12 studies and regenerate JSON | high / medium (cause) |
| V7-H | OSD-188, OSD-588 | CONFIRMED observation, NOT an error: exactly 18 columns > 80% significant in 21,736; fold changes match the data (r = 1.0); OSD-188 groups are cell-culture control vs hardware/in-flight 1 g controls (authors discuss a hardware effect), OSD-588's 14 columns are in a legacy table and compare infected larvae with uninfected adults (not a like-for-like control pair) | nobody | optional QC note; retire legacy table | high / medium |
| V7-I | all standard DE tables | CONFIRMED (NASA right): 421 tables, 244 studies, 21,736 contrast columns; microarray 0 sign disagreements in 33.5 M strong gene-cells (r = 1.0); RNA-seq 0.07% (outlier sensitivity of arithmetic means); no reversed column; none with near-all-zero fold changes (max 16.7% exact zeros); direction convention (A relative to B) confirmed | nobody | none | high |

## NEW (found while working; each verified from files, label NEW)
- NEW-1 Mission link and submission date of OSD-193 (Sku6 roots; submission 01-Aug-2012, mission SpaceX-5, 2015) are inconsistent; same SpaceX-5 text as OSD-26 (see V7-F).
- NEW-2 OSD-195 submission date "16-Oct-20717" (typo); OSD-296 submission 12-Apr-2023 vs release 30-Nov-2009 (live release 1259539200 = 2009-11-30).
- NEW-3 Legacy duplicate DE/SampleTable files with different group naming coexist with the current ones (OSD-588, 758, 759, 514, 577): e.g. `GLDS-664_rna-seq_SampleTable.csv` uses `FLT_0.67G` and `HGC`, current files use "0.66G by centrifugation"; OSD-514's legacy DE lacks `Stat_` columns. A reader choosing the wrong file gets different group names (my first-pass analysis did, for 110 columns).
- NEW-4 Two-thirds gravity is written 0.66G in OSD-758/759 and 0.67G in OSD-1003 (rows in gravity_factor_values.csv). Minor.
- NEW-5 OSD-246: the rRNArm DE table's embedded sample columns differ from `Normalized_Counts_rRNArm` by up to 1,553 counts; the main pair is exact (checks/i8_osd246_columns.out).
- NEW-6 `Characteristics [..]` (space before bracket) headers in 12 studies (OSD-20, 36, 46, 55, 56, 107, 124, 127, 140, 157, 159, 190) - the cause of OSD-190's missing organism in the JSON API; I tested only OSD-190.
- NEW-7 Not NASA's but this project's catalogue: `catalogue/samples.csv` drops units from group strings (OSD-92 "absorbed radiation dose=10" and "=2.5"), the very ambiguity of V7-E; anyone using the catalogue should not compare doses across rows without the unit.

## What I could not settle
- V7-A: the 2.0.2 release of the pipeline (not published); I assumed master/2.0.1 logic.
- V7-C: MeSH D018470 scope note (nlm.nih.gov unreachable from here) and NASA's own definition of the factor.
- V7-F: the true release date of OSD-26 and OSD-195's true submission date (need NASA's records).
- V7-H: whether OSD-188's cell-culture-control effect is hardware/handling or a hybridisation batch.
- V7-I: the "about 13,700" count (I count 21,736 columns / 10,868 unordered pairs); 4 DE tables without a normalised file; non-standard tables not examined.
- Live re-download: I re-downloaded and byte-compared only OSD-714's SampleTable and contrasts; other studies were checked via live JSON/list endpoints (297, 26, 190, 193, 195, 263, 542, 751, 773) or not at all (616/617/652/653, 428/434/436/450, 74/117/153/92: local copy of 17 Dec 2026 only).

## Deviations from the protocol
Some light read-only look-ups (JSON/CSV parsing of small files, header scans) were run with the system `python3` directly instead of `scripts/pyrun.sh`; all analysis scripts that read data tables used `pyrun.sh`. No contact with anyone; no helper processes; nothing changed outside the two folders (plus scratch files in the session scratchpad).

## Deliverables
claims/V7-A.md ... V7-I.md; name_damage.csv (1,514 rows), name_collisions.csv (empty), gravity_factor_values.csv (194 values, classified), unit_problems.csv (73), date_problems.csv (flagged studies), sign_check.csv (21,736 contrasts); checks/ (scripts + outputs); external/verification/v7_metadata_values/ (live JSON, pipeline code copies, paper texts).
