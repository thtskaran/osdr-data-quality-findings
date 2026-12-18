# NEW-1. OSD-416: four ground-control root samples carry the organism part "leaf"

Found while choosing positive/negative controls for the bisulfite organ test; not part of the brief. Verified to
the same standard as the brief's claims.

## Claim (mine)
In NASA's sample table for OSD-416 (bisulfite sequencing of Col-0, elp2-5 and met1-7 leaves and roots, flight and
ground; GEO GSE118483), the four samples GSM3330770-GSM3330773 have `Characteristics[organism part]` = `leaf`,
although they are roots.

## What I would see if it were false
The reads of GSM3330770-773 would carry the high chloroplast-DNA fraction of leaf samples (33-38 % here), not the
low fraction of root samples (6-8 %).

## What NASA's record says today
Live file list `https://osdr.nasa.gov/osdr/data/osd/files/416` fetched 2026-12-18 11:34 UTC;
`OSD-416_metadata_GLDS-416-ISA.zip` (date_updated 2024-06-26) downloaded and byte-identical to our 17 Dec copy.
`s_OSD-416.txt`, rows Sample Name GSM3330770, GSM3330771, GSM3330772, GSM3330773:
`Source Name` = "Ground control, Col-0, Roots, replicate 1..4", `Factor Value[Genotype]` = Wild Type,
`Factor Value[Spaceflight]` = Ground Control, `Characteristics[organism part]` = **leaf** (column 12).
Every other root sample (20 of 24) has `Plant Roots` in that column. The record therefore has 12 "leaf" and 0
"root" samples for wild-type ground control, against 4 + 4 in every other genotype x condition. Our catalogue
(`catalogue/samples.csv`) inherits this.

## What the original deposit says
GEO GSM3330770-773: titles "Ground control, Col-0, Roots, replicate 1-4", characteristics "tissue: Roots;
organism part: Whole roots form 11 day old seedling". NASA's own Source Name agrees. Only NASA's organism-part
field disagrees.

## Method (checks/c12_wgbs_chloroplast.py, c13_fetch_wgbs_heads.sh)
Leaf cells carry many more plastid genome copies than root cells, so the share of reads from the chloroplast
genome is a DNA-level organ marker. Plastid DNA is unmethylated, so bisulfite reads match the fully converted
plastome (NC_000932.1, from NCBI). First 16 MB of each run from NCBI SRA's FASTQ stream (mate 1, 200,000 reads),
both strands converted C->T and G->A, exact 31-mer matching, read counted if >= 2 sampled k-mers hit.
Controls (labels agreeing in GEO title, GEO characteristics and NASA): OSD-416 GSM3330758 / 766 / 767 / 774 / 782
(leaves) and GSM3330762 / 778 / 786 (roots); and the 12 OSD-217 bisulfite samples (below).

## Result (checks/c12_out/wgbs.tsv)
| run        | sample     | labelled (GEO / NASA)       | chloroplast reads |
|------------|------------|-----------------------------|-------------------|
| SRR7689231 | GSM3330758 | leaf / leaf (control)       | 33.4 % |
| SRR7689327 | GSM3330766 | leaf / leaf (control)       | 37.2 % |
| SRR7689339 | GSM3330767 | leaf / leaf (control)       | 36.8 % |
| SRR7689423 | GSM3330774 | leaf / leaf (control)       | 33.6 % |
| SRR7689519 | GSM3330782 | leaf / leaf (control)       | 36.7 % |
| SRR7689279 | GSM3330762 | root / root (control)       | 7.0 % |
| SRR7689471 | GSM3330778 | root / root (control)       | 7.3 % |
| SRR7689567 | GSM3330786 | root / root (control)       | 8.0 % |
| SRR7689375 | GSM3330770 | root / **leaf**             | 7.2 % |
| SRR7689387 | GSM3330771 | root / **leaf**             | 7.1 % |
| SRR7689399 | GSM3330772 | root / **leaf**             | 6.4 % |
| SRR7689411 | GSM3330773 | root / **leaf**             | 5.8 % |

Controls: 8/8 correct, gap between groups 25 percentage points (root max 8.0 %, leaf min 33.4 %); in OSD-217 the
12 bisulfite runs split 6.1-6.7 % vs 34.6-37.5 % (C13 below). All four disputed samples are roots.
Only the first of the 12 runs per sample was tested (runs are sequencing lanes of the same library).

## Innocent explanations considered
- A deliberate convention (e.g. "leaf" meaning "seedling"): no; the other 20 root samples say "Plant Roots".
- Hypocotyl or whole-seedling material: would give intermediate chloroplast fractions; these are at root level.

## Verdict
CONFIRMED (NEW). NASA's metadata field is wrong for 4 of 48 samples; GEO and NASA's own Source Name are right.

## Who appears to be wrong
NASA's metadata record (curation of `Characteristics[organism part]`).

## Correction to request
`s_OSD-416.txt`, column `Characteristics[organism part]`, rows GSM3330770, GSM3330771, GSM3330772, GSM3330773:
current value `leaf`, correct value `Plant Roots` (and the matching ontology term used for the other root rows).
Evidence: GEO characteristics "tissue: Roots", NASA's Source Name, and chloroplast read fraction 5.8-7.2 %
(root level) in SRR7689375 / 387 / 399 / 411.

## Five-minute check
Open `s_OSD-416.txt` from the study's ISA zip in a spreadsheet, filter Sample Name GSM3330770-773: Source Name
says "Roots", organism part says "leaf". Open GEO GSM3330770: "tissue: Roots".

## Confidence
High.

## Scripts and outputs
checks/c12_wgbs_chloroplast.py, checks/c12_out/wgbs.tsv, checks/c13_fetch_wgbs_heads.sh, checks/c13_fetch_log.tsv;
external/verification/v4_plant_root_leaf/nasa_live/isa416/, files_416.json; geo/GSM33307*.txt
