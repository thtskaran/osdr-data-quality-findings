# V6-A  OSD-665 (right EDL muscle, RR-23): RFID and body-weight columns shifted against the other ten RR-23 tissue studies

## Claim as given
In OSD-665 the tag-number and body-weight columns are shifted by one animal relative to the other ten tissue studies of the mission (OSD-463, 464, 506, 512, 513, 515, 525, 576, 666, 770) for 26 of 27 animals, while sex, strain and group agree. The expression data are said to show that the sample names are right and the shifted columns wrong.

## What I would see if it were false
Tag and weight per animal identical in all eleven sample tables (after allowing for leading-zero loss); or a difference with no pattern; or the expression profile of each OSD-665 sample matching the animal implied by the tag/weight rather than the one implied by the sample name.

## What NASA's record says today
- Local copy (downloaded 17 Dec 2026) vs live service, fetched 18 Dec 2026 10:57-11:03 UTC from `https://osdr.nasa.gov/geode-py/ws/studies/OSD-<n>/download?source=datamanager&file=OSD-<n>_metadata_..._ISA.zip` (file list `https://osdr.nasa.gov/osdr/data/osd/files/<n>`). The ISA `s_` sample tables of all eleven studies are byte-identical between the local copy and the live service (`cmp`). Date_updated of the OSD-665 ISA zip is 1771483960.827 (2026-02-19 UTC); the other ISA zips are dated 1771395113 to 1771487976 (Feb 2026). Nothing has been corrected. Saved under `external/verification/v6_identifiers/live/OSD-<n>/`, log `live/fetch_log.txt`.
- OSD-665 `s_OSD-665.txt` has 30 rows for 27 animals (technical replicates: F1 x2, GC1 x2, V1 x2). Columns `Comment[RFID (last 4 digit)]`, `Parameter Value[Body Weight upon Euthanasia]`, `Comment[ALSDA Subject ID]` and `Comment[Euthanasia Date]` are the ones affected.

## What the original deposit and paper say
There is no paper for OSD-665. Study description: 20 flight, 20 habitat ground control and 20 vivarium mice euthanised 14, 17 and 20 Jan 2021 respectively; 9/9/9 processed. The mission-level tag and weight values are the ones printed in the ten other studies (all ten agree with each other for all 27 animals, see below).

## Method
1. `checks/a1_load_rr23.py`, `checks/a2_osd665_shift.py`: parse the eleven `s_` tables; build a consensus per animal (Source Name `RR-23_F1` ... `RR-23_V9`) from the ten other studies; compare OSD-665 row by row (tag compared after stripping leading zeros; weight numerically). Output `checks/a2_osd665_shift.out`, `a2_consensus_rr23.csv`, `a2_osd665_rowwise.csv`.
2. Which side is right: `checks/a3_expr_identity.py`, `a4_edl_identity_tests.py`. VST tables of the 11 tissues (27 animals each). Within-group centring, gene z-scoring, S[i,j] = mean over shared expressed genes of z_i,g * z_j,g between OSD-665 sample i and sample j of another tissue (an animal-identity score: only shared animal-level variation produces positive diagonal values). Statistic = mean over 27 samples of S[i, label(i)] under three labelings: (H_names) sample name, (H_tags) the animal whose consensus tag matches the tag printed on that OSD-665 row, (H_lag1) one animal earlier. Null = 20,000 random within-group permutations.
   Positive controls: the same statistic for TA (OSD-576), quadriceps (OSD-666) and soleus (OSD-770) against the other muscles (these have no known problem). Negative control: non-muscle tissues (weak shared signal expected).
3. Weight evidence: `checks/a5_weight_signal.py`. A weight signature (gene-wise correlation with within-group-centred body weight, consensus weights) is derived in a muscle that is not EDL and scored in EDL.
4. Processed-table use: inspected runsheet, SampleTable, contrasts of GLDS-604 (the OSD-665 processed data).

## Result
**The shift (exact description).** `checks/a2_osd665_shift.out`:
- Sex, strain, group (Factor Value[Spaceflight]) agree in 30/30 rows. Age, organism likewise.
- Tag and weight agree with the consensus in only 3 of 30 rows (F1 techrep1, F1 techrep2, GC1 techrep2). 27 rows disagree. At animal level: 26 of 27 animals have at least one wrong row (so the claim "26 of 27" holds), 25 animals are wrong in every row, F1 is right in both rows, GC1 is half right.
- It is not a shift "by one animal". The column behaves as a single list that has been laid down one row too many at three places and runs off the end. In file order the OSD-665 value in row r equals the consensus value of animal index (F1..F9, GC1..GC9, V1..V9 = 0..26): 0,0,0,1,2,3,4,5,6,7 | 8,9,9,9,10,11,12,13,14,15 | 16,17,18,18,18,19,20,21,22,23. Reading: the first animal of each group (F1, GC1, V1) has its value repeated three times (the two technical-replicate rows plus the next animal's row), and every later value is pushed down. Consequently F2..F9 carry the value of the previous animal (lag 1), GC3..GC9 lag 2, V4..V9 lag 3; GC1 techrep1 carries F9's value; V1 techrep1/2 carry GC8's and GC9's values; V2..V4 all carry V1's. It does not wrap around, it crosses group boundaries, and the three last values of the animal list (V7 3205 / 34.8 g, V8 4C29 / 43.0 g, V9 6438 / 33.8 g) do not appear anywhere in OSD-665. Row table: `checks/a2_osd665_rowwise.csv`, proposed fix per row: `osd665_corrected_columns.csv`.
- Also affected: `Comment[ALSDA Subject ID]` and `Comment[Euthanasia Date]` in 3 rows (GC1 techrep1 carries 741 / 14-Jan-2021 instead of 766 / 17-Jan-2021; V1 techrep1 and techrep2 carry 766 / 17-Jan instead of 767 / 20-Jan). Same displacement.
- The other ten studies: for every one of the 27 animals the tag (after zero-padding to 4 characters) and the weight take exactly one value across all studies in which the animal appears (a2_consensus_rr23.csv: ntag = nwt = 1 for all 27).

**Which side is right.** `checks/a4_edl_identity_tests.out`:
- OSD-665 samples labelled by sample name vs TA+Quad+SLS: mean S = 0.147; null -0.0001 +- 0.018; p = 5e-5 (20,000 permutations, none exceeded). Positive controls (no suspected problem): TA 0.099, Quad 0.132, SLS 0.084, all p <= 1e-4. So OSD-665 behaves as well as any of the other muscles, i.e. its sample names identify the same animals as in the other studies.
- Labelling by the tag printed in OSD-665: mean S = -0.016 (chance). Labelling lag-1: 0.017. In the 26 rows where tag-implied and name-implied animal differ, the name labelling scores higher in 24 (92%), mean difference 0.170, Wilcoxon p = 2e-7.
- Argmax identification of each EDL sample within its group among the other three muscles: 74% correct (chance 11%).
- Weight (`a5_weight_signal.out`): a signature learnt in TA predicts the consensus weight of EDL animals r = +0.49 (permutation p = 0.004) and the weight listed in OSD-665 r = -0.08. Signatures from the other tissues are weaker (quadriceps +0.32, p 0.055; others n.s.). Supportive only; weight is a weak transcriptional signal in 27 animals.
- Method error rate: using the diagonal criterion, argmax identification within group is 48-74% across the four muscles, so single-animal calls are not reliable, but the pooled test over 27 animals is.

**Processed tables.** OSD-665 `GLDS-604_*` runsheet, SampleTable, contrasts, normalised/VST counts and DE tables contain only sample names, Source Name, group; no tag or weight. The shifted columns are therefore not used in any NASA-processed table. No publication is attached to OSD-665; I cannot exclude that an outside user of the ISA table used the weights.

## Innocent explanations considered
- Different animals in OSD-665 (e.g. other cohort): same Source Names, same group sizes, expression matches the same-named animals in the other muscles. Rejected.
- Intended techrep handling: the three replicate rows explain how the displacement arose but not the values: the replicate rows of F1 are identical in the other studies (4664 / 35.9) and F2's row would not be expected to carry F1's tag. Rejected as a justification.
- Leading zeros (0162 vs 162, 0777 vs 777): formatting only, not the cause here.

## Verdict
CONFIRMED (with a correction of the description): tag, body weight (and for 3 rows ALSDA ID and euthanasia date) are mis-aligned with sample names in OSD-665 for 25 animals entirely and 2 partly; the lag is 1 to 3 rows, not a uniform single-animal shift. The sample names are the correct side. Confidence on direction: high for names being right (pooled test p < 1e-4 plus ten agreeing tables); medium that the other ten tables' tag-to-animal assignment is itself correct (no independent animal-level source of tag numbers was available; they are mutually consistent).

## Who appears to be wrong
NASA's metadata record for OSD-665 (curation: a pasted column of 24 values, one value duplicated into replicate rows, over 30 rows). Not the laboratory, not the processing.

## Correction to request
File `OSD-665_metadata_OSD-665-ISA/s_OSD-665.txt`, columns `Comment[RFID (last 4 digit)]`, `Parameter Value[Body Weight upon Euthanasia]` (and `Comment[ALSDA Subject ID]`, `Comment[Euthanasia Date]` for the 3 rows named above): replace the values by the values of the same Source Name in the other ten RR-23 studies. Complete per-row proposal: `osd665_corrected_columns.csv` (27 RFID changes, 27 weight changes, 3 ALSDA, 3 date changes among 30 rows; 26 of 27 animals touched). Also write RFIDs as four characters ('0162' not '162') as in OSD-583/others.

## Five-minute check
Open `s_OSD-665.txt` and `s_OSD-666.txt` in a spreadsheet; add a column with the Source Name; sort both by Source Name; compare the RFID and weight columns. Row `RR-23_F2`: 665 says 4664 / 35.9 g, 666 says 4A2E / 33.5 g. Note 4664/35.9 appears on three consecutive rows in 665 and V7-V9's values (3205, 4C29, 6438) are absent.

## Confidence
High for the discrepancy and for names being right; medium for the exact corrected values (rest on consensus of ten tables). Would raise: the original ALSDA animal sheet for RR-23 (tag, weight per animal) from NASA.

## Scripts and outputs
`checks/a1_load_rr23.py`, `a2_osd665_shift.py/.out`, `a3_expr_identity.py/.out` (exploratory; its non-demeaned second half is invalid and should be ignored), `a4_edl_identity_tests.py/.out`, `a5_weight_signal.py/.out`, `a6_osd665_corrected.py/.out`, `osd665_corrected_columns.csv`, `fetch_isa.sh`; live copies in `external/verification/v6_identifiers/live/`.
