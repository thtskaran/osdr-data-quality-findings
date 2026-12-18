# X4-A. Rodent Research 23: dates of death (OSD-576, OSD-525)

## Claim as given
OSD-576 records the ground-control animals' euthanasia date as 14 January 2021 where the mission's other studies and the study description give 17 January. OSD-525 records the vivarium animals' date as 17 January where the others give 20 January.

## What I would see if it were false
Either (a) the other RR-23 studies would themselves disagree about GC/VIV dates, or (b) the study description in 576/525 would give 14 Jan / 17 Jan for these groups, or (c) the sample IDs (G1..G9, V1..V9) would be different animals in different studies, so that dates could legitimately differ.

## What NASA's record says today
Live look: 2026-12-18 about 13:10 UTC. ISA zips downloaded from `https://osdr.nasa.gov/geode-py/ws/studies/OSD-576/download?source=datamanager&file=OSD-576_metadata_OSD-576-ISA.zip` (file list `date_updated` 1771484801.798 = 2026-02-19) and the same for OSD-525 (`date_updated` 1771484994.959). Byte-identical to the local copy of 17 Dec 2026 (`checks/live_vs_local.out`). So NASA has not corrected anything.
- OSD-576, `s_OSD-576.txt`, column `Parameter Value[Euthanasia Date]`: Ground Control 9 of 9 rows = 14-Jan-2021 (same as Space Flight 9/9); Vivarium 20-Jan-2021.
- OSD-525, `s_OSD-525.txt`, column `Comment[Euthanasia Date]` (and `Comment[BSP Dissection Date]`): Vivarium Control 9 of 9 rows = 17-Jan-2021 (same as Ground Control, 10/10); Flight 14-Jan-2021.
- Both studies' own protocol text (Investigation file) says: "Flight, HGC and VGC animals were euthanized and dissected on Jan 14th, 17th or 20th of 2021, respectively" (flight returned alive 13 Jan 2021). Viz API `https://visualization.osdr.nasa.gov/biodata/api/v2/dataset/OSD-525/?format=json`: mission SpaceX-21, 12/05/2020 to 01/13/2021.
- Note: NASA's web-service JSON (`/osdr/data/osd/meta/525`) merges the groups into shared "processes", so it cannot be used to read per-group dates. The downloadable table is the usable record.

## What the original deposit and paper say
No GEO/SRA deposit carries these dates. The within-NASA evidence: the same animals (IDs F1-F9, G1-G9, V1-V9 shared by 12 RR-23 studies, BSP tissue sharing) have, in 10 other studies, GC = 17-Jan-2021 and VIV = 20-Jan-2021 without exception (`checks/a_animals.out`: animal-by-study pivot).

## Method
Parsed every RR-23 sample table that has an euthanasia-date column (463, 464, 465, 506, 512, 513, 515, 525, 576, 665, 666, 770), extracted animal ID from the sample name, pivoted date by study.

## Result
- OSD-576: GC animals G1-G9: 14-Jan in 576 (9/9), 17-Jan in all 10 other studies. Copy of the flight date.
- OSD-525: VIV animals V1,V2,V3,V5,V6,V7,V8,V9 (9 rows incl. tech reps): 17-Jan in 525, 20-Jan in all other studies.
- NEW, same pattern, OSD-665 (3 of 31 rows): `RR23_R-EDL_GC_G1_techrep1` = 14-Jan (all other G1 = 17-Jan), `RR23_R-EDL_VIV_V1_techrep1` and `_techrep2` = 17-Jan (should be 20-Jan). Script `checks/a_665.py`.

## Innocent explanations considered
Different animals per study: rejected (shared IDs, and the 576/525 descriptions themselves state 17/20 Jan). Real different dissection day for one tissue: rejected for 576 (GC date equals the flight date, impossible by design since GC lag flight by 3 days) and contradicted by 525's own text. Date means BSP dissection rather than euthanasia: 525's dissection date column carries the same wrong value.

## Verdict
CONFIRMED (both). Plus NEW same-type error in OSD-665.

## Who appears to be wrong
NASA's metadata curation (sample-table entry); two studies' tables disagree with their own descriptions.

## Correction to request
- OSD-576 `s_OSD-576.txt`, `Parameter Value[Euthanasia Date]`, 9 Ground Control rows (RR23_R-TA_GC_G1..G9): 14-Jan-2021 -> 17-Jan-2021.
- OSD-525 `s_OSD-525.txt`, `Comment[Euthanasia Date]` and `Comment[BSP Dissection Date]`, 9 Vivarium rows (RR23_Cb_VIV_V1,V2,V3,V5 x2,V6,V7,V8,V9): 17-Jan-2021 -> 20-Jan-2021.
- OSD-665: G1 techrep1 14-Jan -> 17-Jan; V1 techrep1/2 17-Jan -> 20-Jan.
Evidence: the study description and the 10 sibling studies.

## Five-minute check
Open the sample tables of OSD-576 and OSD-463 side by side; filter Ground Control; compare the euthanasia date column (14 Jan vs 17 Jan), then read the sentence "euthanized and dissected on Jan 14th, 17th or 20th" in the 576 description. Repeat with OSD-525 vs OSD-463, Vivarium rows.

## Confidence
High. Would be raised to certain by the RR-23 BSP dissection log (NASA Ames).

## Scripts and outputs
`checks/a_scan.py`, `a_detail.py`/`.out`, `a_animals.py`/`.out`, `a_665.py`/`.out`, `a_live.py`/`.out`, `live_vs_local.py`/`.out`.
