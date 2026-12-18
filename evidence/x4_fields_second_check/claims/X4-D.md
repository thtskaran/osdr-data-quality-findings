# X4-D. OSD-771 (Rodent Research Reference Mission 2): Age factor

## Claim as given
For 16 of 80 samples, in the groups returned alive, the Age factor contradicts the young/old codes in the sample names and the separate age-at-euthanasia field; NASA's computed comparison groups for this study therefore mix young and old animals.

## What I would see if it were false
The Age factor would agree with the YNG/OLD code and the age-at-euthanasia field for all 80 rows, or the computed groups would be pure.

## What NASA's record says today
Live ISA zip (2026-12-18, ~13:20 UTC) identical to local. `s_OSD-771.txt` columns `Factor Value[Age]` (12 or 29), `Parameter Value[Age at Euthanasia]` (12, 29 for basal; 20 or 37 otherwise), sample-name token YNG/OLD. Processed files: `GLDS-674_rna_seq_bulkRNASeq_v2_runsheet.csv` (Factor Value[Age] "12 week"/"29 week"), `..._SampleTable_...csv` (condition string built from Spaceflight x Age x Location), `..._contrasts_...csv`, differential expression tables. Live meta JSON omits the numeric/unit factor values (see summary, NEW-1), so the table and processed files are the reference.

## What the original deposit and paper say
No external deposit identifier in the record (RNA-seq deposited via GeneLab). Internal evidence only.

## Method
`checks/d_check.py`: compare name code, Age factor and Age at euthanasia row by row; tabulate the runsheet/SampleTable groups.

## Result
- Age factor vs name code: 16 mismatches of 80, all in the "LAR" (live animal return, on Earth) groups: Flight LAR 6 (FO1, FO5, FY6, FY10, FY14, FO17), Ground LAR 6 (GY1, GY3, GY5, GO11, GO13, GO15), Vivarium LAR 4 (VO3, VO7, VY16, VY19). The 40 ISS-terminal and 10+10 basal rows have zero mismatches.
- Age at euthanasia vs name code: 0 mismatches of 80 (YNG = 12/20, OLD = 29/37). So two independent fields (name, age at euthanasia) agree with each other and disagree with the Age factor in those 16 rows.
- Effect on NASA's groups (runsheet and SampleTable, 80 samples): "Ground Control & 12 week & On Earth" = 7 young + 3 old; "Ground Control & 29 week" = 7 old + 3 young; "Space Flight & 12 week & On Earth" = 2 young + 3 old; "Space Flight & 29 week & On Earth" = 2 old + 3 young; "Vivarium Control & 12 week" = 8 young + 2 old; "Vivarium Control & 29 week" = 8 old + 2 young. Six of the ten condition groups are mixed (`d_check.out`), and these groups feed the 90-odd contrasts in the contrasts file.

## Innocent explanations considered
Age factor meaning age at launch rather than at euthanasia: it does not (basal 12/29 equals euthanasia age; same animals have 20/37 at euthanasia). Re-allocation of animals after splitting: no record; the name codes were assigned at the lab. The pattern in the flight LAR block alternates 12,29,12,29,... in row order, which looks like a fill pattern, not biology.

## Verdict
CONFIRMED.

## Who appears to be wrong
NASA metadata curation (Age factor) and, as a consequence, NASA's GeneLab processing (groups taken from the factor).

## Correction to request
`s_OSD-771.txt` `Factor Value[Age]` for the 16 rows: set to 12 where the name has YNG and 29 where OLD (e.g. FO1: 12 -> 29; FY6: 29 -> 12); then regenerate runsheet, SampleTable, contrasts, normalised counts and differential-expression files, and the md5sum list. Interim: flag the LAR groups.

## Five-minute check
In s_OSD-771, filter Parameter Value[Recovery Duration on Earth] = 24; add a column that tests whether the sample name contains "_OLD_" and compare with Factor Value[Age] = 29.

## Confidence
High.

## Scripts and outputs
`checks/d_scan.py`, `d_check.py`, `d_check.out`.
