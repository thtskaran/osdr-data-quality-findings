# X3-E  OSD-218 and OSD-219 are one experiment entered twice

## Claim as given
OSD-218 and OSD-219 are one experiment entered twice (same title, description, original deposit and sample names, 32 raw files of the same name and size). Show identity or difference at the level of the data, by downloading what is needed.

## What I would see if it were false
Different files behind the same names (different bytes), different sample sets, or differing metadata that shows two separate experiments.

## What NASA's record says today
- Live `https://osdr.nasa.gov/osdr/data/osd/files/218` and `/files/219`, read 2026-12-18 ~13:11 UTC (`external/.../live/files218.json`, `files219.json`). OSD-218: 108 non-processed files + 544 GeneLab-processed (ISA zip date_updated 2026-08-20, "OSD-218_metadata_OSD-218-ISA.zip"); OSD-219: 32 raw tarballs + `GLDS-219_metadata_GSE95373-ISA.zip` (2020-10-28). Both released 24-Feb-2018, same title ("Plant development on ISS differs from the development on the ground and is influenced by the genetic background"), same description, same GEO accession GSE95373 (`Comment[Data Source Accession]`), same 32 sample names (GSM2509415-GSM2509446, source names; BioSamples SAMN06465142-SAMN06465276).
- Same-name raw files: `GLDS-218_rna-seq_SAMN06465142.tar.gz` ... 32 files; the same 32 names exist as `GLDS-219_rna-seq_SAMN06465142.tar.gz` ...; sizes equal for 32/32 (e.g. SAMN06465142 2,069,114,730 bytes in both). Creation date: OSD-219 files 2020-10-27; OSD-218 files re-created 2022-03-10 (1646895868).
- OSD-218 has been processed by GeneLab (RNA-seq pipeline, 544 files) and carries a richer ISA; OSD-219 has no processed data.
- Metadata comparison (`checks/e2_218_219_metadata.out`): Title, Description, Release date, GEO accession, assay platform: same. Different: Study Identifier, submission date, factor order, person list (219: Ferl only; 218: Ferl, Zupanska, Paul), sample table columns (219: 37 columns, 218: 55).

## What the original deposit and paper say
GEO GSE95373 (32 samples GSM2509415-446, 8 conditions x 4 reps: Col-0/WS, 4 d/8 d, flight/ground, PRJNA376779). One deposit; NASA created two OSD numbers for it. No paper is attached to either record.

## Method
Range-download three 3 MB windows (start, middle, end) from each of three same-named tarballs in both studies (SAMN06465142, SAMN06465174, SAMN06465276; file sizes 2.07, 1.54, 1.81 GB), md5 each window (`external/.../x219/dl.log`); compare sizes of all 32 pairs from the manifest (`checks/e2...`); compare ISA investigation and sample tables.
Control: windows of different files differ by md5 (the 9 windows have 9 different md5).

## Result
- 9 of 9 windows byte-identical (e.g. SAMN06465142 head 5e341aa4007cf2520c09efd612bb45d6, mid 1fd5d94761b9c5b191cae269d694d689, tail 586703530661000b06785c7e1b0ddbe2 in both studies), together with equal total size for 32 of 32 files. Not a full-file md5 (would need ~65 GB); identical start, middle and end plus identical size make a difference very unlikely but not strictly excluded.
- Sample names identical (32/32), same BioSamples.

## Innocent explanations considered
- Deliberate versioning (219 = original submission, 218 = curated version with processing): plausible and possibly the history (219 created 2020, 218 re-created with processing 2022), but nothing in either record says so, and both remain live and listed as separate studies of the same experiment, which double counts 32 samples.
- Two different sub-analyses of the same plants: no, same GEO series.

## Verdict
CONFIRMED (same experiment under two accession numbers, data identical at the levels tested). The "duplicate" is not an error of content but of cataloguing: no cross-reference or deprecation marker.

## Who appears to be wrong
NASA's cataloguing (two OSD entries for one deposit, undeclared). Depositor not involved.

## Correction to request
Mark one record as superseded by the other (or merge OSD-219 into OSD-218), add a cross-reference in each record's description, and exclude the duplicate from counts and cross-study analyses.

## Five-minute check
1. Open both study pages: same title, same GEO accession GSE95373.
2. Compare the file lists: 32 raw tarballs with identical names and byte sizes.
3. Optional: `curl -r 0-2999999` the same tarball from both studies and `md5sum` both.

## Confidence
High (identity of 9 windows + 32 sizes). Raise: full md5 of one tarball per study.

## Scripts and outputs
`checks/e2_218_219_metadata.py/.out`; `external/verification/x3_samples_second_check/x219/dl.sh, dl.log`.
