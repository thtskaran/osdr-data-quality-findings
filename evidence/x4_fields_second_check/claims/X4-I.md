# X4-I. OSD-92: absorbed dose in gray and centigray

## Claim as given
One absorbed-dose column holds values in two different units (centigray and gray) with non-zero doses in both, so bare numbers are ambiguous. OSD-74, 117, 153 are claimed to mix units only for zero-dose controls.

## What I would see if it were false
A single unit for non-zero doses, or unit column always populated.

## What NASA's record says today
Live ISA zips of 92, 74, 117, 153 identical to local (2026-12-18). OSD-92 `Factor Value[absorbed radiation dose]` + `Unit.1`: 2.5 gray (9 rows), 10 centigray (9 rows), 0 gray (9 rows). Description: "high (2.5 Gy) and low (0.1 Gy) doses ... samples exposed to 10 cGy or 2.5 Gy" (10 cGy = 0.1 Gy, consistent). OSD-74: 0 gray (18), 30/10/80 centigray (10/9/8): mixing only for zeros. OSD-117: 90 centigray (12), 0 gray (3). OSD-153: 10 centigray (11), 0 gray (6). So the other three are as claimed (zero doses carry gray, non-zero doses centigray).

## What the original deposit says
GEO GSM424524-GSM424550 (EPI-200 skin model) not separately fetched; the units are in the NASA table and the paper's text (0.1 and 2.5 Gy).

## Method
`checks/i_dose.py` lists value x unit combinations. `i_live_fv2.py` reads the live meta JSON.

## Result
- Values and units are both present in the downloadable table: no ambiguity there (unit column per row). A numeric comparison of the bare column (2.5 vs 10) would reverse the order of the doses, which is the hazard.
- NEW and more serious: in NASA's live web service (`/osdr/data/osd/meta/92`) the numeric values of both dose and "Time of Sample Collection" are absent for all 27 samples; only the unit remains (dose: unit gray 18, unit centigray 9, no number). For OSD-74 the same (45 rows, unit only). See summary NEW-1. Through the web service the dose cannot be recovered at all, ambiguity moot.

## Innocent explanations considered
ISA-Tab convention allows a unit per cell; mixing of units for zero is harmless; the mixed non-zero case is legal but unusual.

## Verdict
CONFIRMED IN PART: the mix of centigray and gray with non-zero values in OSD-92 is real, but each number carries its unit in the adjacent column, so the table is not wrong, only hazardous; 74/117/153 as stated (zeros only) is confirmed. The live service output loses the numbers entirely.

## Who appears to be wrong
Nobody for the table (curation choice); NASA's web-service export for dropping the numeric factor values.

## Correction to request
OSD-92: express all doses in one unit (gray: 0, 0.1, 2.5) in `Factor Value[absorbed radiation dose]` and `Unit.1`; optionally the same for 74/117/153 (use gray everywhere). Fix the web-service export to emit numeric factor values.

## Five-minute check
Open the OSD-92 sample table, filter column "absorbed radiation dose": values 10 and 2.5; read Unit column (centigray vs gray). Open `https://osdr.nasa.gov/osdr/data/osd/meta/92`, search factorValues of the first sample: no "value".

## Confidence
High.

## Scripts and outputs
`checks/i_dose.py/.out`, `i_live_fv.py/.out`, `i_live_fv2.py/.out`, `new_fv_cmp.py/.out`.
