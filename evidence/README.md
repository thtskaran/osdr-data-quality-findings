# Supplement to “Record and data-quality findings in the NASA Open Science Data Repository”

This archive holds the evidence behind every finding in the report: the per-claim evidence sheets, the analysis scripts
with their saved outputs, the result tables, and the files that build the report and its figures.

## How it is organised

- Folders beginning `v` (`v1_blood_labels` … `v8_crew_file_video_qpcr`) are the **first independent check** of each group of claims.
- Folders beginning `x` (`x1_sex_second_check` … `x4_fields_second_check`) are the **second independent check**, made without access
  to the first check's code or results.
- `lead_checks/` holds a third set of short checks of the most consequential findings, written separately again.
- `report_build/` holds the report's content file, the script that builds the PDF, and the script and data behind its three figures.

Inside each check folder:

- `claims/<id>.md` : one evidence sheet per claim: what NASA's record says, what the original deposit and paper say, the method with
  its controls, the result, the innocent explanations considered, the verdict, the correction, and a five-minute check.
- `summary.md` : the table of verdicts for that folder and anything new that was found.
- `checks/` : every script with its saved output (`.out`, `.csv`, `.tsv`, `.txt`).
- result tables at the top of the folder, for example `v1_blood_labels/proposed_relabelling.csv`,
  `v6_identifiers/osd665_corrected_columns.csv`, `v2_tissue_identity/all_flags.csv`, `v5_duplicates/duplicate_scan.csv`,
  `v3_sex_labels/sex_calls.csv`, `x2_tissue_second_check/de_consequences.csv`.

## Which files support which finding

| Finding | Studies | Title | Evidence files |
|---|---|---|---|
| A1 | OSD-217 | Six sample labels are crossed, so “flight versus ground” compares leaves with roots | v4_plant_root_leaf/claims/V4-A.md to V4-D.md; x3_samples_second_check/claims/X3-A.md; lead_checks/04_osd217_organs.*, 05_osd217_counts.* |
| A2 | OSD-152, OSD-157 | Donor sex, dose and donor grouping are mislabelled for 50 human blood arrays | v1_blood_labels/claims/V1-A.md to V1-E.md; v1_blood_labels/proposed_relabelling.csv; x1_sex_second_check/claims/X1-J.md |
| A3 | OSD-244 | Ten thymus samples contain little thymus, and they produce most of the flight effect in NASA's table | v2_tissue_identity/claims/V2-B.md; x2_tissue_second_check/claims/X2-F.md, X2-G.md; report_build/thymus_markers_OSD-244.csv |
| A4 | OSD-515 | Three flight thymus samples carry muscle and heart tissue and produce about 90% of the flight effect | v2_tissue_identity/claims/V2-E.md; x2_tissue_second_check/claims/X2-F.md, X2-H.md; report_build/thymus_markers_OSD-515.csv |
| A5 | OSD-576 | One “muscle” sample contains no muscle, and its presence changes every comparison in the study | v2_tissue_identity/claims/V2-A.md; x2_tissue_second_check/claims/X2-I.md |
| A6 | OSD-771 | The Age factor is wrong for 16 samples, so six of NASA's ten comparison groups mix young and old animals | v6_identifiers/claims/V6-D.md; x4_fields_second_check/claims/X4-D.md |
| A7 | OSD-418 | One sample was never processed: its column is a copy of another animal's data | x3_samples_second_check/claims/X3-D.md |
| A8 | OSD-569 | Recovery-period results of the crew blood study have their direction reversed | v8_crew_file_video_qpcr/claims/V8-A.md, V8-B.md; x4_fields_second_check/claims/X4-M.md |
| A9 | OSD-246 | A results table was computed on a different set of samples from the count table it is published with | x3_samples_second_check/claims/X3-G.md |
| A10 | OSD-719 | The run sheet assigns raw files to the wrong samples, so eight columns hold another sample's data | v3_sex_labels/claims/V3-A.md; x1_sex_second_check/claims/X1-A.md; lead_checks/06_osd719_columns.* |
| B1 | OSD-248 | Three lung samples are largely liver, fat or lymphoid tissue | v2_tissue_identity/claims/V2-C.md; x2_tissue_second_check/claims/X2-A.md |
| B2 | OSD-379 | Five liver samples carry skeletal muscle | v2_tissue_identity/claims/V2-D.md; x2_tissue_second_check/claims/X2-B.md |
| B3 | OSD-273, OSD-274, OSD-236 | Four samples from the tissue-preservation studies carry another organ | v2_tissue_identity/claims/V2-D.md; x2_tissue_second_check/claims/X2-B.md, X2-C.md |
| B4 | OSD-949 | One soleus sample is mostly fat | v2_tissue_identity/claims/V2-E.md |
| B5 | OSD-759 | The optic-nerve study contains a large and variable share of eye muscle | v2_tissue_identity/summary.md; x2_tissue_second_check/claims/X2-E.md |
| B6 | OSD-240, OSD-566 | Three samples contain RNA of both sexes | v3_sex_labels/claims/V3-C.md; x1_sex_second_check/claims/X1-F.md |
| C1 | OSD-665 | Tag numbers and body weights are attached to the wrong animals | v6_identifiers/claims/V6-A.md; v6_identifiers/osd665_corrected_columns.csv; lead_checks/03_osd665_shift.* |
| C2 | OSD-576, OSD-525, OSD-665 | Euthanasia dates three days off for one group in each of three studies | v6_identifiers/summary.md; x4_fields_second_check/claims/X4-A.md |
| C3 | OSD-667 | Age at euthanasia copied from the baseline group | v6_identifiers/summary.md; x4_fields_second_check/claims/X4-C.md |
| C4 | OSD-162 | Animal subject identifiers exchanged between flight and ground | v6_identifiers/summary.md; x4_fields_second_check/claims/X4-B.md |
| C5 | OSD-343 | A ground-control sample labelled Space Flight | v6_identifiers/claims/V6-B.md; x4_fields_second_check/claims/X4-F.md |
| C6 | OSD-478 | A mistyped tag number | v6_identifiers/claims/V6-B.md; x4_fields_second_check/claims/X4-F.md |
| C7 | OSD-416 | Four root samples labelled leaf | v4_plant_root_leaf/claims/NEW-1_OSD-416_root_samples_labelled_leaf.md; x3_samples_second_check/claims/X3-B.md |
| C8 | OSD-44 | A plant study's assay table lists the sample numbers of a nematode study | x3_samples_second_check/claims/X3-C.md |
| C9 | OSD-297 | A sounding-rocket experiment labelled as a parabolic flight | v7_metadata_values/claims/V7-B.md; x4_fields_second_check/claims/X4-H.md |
| C10 | OSD-428, OSD-434, OSD-436, OSD-450 | A placeholder where a gravity level belongs | v7_metadata_values/claims/V7-D.md |
| C11 | OSD-457, OSD-690 | Two records give the same mice two different substrains | v6_identifiers/claims/V6-C.md; x4_fields_second_check/claims/X4-E.md |
| C12 | OSD-26, OSD-193, OSD-195, OSD-542 | Dates and a mission assignment that cannot be right | v7_metadata_values/claims/V7-F.md; v7_metadata_values/date_problems.csv; x4_fields_second_check/claims/X4-G.md |
| C13 | OSD-970 | A column of sample names copied from the sister study, and a spreadsheet named .csv | v8_crew_file_video_qpcr/claims/V8-D.md; x4_fields_second_check/claims/X4-L.md |
| C14 | OSD-952 | Ten night-time video clips labelled Light | v8_crew_file_video_qpcr/claims/V8-C.md; x4_fields_second_check/claims/X4-N.md |
| C15 | OSD-539, OSD-516, OSD-160 | Recorded sex contradicted by the sex genes in three further studies | v3_sex_labels/claims/V3-A.md, V3-D.md; v3_sex_labels/sex_calls.csv; x1_sex_second_check/claims/X1-B.md, X1-C.md, X1-D.md |
| D1 | OSD-46, OSD-320 | One experiment entered as two studies | v5_duplicates/claims/V5-A.md; lead_checks/01_live_records.* |
| D2 | OSD-218, OSD-219 | A second experiment entered as two studies | v5_duplicates/duplicate_scan.csv; x3_samples_second_check/claims/X3-E.md |
| D3 | OSD-152, OSD-157, OSD-193, OSD-218, OSD-281, OSD-55 … | Identical samples in two studies with no cross-reference | v5_duplicates/claims/V5-B.md to V5-D.md; v5_duplicates/duplicate_scan.csv; x3_samples_second_check/claims/X3-F.md |
| E1 | OSD-190, OSD-92, OSD-758, OSD-759, OSD-1003, OSD-771 … | The web service returns less than the downloadable tables contain | v7_metadata_values/claims/V7-G.md; x4_fields_second_check/claims/X4-J.md, X4-I.md; x4_fields_second_check/summary.md |
| E2 | OSD-588, OSD-758, OSD-759, OSD-514, OSD-577 | Old processed tables sit beside the current ones under similar names | v7_metadata_values/summary.md; x3_samples_second_check/claims/X3-H.md |
| F1 | OSD-714, OSD-136, OSD-304 | Group names lose their punctuation, and sometimes their meaning | v7_metadata_values/claims/V7-A.md; v7_metadata_values/name_damage.csv; lead_checks/02_osd714_osd665.* |
| F2 | OSD-616, OSD-617, OSD-652, OSD-653 | Ground loading models recorded in the field that elsewhere holds real gravity levels | v7_metadata_values/claims/V7-C.md; v7_metadata_values/gravity_factor_values.csv |
| F3 | OSD-758, OSD-759 | Two-thirds gravity written two ways | v7_metadata_values/summary.md; x4_fields_second_check/claims/X4-K.md |
| F4 | OSD-92 | Two units in one dose column | v7_metadata_values/claims/V7-E.md; v7_metadata_values/unit_problems.csv; x4_fields_second_check/claims/X4-I.md |
| F5 | OSD-478, OSD-513, OSD-515, OSD-463, OSD-464, OSD-512 … | Leading zeros lost from animal tag numbers | v6_identifiers/claims/V6-B.md; v6_identifiers/identifier_conflicts.csv; lead_checks/03_osd665_shift.* |
| F6 | OSD-432 | A study with both sexes records no sex | v3_sex_labels/claims/V3-E.md; x1_sex_second_check/claims/X1-H.md |

## Running the scripts

The scripts are plain Python 3 (pandas, numpy, scipy; a few use statsmodels, scikit-learn, openpyxl or pydeseq2). They expect
NASA's files for a study under `<project>/data/OSD-<number>/`, exactly as downloaded from the study's file list, with the study's
metadata archive unpacked into a folder of the same name. In the scripts and outputs `<project>` stands for the working folder,
`<scratch>` for a temporary folder, and `scripts/pyrun.sh` for a small launcher that ran each script with a memory limit; any
script can be run directly with `python`.

The saved outputs are the ones the report's numbers were read from. Where a first-check figure was later corrected by the second
check, both are kept and the report uses the second (the report's section on withdrawn observations lists these cases).

## What is not included

- NASA's data files themselves, and files fetched from the original archives (they are public; each sheet names what was used).
- 2 intermediate tables larger than 5 MB: `v7_metadata_values/sign_check.csv`, `v7_metadata_values/checks/i1_out/all_combined.csv`. They can be regenerated by the scripts beside them.

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool; see the report's method section.

Repository: https://github.com/thtskaran/osdr-data-quality-findings
Point of contact: Karan Prasad, connect@obvix.io

---

**Note of 20 December 2026.** The supplement was also offered as one zip archive, `OSDR-findings-supplement.zip`. That archive has been removed: this folder, `evidence/`, holds the same files and is the browsable copy. We compared the two before removal: the zip held 1176 files and evidence/ holds 1176 files; every path in the zip is in evidence/ with identical content, and evidence/ holds no file that the zip does not. Nothing was lost by removing the zip. The first report's corrections are in [../CORRECTIONS.md](../CORRECTIONS.md). Nothing else in this folder has changed.
