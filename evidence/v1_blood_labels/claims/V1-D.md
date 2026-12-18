# V1-D  OSD-152 is a subset of OSD-157 (same arrays): the two are not independent

## Claim as given
OSD-152 is a subset of OSD-157 (the same arrays), so the two are not independent studies.

## What I would see if it were false
Different GEO series with different raw files; processed values not identical; different donors.

## What NASA's record says today
OSD-152: 50 arrays (GSM225984-GSM226033), source accession E-GEOD-8917 (GSE8917). OSD-157: 75 arrays, E-GEOD-44201 (GSE44201): 50 on G4112A (GSM1080589-613, GSM1080624-648) and 25 on G4112F (48 h). Live state identical to local (V1-A).

## What the original deposit and paper say
- GEO sample records of GSE44201 for the 50 six/24 h arrays state `!Sample_relation = Reanalysis of: GSM2259xx/GSM2260xx` (checks/geo_GSE44201_sample_records.tsv, 50 of 50) and the raw file names are `GSM1080589_GSM225985.txt.gz` etc.
- Paper 2 (Paul et al. 2013, PMC4068286): 48 h data newly measured on five donors; "data from different independent donors assayed at 6 and 24 h ... obtained previously" (ref. 8 = the 2008 paper) were re-imported.

## Method
(i) Compared every OSD-152 normalised column with every OSD-157 G4112A column on 41k unique-probe features (script 03): best match Pearson r and uniqueness; (ii) compared labels via the ISA tables (script 25); (iii) downloaded three raw file pairs from both series and diffed the decompressed text (checks/19).

## Result
- 50/50 OSD-152 arrays have a partner in OSD-157 with 1 - r <= 2.2e-16 (second-best partner 0.02 to 0.11 away), one-to-one (50 distinct partners); dose and time labels of partners are equal 50/50; sex, age, dose, time ISA values equal 50/50 (script 25).
- Raw files: GSM225985 vs GSM1080589_GSM225985, GSM226009 vs GSM1080624_GSM226009, GSM226025 vs GSM1080641_GSM226025: 0 differing lines in the decompressed text (the compressed files differ by 11 bytes, the file name stored in the gzip header); md5 of the FEATURES block identical.
- The other 25 OSD-157 arrays (48 h, GSM1080614-623, GSM1080649-663) have no counterpart in OSD-152.
- Consequence: any use of both (meta-analysis, training and testing a classifier, "replication") double-counts 10 donors / 50 arrays; and each label error in OSD-152 is present twice. NASA's two sets of derived tables (normalised expression, differential expression) are therefore redundant for these 50 arrays. Because of V1-A/B, OSD-157 inherits the errors in these 50 arrays.

## Innocent explanations considered
Intended reuse by the depositing laboratory (they say so in GEO and the paper) - this is a documented reanalysis and the claim "not independent" holds regardless; it is not an error by itself unless a user assumes independence. Coincidence of values: impossible (r = 1).

## Verdict
CONFIRMED (strict subset: 50 of 50 OSD-152 arrays are in OSD-157; OSD-157 has 25 more).

## Who appears to be wrong
Nobody for the duplication (declared in GEO as "Reanalysis of"). NASA's OSD-157 and OSD-152 pages do not say so: that is a missing cross-reference.

## Correction to request
Add a cross-reference/related-dataset note to OSD-152 and OSD-157 (`Study ... Comment`/description) stating that OSD-157's G4112A arrays are reanalyses of OSD-152's arrays (GSM1080589-613 and 624-648 = GSM225984-226033 per GEO relations; mapping table: checks/03_152_vs_157_array_identity.csv, checks/25_osd152_157_array_map_with_labels.csv).

## Five-minute check
Open GSE44201 on GEO, sample GSM1080589: field "Relation: Reanalysis of: GSM225985"; open GSE44201_RAW file list: names `GSM1080589_GSM225985.txt.gz`. Compare the first rows of the two NASA normalised CSVs for any pair.

## Confidence
High.

## Scripts and outputs
checks/03_nasa_152_vs_157_identity.py/.out/.csv, 19_raw_identity_8917_vs_44201.txt, 25_osd152_157_label_equality.py/.out, geo_GSE44201_sample_records.tsv, external/verification/v1_blood_labels/geo/GSE44201_filelist.txt.
