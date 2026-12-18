# V7-E  Mixed units in absorbed-dose columns (OSD-74, OSD-117 and two more)

## Claim as given
One absorbed-dose column mixes units (centigray and gray) in OSD-74 and OSD-117 (and two further columns elsewhere); the unit is easy to lose, so a bare "50" can mean different doses.

## What I would see if it were false
Every row of a dose column carrying the same unit, or each value always accompanied by its unit in every downstream table.

## What NASA's record says today
Scan of all `s_*.txt` and `a_*.txt` of 634 ISA folders: every `Factor Value[...]`, `Characteristics[...]`, `Parameter Value[...]` column that is followed by a `Unit` column (checks/e1_unit_scan.py, e2_unit_pairs.py). Columns with >=2 real units (excluding "Not Applicable", "see protocol" etc.): 51. Absorbed dose columns with two real units, exact (value | unit | rows):
- OSD-74 `Factor Value[Absorbed Radiation Dose]`: 0 | gray | 18; 10 | centigray | 9; 30 | centigray | 10; 80 | centigray | 8.
- OSD-117 `Parameter Value[absorbed radiation dose]`: 0 | gray | 3; 90 | centigray | 12.
- OSD-153 `Parameter Value[absorbed radiation dose]`: 0 | gray | 6; 10 | centigray | 11.
- OSD-92 `Factor Value[absorbed radiation dose]`: 0 | gray | 9; 10 | centigray | 9; **2.5 | gray | 9**.
So the claim "OSD-74, OSD-117 and two further columns" is correct (the two are OSD-153 and OSD-92). In OSD-74, 117 and 153 the "gray" rows are only the zero-dose controls; the mixing does not make any non-zero dose ambiguous. **Only OSD-92 has non-zero values in two units in one column** (10 cGy = 0.1 Gy vs 2.5 Gy): the sorted numeric order 2.5 < 10 is the reverse of the true order of dose.
Dose-rate columns: OSD-1012 (1.23 Gy/min, and "1.88 (1.55 Gy/hr neutrons + 0.33 Gy/hr gammas)" in gray per hour), OSD-285 (0.48 cGy/min and 16.2-17.8 microGy/min, a factor 300-ish difference in unit scale in one column).
Repository-wide, the absorbed-dose columns use gray (87 studies), milligray (82), centigray (33) and millisievert (1) (checks/e4_dose_units_by_study.py), so a bare number is ambiguous across studies by factors of 10 and 1000: e.g. "50" is 50 centigray in OSD-999/1000 but "100" is 100 gray in OSD-498/508/510; dropping the unit changes a dose by 100x. Within a study the dose unit is otherwise uniform.
Where the unit gets lost downstream: `catalogue/samples.csv` group string for OSD-92 reads "absorbed radiation dose=10" and "=2.5" and for OSD-74 "Absorbed Radiation Dose=10/30/80/0" (units dropped in this project's catalogue). NASA's own processed tables (contrast names) keep units as text, e.g. OSD-92 contrasts "(non-irradiated & 16 hour & 0 gray)", OSD-74 "(Si-28 ion radiation & 10 centigray)" (checked in name_damage.csv/contrast headers).

## What the original deposit and paper say
Not examined for dose values (the unit column is in NASA's curation of GEO annotations); the unit as stated in the contrast names matches the ISA unit column. I did not re-derive doses from the papers; therefore I do not claim any dose value is wrong, only the mixture.

## Method
Controls: the scan correctly isolates the known examples; the rule "real unit = not N/A-like" removed many false flags from the first pass (e1 flagged 898 columns, most of them value/'Not Applicable' pairs; e2 keeps 51) in which "Not Applicable" was counted as a unit (e1 raw output vs e2). Other quantities in unit_problems.csv: duration/time/age (23 columns with two scales, e.g. OSD-202/203 "7 day" vs "1 month", OSD-654/662/663 age "10 week" vs "4-6 month", OSD-728 "0 day"/"0 hour"), energy (MeV vs MeV per nucleon, 12 columns, different quantities), plus numeric values with blank unit where a unit is needed: linear energy transfer "50" with no unit (OSD-479, 776, 777, 778), absorbed dose rate (OSD-317, 3 rows), voltage, percent humidity. Embedded text in dose columns: e.g. OSD-577 dose rate "Different dose rate for each ion: Proton (1000 MeV): 4.23 cGy/min ..." and OSD-1012 above.

## Result
unit_problems.csv: 73 rows (51 mixed-unit columns, 19 numeric-without-unit, 3 text-in-value). Of the 51: 23 have non-zero values in two units (bare-number ambiguous), 12 are MeV vs MeV/nucleon, 3 are zero-control-only (74, 117, 153), 13 other.

## Innocent explanations considered
ISA-Tab pairs each value with its own unit term, so mixing within a column is formally valid; for the zero controls the unit is irrelevant numerically. The hazard is only for tools that read the value column alone.

## Verdict
CONFIRMED IN PART. Mixed units exist exactly as stated (74, 117, plus 153 and 92); but a real ambiguity of non-zero doses arises only in OSD-92 (and in other dose-rate/time columns listed in unit_problems.csv). The repository-wide convention of different unit per study is a standing hazard.

## Who appears to be wrong
NASA's curation (unit chosen per row rather than per column; 0 given in gray while the doses are in centigray).

## Correction to request
OSD-74, 117, 153: change "0 gray" to "0 centigray" in the control rows (value `0`, unit `centigray`). OSD-92: convert to one unit, e.g. 10 centigray -> 0.1 gray (keep 2.5 gray) or 2.5 gray -> 250 centigray, and keep the unit in the group names. OSD-1012 and OSD-285 dose rate: use one unit per column. Policy: one unit per dose column across the repository (gray), with centigray/milligray converted.

## Five-minute check
Open `s_OSD-92.txt`; columns `Factor Value[absorbed radiation dose]` and the following `Unit` column; filter the unit column.

## Confidence
High for the listing (read directly from the tables). The consequence statement for catalogue-style tables is high.

## Scripts and outputs
checks/e1_unit_scan.py/.out/_raw.csv, e2_unit_pairs.py/.out/_all_mixed.csv, e3_write_unit_problems.py, unit_problems.csv.
