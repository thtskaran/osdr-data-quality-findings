# X4-J. Column headings with a space before the bracket: missing from the web service

## Claim as given
In OSD-20, 36, 46, 55, 56, 107, 124, 127, 140, 157, 159, 190 a sample-table heading is written `Characteristics [organism]` (space before bracket); that field is missing from NASA's web service output though present in the downloadable table, e.g. the organism of all 18 samples of OSD-190. Test all twelve on the live service.

## What I would see if it were false
The spaced characteristics present in the live JSON, or absent from the downloadable table.

## What NASA's record says today
Live look 2026-12-18 ~13:15 UTC: `https://osdr.nasa.gov/osdr/data/osd/meta/<n>` for all 12 and the viz API `https://visualization.osdr.nasa.gov/biodata/api/v2/dataset/OSD-<n>/?format=json`; downloadable tables from the local copy and live ISA zips (identical for the studies refetched). Script `checks/j_live.py` compares each local `Characteristics ...` column with the live `characteristicCategories` and sample values (`j_live.out`):
| OSD | spaced Characteristics column(s) in the table | present in live meta JSON? |
|---|---|---|
| 20 | strain (16 values) | no |
| 36 | BioSourceType (21) | no |
| 46 | age (44) | no |
| 55 | cell type (24) | no |
| 56 | cell type (10) | no |
| 107 | age, organism part, strain (16 each) | no (3 columns) |
| 124 | cell type, passage (6) | no |
| 127 | cell type, developmental stage (6) | no |
| 140 | individual identifier (36) | no |
| 157 | Material Type (75) | no |
| 159 | organism part, sex, strain (48 each) | no (3 columns) |
| 190 | culture, organism (18 each) | no; live meta lists zero characteristics |
In each case the non-spaced `Characteristics[...]` columns of the same table are present in the live JSON (e.g. OSD-20 organism 16/16).
Viz API (`j_viz.out`): for 190 `organism` = "" (empty) and no material; for the other eleven `organism` is filled because it comes from a non-spaced column; 157, 56, 124, 127 etc show empty `material type`.

## What the original deposit says
Probably these tables come from an ArrayExpress/GEO import with its own header style (not verified) (`Comment [Sample_title]` etc.).

## Method
Header regex over all 650 local studies (`checks/j_scan_all.py`): 14 studies have a spaced `Characteristics [..]` heading in the sample table: the 12 plus OSD-39 and OSD-94. Those two have the headings in double quotes (`"Characteristics [organism part]"`) and are not affected in the live JSON (live categories include organism, BioSourceProvider; for 94 the parse is garbled, e.g. a category named `dose,http://www.ebi.ac.uk/efo/EFO_0000428,EFO`): NEW, not in claim list.

## Result
12 of 12 confirmed. Missing fields: 20 (1), 36 (1), 46 (1), 55 (1), 56 (1), 107 (3), 124 (2), 127 (2), 140 (1), 157 (1), 159 (3), 190 (2 = all characteristics). Only OSD-190 loses its organism both in meta JSON and viz API.

## Innocent explanations considered
The viewer may take organism from another field: the viz API 'organism' is blank for 190, and the catalogue field for 190 is empty. Not the case.

## Verdict
CONFIRMED (all twelve; for eleven of them organism survives via another column, for OSD-190 not).

## Who appears to be wrong
NASA's ISA-to-JSON conversion (a header parser that requires `Characteristics[` without space) and the curation that left the spaced headings. A fix in either place works.

## Correction to request
Rename the headings in the 12 tables (`Characteristics [x]` -> `Characteristics[x]`, also `Comment [x]` -> `Comment[x]`), or make the converter tolerant of whitespace; regenerate the JSON; check OSD-39 and 94 category names.

## Five-minute check
Open `https://osdr.nasa.gov/osdr/data/osd/meta/190`: no sample has any characteristic. Open the downloadable `s_OSD-190.txt`: column `Characteristics [organism]` is filled for 18 rows.

## Confidence
High.

## Scripts and outputs
`checks/j_scan_all.py/.out`, `j_live.py/.out`, `j_viz.py/.out`.
