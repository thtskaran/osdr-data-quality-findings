# V6-D  OSD-771 (kidney, Rodent Research Reference Mission 2): Age factor disagrees with YNG/OLD in sample names for groups returned alive

## Claim as given
For the groups returned alive, the Age factor recorded for the samples disagrees with the young and old codes (`YNG`, `OLD`) in the sample names.

## What I would see if it were false
Factor Value[Age] = 12 week for every `_YNG_` sample and 29 week for every `_OLD_` sample; or a mismatch where the name is wrong and the other RRRM-2 studies agree with the factor.

## What NASA's record says today
- Local copy and live service identical for OSD-771 (live ISA zip fetched 2026-12-18 ~11:0x UTC; `external/verification/v6_identifiers/live/OSD-771/`; `s_OSD-771.txt` compared with `cmp` against the local copy: see `live/fetch_log.txt`; all 31 sample tables compared are recorded in `live_vs_local.out`).
- `s_OSD-771.txt` (80 rows): `Factor Value[Age]` = 12 or 29; `Parameter Value[Age at Euthanasia]` = 12/20 (young) and 29/37 (old); `Comment[RFID]` per animal.
- The same wrong factor is in the processed deposit: runsheet `GLDS-674_rna_seq_bulkRNASeq_v2_runsheet.csv` (Factor Value[Age]) and `GLDS-674_rna_seq_SampleTable_GLbulkRNAseq.csv` (condition strings such as `Ground.Control...29.week...On.Earth`) and therefore the DESeq2 contrasts of `GLDS-674_rna_seq_contrasts_GLbulkRNAseq.csv`.

## What the original deposit and paper say
Study description: forty female C57BL/6NTac mice, twenty 12 weeks and twenty 29 weeks old at launch, half flown. Sample names (YNG = young cohort, OLD) are in the same file. The eight other RRRM-2 studies (OSD-402, 403, 404, 405, 561, 562, 580, 613) record Factor Value[Age] and (where present) Age at euthanasia for the same Source Names. No paper is attached to OSD-771.

## Method
`checks/d1_osd771_age.py` (+ `.out`, `d1_osd771_flagged_samples.csv`): code from sample name vs Factor Value[Age]; same animal (Source Name) in the other eight RRRM-2 studies (crosstab); gene-expression classifier of age code (logistic regression on VST, trained on the 64 samples whose factor and name agree, 5-fold CV accuracy reported as the method error rate) applied to the 16 discordant samples; composition of NASA's DESeq2 groups from the SampleTable.

## Result
- 16 of 80 samples have Factor Value[Age] opposite to the YNG/OLD code in the name (12 week with OLD: 8; 29 week with YNG: 8). All 16 are in groups returned alive (Space Flight "On Earth" 6; Ground Control 6; Vivarium Control 4); none in basal controls or on-ISS samples. List: `d1_osd771_flagged_samples.csv`: FLT_LAR FO1, FO5, FY6, FY10, FY14, FO17; GC_LAR GY1, GY3, GY5, GO11, GO13, GO15; VIV_LAR VO3, VO7, VY16, VY19.
- Parameter Value[Age at Euthanasia] agrees with the name code in all 80 rows (YNG 12 or 20; OLD 29 or 37). So the Age factor is the inconsistent field inside the record.
- In the eight other RRRM-2 studies the Age factor agrees with the name code for all overlapping animals (402: 8/8, 403: 8/8, 404: 4/4, 405: 4/4, 561: 17/17, 562: 17/17, 580: 78/78, 613: 8/8) and Age at euthanasia agrees too (561, 562, 580, 613).
- Expression: age classifier CV accuracy 89% (64 samples). On the 16 discordant samples it agrees with the name code in 15 and with the recorded factor in 1 (GY5, p(old)=0.94). Moderate evidence, in the same direction as the other studies.
- Propagation: in NASA's DE design, each "12 week / On Earth" and "29 week / On Earth" group of flight, ground and vivarium animals is a mixture of young and old animals (SampleTable crosstab): Ground Control 12 week = 7 young + 3 old; 29 week = 7 old + 3 young; Space Flight (On Earth) 12 week = 2 young + 3 old; 29 week = 2 old + 3 young; Vivarium 12 week = 8 young + 2 old; 29 week = 8 old + 2 young. Contrasts using these groups compare mixed-age groups.

## Innocent explanations considered
- Factor Value[Age] meaning something other than age at launch: 12/29 is the age at launch in all eight sister studies and for 64 of the 80 samples here. Rejected.
- Names wrong instead of factor: eight sister studies, Age at euthanasia in the same record, and 15/16 expression calls support the names.
- Cohort relabelling after landing: not documented anywhere.

## Verdict
CONFIRMED. The Age factor (and everything derived from it in the processed deposit) is wrong for 16 of 80 samples in OSD-771.

## Who appears to be wrong
NASA's metadata record for OSD-771 (factor assignment, likely a sort/fill error for the `LAR` groups); NASA's processing (GLDS-674 runsheet, SampleTable, contrasts and DE tables) inherited it.

## Correction to request
`s_OSD-771.txt`, `Factor Value[Age]`: set to 12 for the eight `_YNG_` samples listed with 29 and to 29 for the eight `_OLD_` samples listed with 12 (16 cells). Then regenerate `GLDS-674_rna_seq_bulkRNASeq_v2_runsheet.csv`, `SampleTable`, `contrasts`, normalised/VST counts and differential-expression tables, or at least flag the DE tables as computed with mixed-age groups.

## Five-minute check
Open `s_OSD-771.txt` in a spreadsheet; add a column that extracts YNG/OLD from Sample Name; filter rows where it is OLD and `Factor Value[Age]` = 12; 8 rows appear (and 8 more for YNG/29). Compare with `Parameter Value[Age at Euthanasia]` (37 for those OLD rows).

## Confidence
High.

## Scripts and outputs
`checks/d1_osd771_age.py`, `d1_osd771_age.out`, `d1_osd771_flagged_samples.csv`. (Sister-study crosstab was produced in an exploratory read-only step; reproduced in `checks/b3_scan.py` output, field `age_factor`, mission RRRM2: 16 animals.)
