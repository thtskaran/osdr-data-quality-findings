# X3-B  OSD-416: GSM3330770-73 labelled "leaf" in NASA's sample table but are roots

## Claim as given
The four samples with original records GSM3330770 to GSM3330773 are labelled leaf in NASA's sample table but are roots.

## What I would see if it were false
- The four libraries would have leaf-like DNA composition (high chloroplast DNA share), like the other leaf libraries; GEO would say "Leaves".
- NASA's field `Characteristics[organism part]` would be "Plant Roots" like the other root samples.

## What NASA's record says today
- `https://osdr.nasa.gov/osdr/data/osd/meta/416` read 2026-12-18 ~13:00 UTC (file saved `external/.../live/meta416.json`); ISA zip `OSD-416_metadata_GLDS-416-ISA.zip` date_updated 2024-06-26. Sample table `s_OSD-416.txt`, column `Characteristics[organism part]`: 'leaf' for GSM3330770-73 (Source Names "Ground control, Col-0, Roots, replicate 1-4"), "Plant Roots" for all other 20 root samples, 'leaf' for all 24 leaf samples. 4 of 48 rows are internally contradictory (source name says Roots, organ field says leaf). Same on the live service; local copy and live copy agree. `catalogue/samples.csv` (derived) also says leaf for the four.
- OSD-416 holds only raw bisulfite-sequencing reads (96 fastq files) so the faulty field does not enter a processed table; organ is not a factor in NASA's study design (factors: Genotype, Spaceflight).

## What the original deposit and paper say
GEO series GSE118483 (Bisulfite-Seq; the companion RNA-seq is GSE118502 = OSD-427). `GSM3330770-73` text records (`external/.../geo416/`): title "Ground control, Col-0, Roots, replicate 1-4", `tissue: Roots`, `organism part: Whole roots form 11 day old seedling`. So the deposit is right; the error is in NASA's table. Comparison records: GSM3330762 (Flight Roots) "Roots/Whole roots", GSM3330766 "Leaves/All leaves".

## Method
Whole-genome bisulfite reads are mostly nuclear; chloroplast DNA is far more abundant in leaf tissue. I measured the fraction of reads whose bisulfite-converted (C->T) 25-mers match the converted chloroplast genome NC_000932.1 (both strands; 256,160 k-mers), first 100,000 reads of R1 (NASA files, first 15 MB) of 12 libraries. Controls: samples whose organ is unambiguous in title, GEO and NASA table: 5 leaf (GSM3330758, 759, 766, 767, 774) and 3 root (762, 763, 786); negative control: the same reads shuffled (false-positive rate 0.18-0.29%). Script `checks/b1_chloroplast_fraction.py`.

## Result
Chloroplast-matching reads: controls, leaf 34.2%, 36.5%, 37.9%, 37.5%, 34.6%; controls, root 7.9%, 7.9%, 9.0%; test samples GSM3330770-73: 8.1%, 8.0%, 7.5%, 6.7%. Roots and leaves are separated by a 4-fold gap with no overlap; the four tested samples sit with the roots (6.7-8.1%) and 4.2-5-fold below every leaf. (`checks/b1_chloroplast_fraction.out`)

## Innocent explanations considered
- The four really are leaves and GEO is wrong: the data say root.
- A convention in which "ground control roots" are tagged leaf: no, the same-sort rows for flight roots and for elp2-5 and met1-7 ground roots are "Plant Roots".
- Contamination of roots with leaf tissue: the chloroplast share would be intermediate (>10%); it is at the root level.
- Only 12 of 48 libraries tested; the other 36 were not read, but their NASA fields were checked in the table: no other mismatch between Source Name and organism-part field.

## Verdict
CONFIRMED (the NASA sample table field is wrong for four samples; GEO and the data show roots).

## Who appears to be wrong
NASA's metadata record (curation of the ISA sample table). Not the depositor, not the laboratory.

## Correction to request
In `s_OSD-416.txt` set `Characteristics[organism part]` (and its Term Source REF/Accession, currently PO_0025034 'leaf') for Sample Name GSM3330770, GSM3330771, GSM3330772, GSM3330773 to "Plant Roots" (MESH D018517, as the other 20 root samples). No re-processing needed. Check the OSDR visualisation/API copies for the same field.

## Five-minute check
1. Open `https://osdr.nasa.gov/bio/repo/data/studies/OSD-416` (or the ISA file `s_OSD-416.txt`), sort by "organism part": GSM3330770-73 are listed "leaf" but their Source Name reads "Ground control, Col-0, Roots".
2. Open `https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM3330770`: "tissue: Roots; organism part: Whole roots".

## Confidence
High. (Raise: nothing needed.)

## Scripts and outputs
`checks/b1_chloroplast_fraction.py/.out`; downloads `external/verification/x3_samples_second_check/x416/`, `geo416/`, `seqs/ChrC_NC_000932.fa`; live metadata `live/meta416.json`.
