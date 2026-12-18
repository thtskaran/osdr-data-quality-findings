# X4-B. OSD-162 (Rodent Research 3): animal subject identifiers 549 and 550

## Claim as given
In OSD-162 the animal subject identifiers 549 and 550 are exchanged between flight and ground compared with OSD-137, 161, 163, 270, 352.

## What I would see if it were false
The five sibling studies would not agree with each other, or OSD-162 would use 549 for flight and 550 for ground as they do.

## What NASA's record says today
Live look 2026-12-18 ~13:15 UTC: ISA zip of OSD-162 downloaded from the live service, identical to the local copy. Column `Comment[ALSDA Biospecimen Subject ID]` of `s_OSD-162.txt`:
- Space Flight (6 rows, F1-F6): 550.
- Ground Control (7 rows): G1 = 550; G2, G3, G4, G5, G6, G7 = 549.
- Basal: 551.
Siblings (same RR-3 mission, SpaceX-8): OSD-137 (liver), 161 (adrenal), 163 (kidney), 270 (heart), 352 (brain): flight = 549 in every row, ground = 550 in every row, basal = 551 (`checks/b_scan.out`). (The live meta JSON of 162 collapses per-sample comments and shows 551 for every sample, so it can not be used for this field.)

## What the original deposit and paper say
Not found. The ALSDA subject ID is an internal NASA (Ames Life Sciences Data Archive) identifier, not in GEO or the papers.

## Method
Cross-tabulated subject ID by group in the six studies.

## Result
Five siblings: 100% agreement (flight 549 / ground 550 / basal 551). OSD-162: flight 6/6 carry 550; ground 6/7 carry 549, 1/7 carries 550. So it is an exchange of the group-level IDs in 162, but not a clean one: G1 kept the ground ID.

## Innocent explanations considered
(1) IDs identify a subject cohort, not the group, and OSD-162's eye samples came from other animals: unlikely, because the same group-to-ID mapping holds in five other tissues and eye is from the same flight; the IDs are in the sample names order F/G. (2) Intentional re-coding: no documentation. Cannot exclude by public data alone.

## Verdict
CONFIRMED IN PART: OSD-162 disagrees with the five siblings for 12 of 21 rows (flight 6 rows, ground 6 rows); the exchange is not complete (ground G1 = 550 as in siblings). Which is right cannot be proven from public data, but the 5-to-1 consensus makes 162 the outlier.

## Who appears to be wrong
NASA's metadata record of OSD-162.

## Correction to request
`s_OSD-162.txt`, `Comment[ALSDA Biospecimen Subject ID]`: Space Flight rows (6): 550 -> 549; Ground Control rows G2-G7 (6): 549 -> 550 (G1 already 550). Subject to confirmation by the ALSDA record for RR-3 (NASA Ames can supply).

## Five-minute check
Open s_OSD-162 and s_OSD-163 in a spreadsheet; sort by Factor Value[Spaceflight]; compare the "ALSDA Biospecimen Subject ID" column.

## Confidence
Medium-high that it is an error; medium on the exact fix. A copy of the ALSDA subject table would settle it.

## Scripts and outputs
`checks/b_scan.py`, `b_scan.out`, `live_vs_local.out`.
