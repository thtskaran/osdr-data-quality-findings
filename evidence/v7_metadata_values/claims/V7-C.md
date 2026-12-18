# V7-C  OSD-616, 617, 652, 653: "0G with hindlimb unloading" and "0.4G with partial weight bearing" in the gravity factor

## Claim as given
Ground experiments in which rats were unloaded (tail suspension) or partly unloaded (weight-bearing harness) are recorded in the gravity factor as "0G with hindlimb unloading" and "0.4G with partial weight bearing" (912 samples), in the same factor that elsewhere holds real gravity levels. The animals were at 1 g.

## What I would see if it were false
A separate field for the loading model; or the depositors themselves defining 0 g/0.4 g as real exposure; or the repository defining "Altered Gravity" as including simulations (making the entry legitimate).

## What NASA's record says today
ISA `s_OSD-616/617/652/653.txt`, `Factor Value[Altered Gravity]` (one row per sample, distinct samples counted): "0G with hindlimb unloading" 459 (79+100+200+80), "0.4G with partial weight bearing" 453 (80+100+195+78), "1G controls" 460. 459+453 = 912 confirmed. Study type "Ground Study" (catalogue/studies.csv). Factors in these studies: Altered Gravity, Time, Sex, Treatment; no separate loading-model factor. Study Factor Type = "Gravity, Altered" (MeSH D018470). Local copy dated 2026-12-17; live OSD-616 metadata not individually re-downloaded (large), file dates unchanged in the list API for the ISA zips (not re-verified for each); medium effort check.

## What the original deposit and paper say
Paper PMID 37102698 (Influence of gonadectomy on muscle health in micro- and partial-gravity environments in rats; abstract read via Europe PMC): "rats were exposed to hindlimb unloading (0 g), partial weight bearing at 40% of normal loading (0.4 g, Martian gravity), or normal loading (1.0 g) for 28 days", and "simulated micro- and partial gravity". So the depositors themselves use 0 g / 0.4 g as the nominal equivalent of the loading level. The animals were at 1 g Earth gravity; the load on the hindlimbs was 0 and 40%.

## Method
Scanned every `s_*.txt` file of all 634 ISA folders for all factor columns whose name relates to gravity or loading (checks/c0_factor_inventory.py: 165 distinct factor names; gravity-type: Altered Gravity 57 studies, Microgravity Simulation 47, Hindlimb Unloading 38, Hypergravity 4, Partial Weight Bearing 3, Altered Gravity Simulator 3, Simulated Microgravity 1, Hindlimb unloading 1, Gravity environment at imbibition 1, plus duration factors), extracted all 194 distinct (factor,value,unit) combinations with counts (checks/c1_gravity_factor_values.py) and classified them by explicit regular expressions (checks/c2_classify_gravity.py) -> `gravity_factor_values.csv`.

## Result (classification, sample rows in s_ tables; a "row" is one sample)
- real gravity level with platform ("1.8G by parabolic flight", "9G by centrifugation", "uG In-flight" ...): 54 values, 1014 rows.
- ground simulator with nominal level ("uG by RWV", "uG by clinostat", "1G by RPM", "uG by magnetic levitator" ...): 39 values, 939 rows. Note: the repository already records ground simulators as "uG by <device>" in the same family of factors (Altered Gravity, Microgravity Simulation).
- ground model with nominal g-level: 3 values, 914 rows = the 912 rats samples + OSD-72 "1/6G by suspension" (2 rows, factor Microgravity Simulation).
- unloading state without any g-level ("Hindlimb Unloaded", "Normally Loaded Control", "20% of normal loading (PWB20)" ...): 23 values, 3693 rows, in the separate factors "Hindlimb Unloading" (38 studies) and "Partial Weight Bearing" (3 studies). So in 41 other studies the repository records the same kind of model in a dedicated factor WITHOUT a g-level. Only the four rat studies fold it into "Altered Gravity" with "0G"/"0.4G".
- 1 g controls / simple level (14 values, 1523 rows), durations (28 values, 1423), device names (12, 161), not applicable (5, 247), control/phase labels (10, 124), placeholder "Gravity, Altered" (1 value, 44 rows), other (Payload 5, 304). (Classification is rule-based; a few borderline values were reviewed by eye.)
- Documentation / ontology: the factor type is MeSH "Gravity, Altered" (D018470; I could not fetch the MeSH scope note: connection to nlm.nih.gov failed, so the formal definition is not quoted here). In ISA-Tab, a factor value is free text under the factor type; there is no field that separates real from simulated gravity. What does distinguish them: (1) the "Project Type" comment (Spaceflight Study / Ground Study / Parabolic Study ...), (2) words in the value ("by RWV", "with hindlimb unloading").

## Innocent explanations considered
(a) Convention: the repository labels simulated microgravity "uG by <device>"; "0G with hindlimb unloading" follows exactly that grammar ("<level> with <platform>"). (b) The depositors' paper uses 0 g and 0.4 g. (c) The label contains the platform, so a careful reader is not misled. Against: the numeric prefix is what automatic parsers see; "0G" and "0.4G" fall on the same numeric axis as real flights; unlike RWV/clinostat/RPM (which alter the direction of gravity vector), unloading models alter the load on limbs, and 0.4G is an effective loading, not microgravity; and 41 other unloading studies do not use a numeric level, so the repository is internally inconsistent.

## Verdict
CONFIRMED IN PART. Factually the numbers are the authors' own nominal equivalents and the platform is named in the string, so it is a convention rather than a wrong value; but it is a risk and an inconsistency: the numeric part is not a gravity level experienced by the animals (all were at 1 g), and the same level axis then contains 912 ground-model samples.

## Who appears to be wrong
Nobody strictly (depositors' convention, curated verbatim); NASA's schema has no way to separate real from model gravity.

## Practical consequence
Anyone building a "gravity axis" from the factor column by taking the leading number (regex `^[0-9.]+G`) would place 459 unloaded rats at 0 g and 453 at 0.4 g next to flight data (OSD-714 1/6 g centrifuge mice, ISS microgravity), and would count ground rats as "microgravity" or "Martian gravity" samples.

## Correction to request (smallest change)
Not a change of value. Add a class marker: either (preferred) a new factor/characteristic `Gravity Condition Type` with controlled values {real exposure, ground simulation, placeholder}, or keep the string and rename the two values to "0G-equivalent by hindlimb unloading (animals at 1G)" and "0.4G-equivalent by partial weight bearing (animals at 1G)". Alternatively move the loading model to the existing "Hindlimb Unloading" and "Partial Weight Bearing" factors used in 41 other studies. Evidence: paper abstract, `gravity_factor_values.csv`.

## Five-minute check
Open s_OSD-616.txt in a spreadsheet, filter `Factor Value[Altered Gravity]`: three values. Compare with s_OSD-19.txt (factor "Hindlimb Unloading": "Hindlimb Unloaded"). Read the Project Type: "Ground Study".

## Confidence
High on the counts and classification structure; medium on the "who is wrong" judgement (a convention question). Would be raised by NASA's statement of how the factor is defined.

## Scripts and outputs
checks/c0_factor_inventory.py/.csv, c1_gravity_factor_values.py, c2_classify_gravity.py/.out, gravity_factor_values.csv.
