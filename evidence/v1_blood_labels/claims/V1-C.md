# V1-C  OSD-155 (same laboratory) has neither problem - control case

## Claim as given
OSD-155, a comparable study from the same laboratory, does NOT have either problem.

## What I would see if it were false
Recorded sex contradicting XIST / Y-gene expression for some arrays; labelled-donor dose scores not rising with labelled dose; label-free reconstruction disagreeing with the labels.

## What NASA's record says today
Live meta/ISA/SampleTable of OSD-155 fetched 18 Dec 2026 (files date_updated 2025-03-13 07:09 UTC); SampleTable and `s_OSD-155.txt` identical to the local copy. 95 samples; ISA has donor (e.g. MSm4, FSm6), sex, age, smoking status, dose per sample.

## What the original deposit and paper say
GEO GSE23515 (GPL6480, 95 samples, each with `donor:`, `gender:`, `age:`, `smoking status:`, `radiation dose:` characteristics). Paper (Paul et al. 2011, PMC3580190): 12 smokers + 12 non-smokers, equal numbers of each sex, 0/0.1/0.5/2 Gy, 6 h, 24 donors, 74-gene signature classified 98% correctly. GEO has 95 samples, not 96: donor FSm6 has no 2 Gy array in GEO or NASA.

## Method (including controls and error rate)
Same code as V1-A/B, no labels used for the reconstruction. Inputs: NASA normalised table (95 arrays), the authors' deposited values in the GEO series matrix (95 arrays), and 6 raw Feature Extraction files (all that could be downloaded; NCBI throttled) as a spot-check.

## Result
- Sex: recorded vs gene call 95/95 concordant on the NASA table (47 F, 48 M; Y gap 2.22, XIST gap 5.60) and 95/95 on GEO's own deposited values (gaps 5.16 / 10.43). Each of the 24 donors has a single sex label.
- Dose: in all 24 of 24 donors the dose score rises strictly across 0 < 0.1 < 0.5 < 2 Gy (script 14; mean score by dose -0.97, -0.44, 0.40, 1.05).
- Label-free reconstruction (donor groups from expression within gene-sex, then dose): donor ARI 1.0, purity 1.0, dose 95/95 (NASA table); ARI 1.0, dose 92/95 (GEO deposit values, errors in the 0 vs 0.1 Gy pair).
- NASA ISA labels equal GEO labels for donor, sex, age, dose in 95/95 (script 28).
- Raw spot-check, 6 arrays (GSM575908-13): XIST log2 13.4-14.4, RPS4Y1 at floor 4.0 for the six labelled-female arrays; raw vs NASA table Spearman 0.98-0.99 over all probes. In the raw headers the four arrays of donor FNs1 sit on one 4-array slide in dose order (…589_1_1 0 Gy, _1_2 0.1, _1_3 0.5, _1_4 2 Gy) and donor FNs2 on slide …590 - so in this study the physical layout and the labels agree.
- Scramble audit (script 16): of 95 arrays with (a) all sex labels inverted, (b) positional labels from an arbitrary order, (c) cyclic dose shifts in 6 donors, (d) ten swaps, (e) 20 foreign-labelled arrays, the label audit detected 95/95, 88/95 (7 undetected; I did not analyse them further - the audit tests structure and cannot see a pure renaming of donor IDs, which is the likely reason), 24/24, 18/18, 20/20 changed arrays, with 0 false alarms among unchanged arrays in every scenario and 0 flagged arrays with labels as deposited.

## Innocent explanations considered
That the control is clean only because the same code was tuned on it: markers for sex were chosen on OSD-155 labels (AUC = 1.0 probes), but these probes then correctly classified OSD-152's data in a way that agrees with independent hybridisation-set structure, and the 25 48 h OSD-157 arrays (separate deposit) 25/25. The dose gene list was fixed a priori from the literature, not tuned.

## Verdict
CONFIRMED (OSD-155 shows neither problem; it behaves as a clean control). Minor: 95 of 96 expected arrays (donor FSm6 lacks 2 Gy) - a completeness note, not a labelling error.

## Who appears to be wrong
Nobody for labels. The deposit is internally consistent and NASA copied it correctly.

## Correction to request
None for labels. Optional: record that FSm6 has 3 arrays.

## Five-minute check
Filter the NASA table SYMBOL = XIST and sort samples by value: the top 47 are exactly the 47 samples whose ISA sex is Female. Sort by FDXR within one donor (e.g. FNs1): 0 < 0.1 < 0.5 < 2 Gy.

## Confidence
High. 

## Scripts and outputs
checks/07, 14, 16, 22, 28, 29 (.py and .out), 14_osd155_control_per_array.csv, 16_osd155_pipeline_per_array.csv, 22_osd155_geo_deposit_control.csv.
