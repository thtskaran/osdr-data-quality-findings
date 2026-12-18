# V7-A  OSD-714: "1/6G" becomes "1.6G" in NASA's processed tables

## Claim as given
One-sixth gravity appears as "1.6G" in NASA's processed sample table and in the group names of its differential-expression (DE) contrasts, while NASA's source metadata and run sheet say "1/6G". Cause said to be the processing software replacing "/" with "." when cleaning names.

## What I would see if it were false
The sample table (and the contrasts file) would carry "1/6G" unchanged; or the change would be in the metadata itself; or the processing code would contain no name-cleaning step.

## What NASA's record says today
Looked on 2026-12-18 (about 10:55-11:10 UTC). Local copies equal the live files byte-for-byte (cmp) for the two files I re-downloaded.
- Live file list `https://osdr.nasa.gov/osdr/data/osd/files/714`: SampleTable, contrasts, runsheet, DE table all `date_updated` 1756262692 (2025-08-27 02:44 UTC).
- Live metadata `https://osdr.nasa.gov/osdr/data/osd/meta/714` contains "1/6G with centrifugation" 12 times (6 samples x 2 places), never "1.6G".
- ISA study table `data/OSD-714/OSD-714_metadata_OSD-714-ISA/s_OSD-714.txt`, column `Factor Value[Altered Gravity]`: "1/6G with centrifugation" on 6 samples (MHU-4 and MHU-5, 3 each).
- Run sheet `GLDS-638_rna_seq_bulkRNASeq_v2_runsheet.csv`, column `Factor Value[Altered Gravity]`: "1/6G with centrifugation".
- Sample table `GLDS-638_rna_seq_SampleTable_GLbulkRNAseq.csv`, column `condition`, rows DRS284033-50: `Mouse.Habitat.Unit.4..MHU.4....Space.Flight...1.6G.with.centrifugation` (3) and `Mouse.Habitat.Unit.5..MHU.5....Space.Flight...1.6G.with.centrifugation` (3).
- Contrasts file `GLDS-638_rna_seq_contrasts_GLbulkRNAseq.csv`: the header row (the contrast name) says `... & 1/6G with centrifugation)`, but the two body rows (the group names used by the software) say `...1.6G.with.centrifugation`.
- **DE table `GLDS-638_rna_seq_differential_expression_GLbulkRNAseq.csv`: the column names (`Log2fc_(... & 1/6G with centrifugation)v(...)`, `Group.Mean_(...)`) keep "1/6G".** So the claim that the DE *contrast column names* show "1.6G" is NOT true for this study; only the SampleTable `condition` values and the cell values inside the contrasts file are mangled. I checked this for all 259 DE tables that have a contrasts file: in 259/259 the DE column-name groups equal the raw (un-mangled) groups of the contrasts file header (checks/a2_de_header_names.csv).

## What the original deposit and paper say
The deposit is OSDR itself (no GEO series). Paper 10.1038/s42003-023-04769-3 (PMID 37085700, "Lunar gravity prevents skeletal muscle atrophy but not myofiber type shift in mice"): the OSD-714 study description quotes "lunar gravity [1/6 g]". So the true level is 1/6 g = 0.167 g.

## Method
1. Located the code. Pipeline named in `GLDS-638_rna_seq_software_versions_GLbulkRNAseq.md`: NF_RCP 2.0.2 (R 4.4.2, DESeq2 1.46.0). Repository https://github.com/nasa/GeneLab_Data_Processing, file `RNAseq/Workflow_Documentation/NF_RCP/workflow_code/bin/dge_deseq2.Rmd`. I read (not ran) it at tag `NF_RCP_2.0.1` (commit 335518184cd9fa8a615ff03890bca72423d0112f) and at master head 8fbb45ed9ad8c0b267ba575d3ff15a45ee2b55e1 (2026-12-09); the two copies are identical (diff empty). A tag NF_RCP_2.0.2 is not published (404 on the tags API), so 2.0.2 itself could not be read; last commit touching the file is c16efb4e (2025-06-06), before the processing date of OSD-714 (2025-08-27), so master equals what was run, unless the pipeline container differs (not verifiable).
   - line 112-118: `group <- apply(study, 1, paste, collapse = " & ")` then `group <- sub("^BLOCKER_", "", make.names(paste0("BLOCKER_", group)))`  <- this is the step that changes the name. R's `make.names()` replaces every character that is not a letter, digit, "." or "_" with ".". "BLOCKER_" is a trick so a leading digit is not given an "X".
   - line 124-125: the same `make.names` is applied to the contrast names (`contrasts <- apply(..., make.names(paste0("BLOCKER_", ...)))`).
   - line 218: `sampleTable <- data.frame(condition=factor(group))` (mangled names become the DESeq2 factor levels). Lines 441-453: `results(dds, contrast = c("condition", contrasts[1,i], contrasts[2,i]))`, then column names built from `colnames(contrasts)` (= the raw "(A)v(B)" text), which is why DE columns stay raw.
   - lines 497-510 write `contrasts_*.csv` and `SampleTable_*.csv`.
   So "/" -> "." is correct but is one case of a general rule (every non-alphanumeric character -> "."), not a special treatment of "/".
2. Validation of my reading: I implemented `re.sub(r'[^\w.]','.',s)` in Python and applied it to every raw group name in every contrasts file; it reproduced the NASA processed name in 1514 of 1514 changed names (0 mismatches) (checks/i0_inventory.out). This is the positive control; across all 29,062 group entries in the contrast columns of all contrasts files the emulation matches 29,038; the 24 exceptions are all the amplicon (GLAmpSeq) contrasts of OSD-267, whose pipeline leaves raw names unchanged (checks/a5_unchanged_control.out). The amplicon pipeline therefore does not damage names.
3. Scan of all 265 contrasts files (244 studies with at least one changed name, 1585 distinct group names, 1514 changed): checks/a1_name_damage.py -> `name_damage.csv`. Characters replaced: space 1498, "&" 1286, "-" 582, parentheses 77, "~" 64, "/" 53, ";" 12, "," 11, "%" 7, "+" 3, "#" 2. No non-ASCII character occurs in any contrast name (0 of all headers), so Greek letters could not be tested; leading digits are protected by the BLOCKER_ trick (no "X" prefix seen in any group; checks/a4 found no X-prefixed sample IDs either).
4. Collision test: for each contrasts file, group raw names that map to the same processed name. Result: 0 collisions in 265 files (`name_collisions.csv` is header-only). So no two different groups are merged and no contrast is mislabelled by this mechanism in the files on disk.
5. Also compared SampleTable `condition` set with the contrasts-file processed set: equal in 190/190 RNA-seq tables; the 74 "different" are microarray tables whose SampleTable holds raw "(group)" strings (microarray pipeline does not mangle SampleTable; its contrasts file still does).

## Result (numbers)
- OSD-714: "1/6G" -> "1.6G" confirmed in SampleTable (6 samples) and in contrasts-file body (2 groups). Not in DE column names.
- Meaning-changing damage found (name_damage.csv, column `changed`):
  - OSD-714: `1/6G` -> `1.6G` (reads as 1.6 g, a 9.6-fold error), 2 groups, 6 samples. The only gravity level damaged this way.
  - OSD-136: `50,000 pascal` -> `50.000.pascal`, `97,000 pascal` -> `97.000.pascal`, `50,000 pascal + O2 to 21,000 pascal` -> `50.000.pascal...O2.to.21.000.pascal` (a comma thousands separator becomes a dot: reads as 50 pascal; microarray study, contrasts file only).
  - OSD-304: genotype `Parp1-/-` -> `Parp1......` (genotype symbol lost; the wild type group stays distinct).
  - "~25 day", "~30 day", "~365 day" (approximate duration) -> "....25.day": the tilde is lost (OSD-243-248, 253, 254, 379, 49).
  - OSD-418: `40% of normal loading (PWB40)` -> `40..of.normal.loading..PWB40.`; OSD-318, OSD-516 "%" lost.
  - OSD-783/784: `6-day dry immersion + NMES` -> `6.day.dry.immersion...NMES` ("+" lost but the group stays distinct from `6-day dry immersion`).
  - Cosmetic only: all spaces, "&", parentheses, "-", "/" in strain names (C57BL/6J -> C57BL.6J, 9+ studies).
- Collisions / merged groups / mislabelled contrasts: none in any of 265 contrasts files.

## Innocent explanations considered
The change is deliberate: DESeq2 design formulas require syntactic names; the "BLOCKER_" device shows the developers considered leading digits. The DE table was deliberately given raw names for readability. Not a bug in the strict sense; the harm is semantic (OSD-714) and to parsers.

## Verdict
CONFIRMED IN PART. Confirmed: "1/6G" is changed to "1.6G" in the SampleTable and in the group rows of the contrasts file, and the cause is `make.names()` at dge_deseq2.Rmd lines 118 and 125 (applies to all non-alphanumeric characters). Not confirmed: that DE contrast group names show "1.6G" (they keep "1/6G"). Not found: any collision or mislabelled contrast.

## Who appears to be wrong
NASA's processing (GeneLab NF_RCP pipeline) - by design, but it should not be the only record of the level. The metadata and run sheet are right.

## Practical consequence
Anyone parsing the gravity level out of the SampleTable `condition` or the contrasts-file rows (not the DE column names) would read 1.6 g for lunar gravity in OSD-714; the same applies to OSD-136 pressure values read as 50 and 97 pascal.

## Correction to request
- Record: OSD-714 `GLDS-638_rna_seq_SampleTable_GLbulkRNAseq.csv` and `GLDS-638_rna_seq_contrasts_GLbulkRNAseq.csv`. Current: `...1.6G.with.centrifugation`. Smallest correct fix: keep the mangled name as the technical key but add a column with the original label (the raw group text), e.g. `condition_original = "... & 1/6G with centrifugation"`. Alternative: replace "/" by "_" or "over" only in names that go through make.names, e.g. `gsub("/", "_over_", ...)` before `make.names`, giving `1_over_6G`. Document the rule in the pipeline README.
- Pipeline: dge_deseq2.Rmd line 118/125 plus writing a lookup table `group_name_map.csv` (raw -> processed). Evidence: this sheet.

## Five-minute check
Open `GLDS-638_rna_seq_SampleTable_GLbulkRNAseq.csv` in a spreadsheet: rows 5-7 and 8-10 of column `condition` read "1.6G". Open the runsheet or `s_OSD-714.txt`: "1/6G". Open the contrasts file: header text "1/6G", body row 2 "1.6G". Search the DE file header: "1/6G".

## Confidence
High for OSD-714 and for the code location. Medium for the tag: version 2.0.2 itself is not published, I inferred from 2.0.1 and master. To raise: obtain the 2.0.2 container's copy of the script.

## Scripts and outputs
checks/a1_name_damage.py (+.out), name_damage.csv, name_collisions.csv, checks/a2_de_header_names.py/.csv/.out, checks/a3_sampletable_vs_contrasts.py/.out, checks/a4_sample_id_damage.py/.out, checks/i0_inventory.py (make.names control); code copies in external/verification/v7_metadata_values/dge_deseq2_*.Rmd; live copies in external/verification/v7_metadata_values/live/.
