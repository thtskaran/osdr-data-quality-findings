# X4-N. OSD-952 (RR-1 habitat videos): light-cycle label and day number

## Claim as given
Ten flight clips recorded 02:20-03:20 UTC on 26-29 October are labelled Light in the sample table's light-cycle field but fall in the dark period; the field is Light for every clip before noon and Dark for every clip after, as if derived from clock time. For three clips the day number in the machine-inferred behaviour table is one higher than in the sample table.

## What I would see if it were false
Habitat lights schedule shifted in late October, the behaviour table agreeing with the sample table, day numbers equal.

## What NASA's record says today
Live ISA zip of OSD-952 (2026-12-18) identical to local; live file list: behaviour csv 108,146,317 bytes (equal to local), date_updated 2026-05-01. `s_OSD-952.txt`: 177 clips, `Parameter Value[Recording Light Cycle]`, `Parameter Value[Recording Date]`, `[Recording Time (UTC)]`, `Factor Value[Mission Time]` (day). Protocol: "12h/12h light/dark cycle (0600-1800 GMT light)". Behaviour table `LSDS-168_Behavioral Segmentation_inferences_aligned.csv` has per-clip `Day` and `Light Cycle Phase`.

## What the original deposit says
The behaviour table (authors' deposit file) is the independent source here.

## Method
`checks/n_cmp.py`, `n_rule.py`: merge the two tables on clip name (177 of 177 match); compare label and day; test two rules against both tables.

## Result
- Light cycle: sample table says Light and behaviour table says Dark for exactly 10 clips (298_03-07-50 x2, 298_03-19-05 x2, 299_02-37-46 x2, 300_03-00-37 x2, 301_02-21-39 x2; recorded 02:21-03:19 UTC on 26-29 Oct 2014; protocol light period starts 06:00). Of the 177 clips the two tables disagree on no others.
- Clock rule "Light if before 12:00 else Dark" reproduces the sample-table label for 177/177 clips (0 exceptions), i.e. the field behaves as a clock-time derivative. The protocol rule (06:00-18:00) disagrees with the sample table for 18 clips (the 10 above plus 8 clips at 05:43-05:57 that both tables call Light: lights evidently come on a few minutes before 06:00, so those are not errors).
- Day: sample-table day equals calendar days since 27-Sep-2014 for 177/177 clips; behaviour-table Day differs for 3 clips (291_11-37-00_1389_Feeder_2: 22 vs 23; 292_11-37-00_1389_Feeder_1 and _Feeder_2: 23 vs 24), always one higher.

## Innocent explanations considered
Actual lights shift on ISS: no record; the authors' own behaviour table calls these clips Dark. Video content not inspected (clips not downloaded), so the physical state of the habitat lamps was not checked.

## Verdict
CONFIRMED (light cycle, 10 clips) and CONFIRMED (day numbers, 3 clips; the behaviour table is the one off by one).

## Who appears to be wrong
Light-cycle: NASA's sample table (field derived from clock time) vs the depositors' behaviour table and the protocol. Day: depositors' behaviour table (or NASA's merge of it).

## Correction to request
`s_OSD-952.txt` `Parameter Value[Recording Light Cycle]`: Light -> Dark for the 10 clips above. Behaviour csv `Day` (all rows of these clips): 23 -> 22 for 291_11-37-00_1389_Feeder_2; 24 -> 23 for 292_11-37-00_1389_Feeder_1 and _Feeder_2.

## Five-minute check
In the sample table filter Recording Date 26-29 Oct 2014 and Time before 04:00: label is Light; compare with the protocol sentence (0600-1800 GMT light) and the "Light Cycle Phase" in the behaviour csv.

## Confidence
High for the inconsistency; medium for "Dark is right" (video not viewed).

## Scripts and outputs
`checks/n_scan.py/.out`, `n_cmp.py/.out`, `n_rule.py/.out`.
