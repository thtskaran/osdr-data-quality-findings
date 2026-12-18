# V7-D  OSD-428, 434, 436, 450: gravity factor holds the placeholder "Gravity, Altered"

## Claim as given
The gravity factor holds the placeholder text "Gravity, Altered" with no level (44 samples).

## What I would see if it were false
Real levels in those cells, or "Gravity, Altered" being a legitimate controlled value defined in the repository.

## What NASA's record says today
ISA `s_OSD-428/434/436/450.txt`, `Factor Value[Altered Gravity]` (local copy 2026-12-17; study metadata unchanged in the live list for ISA zips not individually re-downloaded): "Gravity, Altered" in OSD-428 6 samples (first- and last-actuated KFT), OSD-434 6, OSD-436 21 (all 21 samples), OSD-450 11 (4 others read "Level flight") = 6+6+21+11 = 44 rows (checks/c1 output; `gravity_factor_values.csv`). Other values in the same columns: "Ground control" (6), "Level flight" (4). "Gravity, Altered" is exactly the text of the Study Factor Type (MeSH D018470) of the factor named "Altered Gravity" (i_Investigation: `Study Factor Type  Gravity, Altered`), i.e. the factor type label was copied into the value cell.
Note for OSD-436: the "Gravity, Altered" value is also given to the sample fixed "during level flight 1 minute before the beginning of the first parabola" (1 g) and to samples at various parabola phases; the actual condition is carried only in `Factor Value[Time]`.

## What the original deposit and paper say
GEO GSE159862 (OSD-428), GSE159864 (OSD-436), GSE159865 (OSD-450): treatment protocol of sample GSM4848942: "high-speed take-off ... then a 90 degree upward climb at 4 g for roughly 30 s; an inversion of the plane at the peak created about 10 s of microgravity ... and a brief period of hyper-g"; the C-9 samples are fixed in level flight (1 g) and after the first, third and tenth parabola. So no single g-level applies to a sample: each had a sequence of hyper-g (about 1.8 g C-9; about 4 g F-104 climb) and microgravity. The depositor gave timing, not a level.

## Method
c1/c2 scripts (see V7-C) over all s_ files; read the four ISA tables in full; read GEO sample records.

## Result
- 44 samples in 4 studies, the only value of "placeholder_ontology_term_no_level" class in the entire repository (1 distinct value of 194).
- The level is not recoverable from the cell; it is partly recoverable from the Time factor text and the GEO protocol (qualitatively: level flight = 1 g, parabola = alternating hyper-g about 1.8 g and microgravity about 20 s (C-9), F-104: 4 g climb then about 10 s microgravity).

## Innocent explanations considered
The depositors may have meant "altered gravity (mixed)"; the cell is a deliberate generic descriptor. But the same cell is used for a 1 g level-flight control (OSD-436), and in the same repository the correct template is a level with platform ("1.8G by parabolic flight", OSD-172, 283, 485).

## Verdict
CONFIRMED (value carries no information; for level-flight samples in OSD-436 it is wrong).

## Who appears to be wrong
NASA's curation (value left as the factor-type term); the depositor supplied no level.

## Practical consequence
A parser that treats the cell as a gravity level, or counts it as "altered", would put 1 g level-flight samples (OSD-436, 3 samples) in the altered group; no numeric axis can be built from it.

## Correction to request
OSD-428/434/436/450, `Factor Value[Altered Gravity]`: replace "Gravity, Altered" by a descriptive value, e.g. OSD-436 level-flight samples -> "1G by level flight" ; parabola samples -> "hypergravity and microgravity by parabolic flight (C-9; sampling after parabola n)"; OSD-428/434 -> "hypergravity and microgravity by F-104 parabolic flight (KFT actuated first/last)"; OSD-450 "Level flight" -> "1G by level flight". Evidence: GEO sample protocols and sample titles. Exact g-levels per sample can be supplied by the authors (Kiss/Paul laboratories; the paper is not listed in the NASA record: `pubmed` field empty).

## Five-minute check
Open `s_OSD-436.txt`, filter `Factor Value[Altered Gravity]`: one value in all rows, including "Fixed during level flight 1 minute before the beginning of the first parabola".

## Confidence
High for "placeholder" (value equals factor-type text). Medium that no level is derivable (paper not read; GEO text only).

## Scripts and outputs
checks/c1_gravity_factor_values.py, gravity_factor_values.csv.
