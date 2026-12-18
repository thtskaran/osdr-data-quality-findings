# x3 second check: sample-level and study-level mix-ups in OSDR (summary)

Checker x3, blind second look (no v1_-v8_ folders opened). Live NASA service read 2026-12-18 13:00-13:50 UTC; local copy is 17 Dec; no claim had been corrected by NASA on the live service (all relevant ISA zips and tables unchanged; OSD-418 ISA zip was re-issued 2026-12-09, still without a note on the duplicate).

| id | study | verdict | who is wrong | correction in one line | confidence |
|---|---|---|---|---|---|
| X3-A (organ) | OSD-217 | CONFIRMED | depositor's GEO titles (GSM2516797-802) copied by NASA; NASA did not use the deposit's own organ field | relabel organ of root_FLT_Rep1-3 -> leaf and leaf_GC_Rep1-3 -> root; regenerate DE tables | high |
| X3-A (flight/ground) | OSD-217 | CONFIRMED IN PART: labels certainly wrong, proposed treatment assignment inferred | same | root_FLT -> ground control, leaf_GC -> flight (depositor to confirm from tube records) | medium-high (about 85-90%) |
| X3-B | OSD-416 | CONFIRMED | NASA metadata (organism-part field) | set organism part of GSM3330770-73 to "Plant Roots" | high |
| X3-C | OSD-44 | CONFIRMED for metadata; data are right (12/12 CEL md5 = ArrayExpress) | NASA metadata (ISA assay table copied OSD-40's GSM360120-131) | replace the four name columns by ArrayExpress names | high |
| X3-D | OSD-418 | CONFIRMED | NASA processing (processed raw copy of 571577 is a copy of 571576's file) | reprocess 571577 from its own original R1 file; fix PWB40 group and DE | high |
| X3-E | OSD-218 / OSD-219 | CONFIRMED (same GEO deposit GSE95373, same names; 9/9 byte windows and 32/32 sizes identical) | NASA cataloguing | declare 219 superseded by / merged into 218 | high |
| X3-F | 7 pairs | data identity CONFIRMED 7/7; "undeclared" CONFIRMED IN PART: undeclared in OSDR for all 7, declared in GEO for 6/7 | nobody in the data; NASA lacks cross-references | add "shares samples with OSD-n" notes; flag duplicates for meta-analysis | high / medium-high |
| X3-G | OSD-246 | CONFIRMED, larger than stated | NASA packaging of rRNA-removed release | regenerate DE (rRNArm) from the same 43-sample set as its counts | high |
| X3-H | OSD-588, 758, 759, 514, 577 | CONFIRMED (all five) | NASA file management | archive or tag legacy tables; make ISA cite only current files | high |

## Where my result differs from the claim as given
- X3-A: organ part exactly as claimed (12/12 libraries, four data layers). Flight/ground: the deposit's source_name field ("grown on the ISS/ground") agrees with the wrong titles, so the deposit holds no competing correct flight/ground value; the reassignment rests on design logic (2x2 with 3 plates each), the authors' own per-sample tables (which carry the reassigned labels) and weak/moderate concordance with independent flight data (rho +0.2 to +0.3). The two NASA "flight vs ground within organ" contrasts give 9,069 and 9,206 DEGs (|log2FC|>1, q<0.05) against 608 and 65 in the authors' tables for the correctly paired libraries.
- X3-C: only metadata are wrong; the data files are correct. The numbers in the assay table are a copy of OSD-40's; the original archive (ArrayExpress E-MTAB-3011) has "Sample 1-12" and no GSM numbers.
- X3-D: duplicated column = sample 571576's data (PWB100); the 571577 library (80,997,287 reads) was never processed; cause = NASA's processed raw copy of 571577 is 571576's file.
- X3-F: not "undeclared" at the original archive: GEO says "Reanalysis of / Reanalyzed by" (193/218, 218/281) or puts the same GSMs in both series (55/128, 56/129, 147/205, 14/15). 313/314 is the only one I found declared nowhere. 218/281 are 14 exact + 2 near-identical (STAR non-determinism) of 16.
- X3-G: main pair differs by exactly +1.0 in every cell (a GeneLab convention seen in all control studies), not "exactly"; the rRNA-removed pair differs structurally: 37,102 vs 36,022 genes, 44 vs 43 samples (adds the weak library Rep5_F7), maximum difference 230,761 counts (small RNAs), 99.9th percentile 1,326 (the "about 1,500").
- X3-H: also the ISA assay tables of all five studies cite both generations of tables.

## NEW (verified to the same standard)
- NEW-1 OSD-218 carries two files that belong to OSD-217: `GLDS-218_rna-seq_GSE95586_LEAFFT.vs.LEAFGC_diff_exp.xlsx` and `..._ROOTFT.vs.ROOTGC_diff_exp.xlsx` (md5 identical to OSD-217's files `GLDS-217_rna-seq_GSE95586_*`; 119,123 and 24,475 bytes; added 2019-10-24); not cited in OSD-218's ISA, not in GSE95373's supplementary list. They describe the 12 root/leaf libraries of GSE95586, not the 32 root libraries of OSD-218. Still listed live. Correction: remove them from OSD-218. Confidence high. (`checks/new1_218_carries_217_files.out`)
- NEW-2 OSD-281 (Sku5 vs WS roots, APEX03-2, GSE95620) lists as its publication PMID 28662188 (Paul et al. 2017, PLoS One, "Genetic dissection of the Arabidopsis spaceflight transcriptome..."), whose abstract describes the CARA experiment (root tips of Col-0, WS and phyD), i.e. the paper of OSD-120, not of this study. Source: `data/OSD-281/*ISA*/i_Investigation.txt`, PubMed abstract (`external/.../xf`). Correction: replace/remove the publication. Confidence medium-high (I did not look for a Sku5 paper).
- NEW-3 OSD-44: the "Sample N" numbers (Source Name / Original Submitted Sample Name) are permuted within group for 9 of 12 arrays relative to ArrayExpress E-MTAB-3011 (group assignments are right): `claims/X3-C.md`. Low consequence.
- NEW-4 Hazard in 193/218/281: the same reads are held under different SRA run accessions and file names (read headers differ), so NASA's raw-file md5 lists share 0 values and file sizes differ by up to 12%; only count tables or read content reveal the identity: `claims/X3-F.md`.

## What I could not settle
- X3-A flight/ground: no primary sample sheet; the depositor (Ferl lab) must confirm. Anchors with independent flight datasets are modest in size (rho 0.2-0.3) and mixed for the 8-day WS roots of OSD-281.
- X3-D: whole-file md5 of the processed 571577 copy not completed (three 8 MB windows plus the first 100,000 reads and the size all equal 571576's file).
- X3-E: full-file md5 of the 32 tarballs not done (9 windows + 32 sizes identical).
- X3-F 313/314: could not find an explicit statement in the 314 paper that the 1 g controls were already deposited as GLDS-313; no GEO record for either.
- X3-H: whether legacy files are an intentional version archive (probably) is not stated by NASA.

## Folder map
`claims/X3-A.md ... X3-H.md`; `checks/` scripts and `.out` files (a1-a7, b1, c1-c3, d1-d3, e1-e2, f1-f7, g1-g4, h1-h2, l1); `BRIEF.md`; downloads in `external/verification/x3_samples_second_check/` (geo, geo416, paper, live, x44, x217, x218, x219, x416, x418, xf, seqs, reads).
