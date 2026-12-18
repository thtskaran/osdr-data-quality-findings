# X3-H  OSD-588, 758, 759, 514, 577: older processed tables beside the current ones

## Claim as given
In OSD-588, OSD-758, OSD-759, OSD-514 and OSD-577, older versions of NASA's processed sample tables and differential-expression tables sit beside the current ones under similar file names, with different group names (and in one case missing columns), so that a user or a script can pick up the wrong one.

## What I would see if it were false
Only one generation of processed tables per study; or older files clearly marked/hidden (visible = false, subdirectory "archive", or named "deprecated").

## What NASA's record says today
Live listings read 2026-12-18 ~13:12 UTC (`external/.../live/files588.json`, `files758.json`, `files759.json`, `files514.json`, `files577.json`) and manifest of 17 Dec: all legacy files still listed, `visible: true`, empty `subdirectory`, same `category` ("GeneLab Processed RNA-Seq Files") as the current ones. Naming: legacy `GLDS-583_rna-seq_SampleTable.csv` (hyphen "rna-seq", no suffix); current `GLDS-583_rna_seq_SampleTable_GLbulkRNAseq.csv` (underscore, `_GLbulkRNAseq`). Dates: legacy 2022-2024 (588: 2024-01-03; 758/759: 2024-11-07; 514: counts 2022-09-09 but SampleTable/DE/contrasts 2025-08-15; 577: 2023-01-20); current 2025-2026 (588: 2026-06-03; 758: 2025-11-06; 759: 2025-10-31; 514: 2025-08-15; 577: 2026-06-17). Note the files carry GLDS numbers different from the OSD number (OSD-588 = GLDS-583, 758 = 664, 759 = 665, 577 = 571).
- Listing counts of legacy-named table files still present: 588: 5, 758: 5, 759: 5, 514: 5, 577: 14.
- **The ISA assay tables cite both generations side by side**, without distinction: in all five studies the derived-data columns of the RNA-seq assay table name the legacy tables (e.g. `GLDS-664_rna-seq_SampleTable.csv`, `..._differential_expression.csv`; OSD-577: `..._miR_`, `..._NOmiR_` ones) and the current `..._GLbulkRNAseq.csv` ones in the same cells (grep of the ISA zips, local copy; `checks/h2_isa_refs.out`). For OSD-758/759 the legacy names come first in the listing.

## What the original deposit and paper say
Not applicable (internal NASA processing products).

## Method
For each study compare legacy and current SampleTable, Normalized_Counts header, DE header and contrasts: sample sets, group names, number of columns, column prefix classes (`checks/h1_old_vs_new.py`); read ISA assay tables for referenced file names; list live files.

## Result (`checks/h1_old_vs_new.out`)
| study | legacy group names | current group names | other differences |
|---|---|---|---|
| OSD-588 | G0.hop.tum, G0.yw, G0_Lb_infected_G1 ... (16 groups) | "Ground.Control...y.w...Adult...uninfected" ... (16) | same 64 samples but 8 sample IDs spelled differently (e.g. `Uninfected_G1_hopTum_A1` vs `Uninfected_G1_A1`); DE tables 1,066 columns both, but 1,000 column names differ (contrast labels) |
| OSD-758 | FLT_0.33G, FLT_0.67G, FLT_0G, FLT_1G, HGC | Ground Control & 1G on Earth; Space Flight & 0.33G / 0.66G / 1G by centrifugation / uG | same 35 samples; 90 of 135 DE columns renamed. Note "0.67G" (legacy) vs "0.66G" (current) |
| OSD-759 | same as 758 | same as 758 | same |
| OSD-514 | AGC...F, s_1g...F, ug...F (6 groups) | female...Ground Control...1G etc. | **sample IDs all differ** (legacy `ug_F1_CRRA190004230-1a_HV3NWDSXX_L2` vs current `Earth_M1`...): 24 of 24; the legacy DE table has 136 columns and no `Stat_` columns (current 166 columns: 30 Stat_ columns added); this is the "missing columns" case |
| OSD-577 | split in three sub-analyses: NOmiR (29 samples; groups D_0.0Gy_NOantag...), NOmiR_DEV_v_MAT (29; DEV/MAT), miR (8 samples; miR_2392_control/mimic) | one table of 37 samples, 8 groups (e.g. "sham irradiated & No treatment & Angiogenesis Model") | legacy tables cover 29 or 8 of the 37 samples; the DE table with all contrasts is 287 columns vs 51/171/30 |
In every study the legacy and current tables have no group name in common (0 shared contrast names), so a script that selects columns by the old/abbreviated group names fails on the new table and vice versa; a script that picks "the file ending in SampleTable.csv" gets either, depending on the sort.

## Innocent explanations considered
- The legacy files are an intentional archive of prior processing versions (NASA's OSDR files are versioned; legacy versions kept): plausible and probably the intent; the live API does not say so (no `visible=false`, no folder, no "deprecated" tag), and the ISA tables (758/759) still cite the legacy names, so an outside user cannot tell which is authoritative.
- The legacy group names are the authors' own groups, the current ones NASA's factor-derived groups: yes, this explains the difference but not the coexistence without labelling.

## Verdict
CONFIRMED (all five studies; for OSD-514 the legacy DE lacks the Stat_ columns, for OSD-577 the legacy tables omit 8 or 29 of the 37 samples, for 588 and 514 sample IDs differ). Classified as a data-management hazard, not a data error.

## Who appears to be wrong
NASA's file management (legacy and current files not distinguished; ISA of 758/759 still pointing to legacy names). No wrong values in either generation were tested here.

## Correction to request
Move legacy files to a clearly named archive subfolder (or set visible=false) or add a version tag to their names; update the ISA assay tables of all five to cite only the current files; add a README note listing the version map. For 514 mention that legacy tables lack Stat columns.

## Five-minute check
Open the file lists of OSD-758 (`https://osdr.nasa.gov/bio/repo/data/studies/OSD-758`): find `GLDS-664_rna-seq_SampleTable.csv` and `GLDS-664_rna_seq_SampleTable_GLbulkRNAseq.csv`; open both: groups "FLT_0.33G, ..., HGC" versus "Ground.Control...1G.on.Earth, ...".

## Confidence
High on existence and on differences; the claim "a script can pick the wrong one" is a risk statement, not tested on users.

## Scripts and outputs
`checks/h1_old_vs_new.py/.out`, `checks/l1_live_checks.py/.out`.
