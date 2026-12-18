# X1-J: OSD-152 (human blood, 50 arrays): exact count of arrays whose recorded sex contradicts their sex genes

## Claim as given
One checker counted 40 arrays whose recorded sex contradicts their sex genes, another 39. Establish the exact number, array by array, from the raw files of the original deposit, and say which arrays are borderline and why.

## What I would see if it were false
Recorded sex (one value per donor, 5 arrays per donor) would agree with XIST (high in women) and Y-gene probes (high in men) in all arrays, apart from at most a few outliers.

## What NASA's record says today
- Live service looked at 2026-12-18 14:31 UTC: `https://osdr.nasa.gov/osdr/data/osd/meta/152` and `.../files/152`; ISA zip `OSD-152_metadata_OSD-152-ISA.zip` date_updated 2024-11-12; processed table `GLDS-152_array_normalized_expression_GLmicroarray.csv` (see checks/live_check.out). Sex is `Characteristics[Sex]` in `data/OSD-152/OSD-152_metadata_OSD-152-ISA/s_OSD-152.txt`: 25 Male, 25 Female, identical for the 5 arrays of each donor block.
- Source accession E-GEOD-8917 = GEO GSE8917.

## What the original deposit and paper say
- GEO GSE8917 sample characteristics (series matrix, `checks/osd152_geo_matrix.tsv`): `Gender: male/female` and `Age` per donor block; **identical to NASA's label for all 50 arrays** (0 differences). So NASA copied the deposit correctly.
- Paper (Paul and Amundson, Int J Radiat Oncol Biol Phys 2008, PMID 18572087, PMC full text in external/.../papers/biodose.xml): "5 male and 5 female donors, ages 20 to 53", "incubated for 6 (2 male and 3 female donors) or 24 (3 male and 2 female donors) hours". The labels in GEO/NASA follow exactly this plan (6 h: M,F,M,F,F; 24 h: M,M,M,F,F). The data do not.

## Method
1. Downloaded all 50 original Agilent Feature Extraction text files (`GSM225984`..`GSM226033`.txt.gz, GEO sample supplementary files) to `external/verification/x1_sex_second_check/raw152/`.
2. For every array: XIST probe (A_24_P500584) and 15 Y-gene probes (DDX3Y, ZFY, PRKY, RPS4Y1, TXLNGY, NLGN4Y, UTY, EIF1AY; probe list taken from NASA's table) read from `gProcessedSignal`; log2; number of Y probes flagged `gIsWellAboveBG`. Script `checks/osd152_raw.py`, output `checks/osd152_raw.out` and `checks/osd152_raw_calls.tsv`.
3. Also NASA's normalised table (`checks/osd152_processed.py`, `.out`) and GEO's series matrix.
4. Independent whole-array score from the 200 most sex-different probes (leave-one-out) as a third line (weak here because arrays are not independent of donor).
5. Controls and error rate: the same two-marker rule (sign of Y minus XIST on NASA's normalised tables, `checks/all_array_sex.py`, `all_array_summary.out`) gives 0 discordant arrays in 14 other NASA array studies with recorded sex (OSD-109, 111, 117, 135, 153, 155, 21, 25, 304, 370, 4, 61, 80, 87; 364 arrays) and 2 of 248 in OSD-455 (GSM3537626, GSM3537649; separate lead, not examined further). So the method itself does not create contradictions (error rate about 2 per 612 = 0.3 percent on those studies, and those 2 are not shown to be method errors). Within OSD-152 the two markers agree with each other in all 50 arrays (XIST high <-> Y probes low).

## Result
Raw XIST log2 signal is bimodal with an empty gap: 25 arrays 10.2 to 12.7; 25 arrays 0 to 6.4. Y probes well above background: 2 to 6 of 15 in the XIST-high group; 8 to 13 in the XIST-low group (no overlap). So 25 arrays are female-like and 25 male-like by both markers.

| recorded | female-like | male-like |
|---|---|---|
| Male (25) | 20 (contradiction) | 5 (consistent) |
| Female (25) | 5 (consistent) | 20 (contradiction) |

**Exact number of contradicting arrays: 40 of 50** (20 recorded Male but female-like, 20 recorded Female but male-like). Consistent: 10.

Contradicting arrays (recorded Male, female-like): GSM225984-225988, 225994-225998, 226009-226018. (recorded Female, male-like): GSM225989-225993, 225999-226003, 226004, 226005, 226026-226033.
Consistent: Male/male-like GSM226019-226023; Female/female-like GSM226006, 226007, 226008, 226024, 226025.

Borderline arrays (full per-array values in `checks/osd152_raw_calls.tsv`):
- **GSM226033** (recorded Female, 24 h 8 Gy, donor 5): XIST 6.39, Y 5.49, 11 of 13 Y probes well above background. In NASA's normalised table XIST 6.93 vs Y 6.80, gap Y minus XIST = -0.14: a rule "Y > XIST means male" calls it female and gives 39. It is male-like: XIST is 14 times below the weakest female-like array (10.17) and Y detection (11) is typical of male arrays (8 to 13). It counts as a contradiction. This single array is the whole difference between 40 and 39.
- **GSM226023** (recorded Male): XIST 5.79 (flagged detected), Y 4.72 (8 Y probes). Male-like, consistent with its label, but with a sign-of-gap rule on raw data (gap -1.07) it would be called female and counted as a contradiction (giving 41 with GSM226019 gap -0.46). With XIST/Y detection it is male.
- GSM226019 (recorded Male): XIST 4.73 not detected, Y 4.27 (8 probes): male, consistent.
So 39 and 41 both come from the sign-of-difference rule applied to arrays with intermediate XIST signal; 40 is what both markers agree on.

## Innocent explanations considered
- Recording error confined to the label of a few donors: no. Whole donor blocks flip: 6 h donors 1, 2, 3, 4 (labelled M, F, M, F) all have the opposite sex pattern.
- Platform lacking probes: no, XIST and 15 Y probes work (bimodal).
- Pooled samples/mixtures: not applicable (single donor per array); no array shows XIST high and Y high together.
- Array-order scrambling in the deposit (labels attached to the wrong array): partly yes. The p53-target (radiation response) score follows the labelled dose in donor blocks 6 h rep1, 3, 4 and 24 h rep3, 5 (Spearman 0.9 to 1.0) but not in 6 h rep5 (0.2), 24 h rep1 (-0.5), rep2 (0.4), rep4 (-0.1), 6 h rep2 (0.6) (`checks/osd152_dose_check.py/.out`). In 6 h rep5 (arrays 226004-226008) two arrays are male-like and three female-like, and in 24 h rep4 (226024-226028) two female-like and three male-like: a single donor cannot be both. Moreover the data give 13 female-like / 12 male-like arrays at 6 h and 12 / 13 at 24 h, but the paper's design needs 15 F + 10 M at 6 h and 10 F + 15 M at 24 h. Therefore this is not a simple relabelling of donors; the assignment of arrays to donors is also inconsistent.

## Verdict
**CONFIRMED** (the number is 40, array by array). Not a swap: no exchange between named samples restores consistency.

## Who appears to be wrong
The original deposit (GEO GSE8917, and the paper's donor table) - NASA reproduced it faithfully. Cause cannot be determined from public data.

## Correction to request
File: `OSD-152_metadata_OSD-152-ISA/s_OSD-152.txt`, field `Characteristics[Sex]` (and GSE8917 `Gender`). For the 40 arrays listed the recorded value is contradicted. NASA cannot know the correct values from public data: the depositing laboratory (Columbia University Center for High-Throughput Minimally-Invasive Radiation Biodosimetry) would need to say which donor each array came from. Meanwhile NASA could add a data-quality note to OSD-152 stating that the sex recorded for 40 of 50 arrays disagrees with XIST/Y-gene expression, and that donor assignment of arrays in some blocks (6 h replicate 5, 24 h replicate 4 and others) appears inconsistent.

## Five-minute check
Open `GLDS-152_array_normalized_expression_GLmicroarray.csv`, filter `SYMBOL` = XIST (probe A_24_P500584) and RPS4Y1 (A_23_P259314). Sort the 50 columns by XIST. The top 25 have XIST about 10 to 13 and RPS4Y1 about 5; the bottom 25 have XIST 2 to 7 and RPS4Y1 about 7. Compare with `Characteristics[Sex]` in the s_ file: 20 'Male' columns are in the XIST-high half and 20 'Female' columns in the XIST-low half.

## Confidence
High for 40 (raw files, two independent markers, clean gap). Medium-high for borderline discussion. What would raise it: donor records from the lab.

## Scripts and outputs
`checks/osd152_raw.py` (`osd152_raw.out`, `osd152_raw_calls.tsv`); `osd152_processed.py` (`.out`); `osd152_geo_matrix.py` (`.out`); `osd152_dose_check.py` (`.out`); `all_array_summary.py`; `dl152.sh`.
