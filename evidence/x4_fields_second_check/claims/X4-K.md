# X4-K. Two-thirds gravity: 0.66G (OSD-758, 759) vs 0.67G (OSD-1003)

## Claim as given
Two-thirds gravity is written 0.66G in OSD-758 and 759 and 0.67G in OSD-1003 for the same mission design.

## What I would see if it were false
The three studies using the same value, or genuinely different gravity levels.

## What NASA's record says today
Live ISA zips of 758, 759, 1003 identical to local (2026-12-18). `Factor Value[Altered Gravity]`: 758 and 759: "0.33G by centrifugation" (6), "0.66G by centrifugation" (6), "1G by centrifugation" (6), "uG" (5), "1G on Earth" (12). 1003: "0.33G ..." (6), "0.67G by centrifugation" (6), "1G ..." (6), "uG" (5), "1G on Earth" (6). All three: mission SpaceX-27. The investigation text of 758/759 itself says "0.33G and 0.67G", "0.33, 0.67, and 1G"; the sample table says 0.66G (internal contradiction). (`checks/k_gravity.out`.)

## What the original deposit and paper say
Study protocol text of 758 and 759 (abstract of the paper): "artificial gravity by centrifugation at 0, 0.33, 0.67 and 1G". Paper not otherwise retrieved. 1/3 and 2/3 g are the design values (0.333 and 0.667); the only source for the 0.66 is the sample table.

## Method
Table and text comparison; scan of all 650 studies for fractional-g strings (`k_gravity.out`: 0.66G occurs only in 758/759).

## Result
12 rows (6 per study) say 0.66G where the same studies' text says 0.67G; 6 rows in 1003 say 0.67G.

## Innocent explanations considered
Truncation instead of rounding (0.6667 -> 0.66) is a style difference, not a different gravity. Actual centrifuge settings may have been 0.66 g (rotation-rate based), but no source says so; the description says 0.67.

## Verdict
CONFIRMED (inconsistent labelling of one design; low severity).

## Who appears to be wrong
NASA curation (758/759 tables vs their own text).

## Correction to request
`s_OSD-758.txt` and `s_OSD-759.txt`, `Factor Value[Altered Gravity]` (6 rows each): "0.66G by centrifugation" -> "0.67G by centrifugation".

## Five-minute check
Filter Altered Gravity in the three tables; read the description of 758.

## Confidence
High that inconsistent; medium that 0.67 is the intended value.

## Scripts and outputs
`checks/k_gravity.py/.out`.
