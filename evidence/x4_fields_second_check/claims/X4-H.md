# X4-H. OSD-297: gravity labelled "by parabolic flight" for a sounding-rocket experiment

## Claim as given
Gravity values labelled "by parabolic flight" (including one of 13.5 g) for an experiment that flew on a sounding rocket.

## What I would see if it were false
Samples really from parabolic flights (20 s microgravity), or the deposit describing parabolic flight.

## What NASA's record says today
Live ISA zip of OSD-297 (2026-12-18) identical to local. `s_OSD-297.txt`, `Factor Value[Altered Gravity]`: "uG by parabolic flight" 11 rows (duration 300 s), "13.5G by parabolic flight" 5 rows (duration 75 s), "1G on Earth" 10 rows. Title: "Dynamic gene expression response to altered gravity in human myelomonocytic U937 cells [sounding rocket]"; description: "exposed to altered gravity during a sounding rocket mission". So the record contradicts itself.

## What the original deposit and paper say
GEO GSE101299 (series matrix in the study folder): title ends "[sounding rocket]"; overall design "exposed to altered gravity during a sounding rocket mission"; sample titles "U937 300s microgravity", "U937 75s hypergravity", characteristic "hypergravity baseline TEXUS campaign"; treatment protocol "during a sounding rocket flight". No "parabolic" in the series. Papers: Thiel et al. 2018 Sci Rep (parabolic flight AND sounding rocket, two series; this one is the rocket series); an IJMS 2018 paper (doi 10.3390/ijms19092814) reports 75 s hypergravity (max 13.5 g) and 5 min microgravity, i.e. the 13.5 g and 5 min values belong to the rocket. A parabolic flight gives about 20 s of microgravity and at most about 1.8 g, so 300 s microgravity and 13.5 g cannot be parabolic.

## Method
Read the sample table, the GEO series matrix and two papers' abstracts (web search).

## Result
16 of 26 samples carry the false "by parabolic flight" text (11 + 5). The 13.5 g value itself is genuine (hypergravity on the rocket); only the platform text is wrong. The 10 ground samples "1G on Earth" are fine.

## Innocent explanations considered
The same publication includes parabolic-flight data (a label inherited from the paper, or from the sister GEO series GSE101309's other subseries): plausible reason for the label, but not correct for these samples.

## Verdict
CONFIRMED.

## Who appears to be wrong
NASA's metadata (factor text); GEO deposit is right.

## Correction to request
`s_OSD-297.txt`, `Factor Value[Altered Gravity]`: "uG by parabolic flight" -> "uG by sounding rocket" (11 rows); "13.5G by parabolic flight" -> "13.5G by sounding rocket" (5 rows; or "hypergravity (max 13.5 g) on sounding rocket"). Also rows' Parameter Value[duration] units are fine.

## Five-minute check
Open the sample table and the study title; read GEO GSE101299 sample titles "300s microgravity" / "75s hypergravity".

## Confidence
High.

## Scripts and outputs
`checks/h_297.py`, `h_297.out`.
