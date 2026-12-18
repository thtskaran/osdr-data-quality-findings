# v5 duplicates: summary (checked 2026-12-18; live NASA service compared with the 17 Dec copy: file lists and metadata identical for all eight studies in the claims)

| id | studies | verdict | who is wrong | correction (one line) | confidence |
|---|---|---|---|---|---|
| V5-A | OSD-46 / OSD-320 | CONFIRMED (44 samples byte-identical after header fix; raw CEL identical 3/3) | NASA curation: one GEO series imported twice (ArrayExpress E-GEOD-61484 and GEO GSE61484) | cross-reference/mark OSD-320 as duplicate of OSD-46 | high |
| V5-B | OSD-720 / OSD-825 | CONFIRMED IN PART: 20 samples identical (40 FASTQ md5 equal, counts equal), but reuse IS declared in the Nucleic Acid Extraction protocol text of both | nobody (declaration hard to see) | optionally repeat in descriptions + structured link | high |
| V5-C | OSD-313 / OSD-314 | CONFIRMED IN PART: 6 samples identical counts (not "near-identical"), BAM md5 identical; undeclared; intent likely, unprovable | NASA record incomplete / lab double submission | add reuse sentence + link in both | high (identity), medium (intent) |
| V5-D | OSD-152 / OSD-157 | CONFIRMED containment: 50/50 arrays; old GSM ids embedded in OSD-157 file names | original re-deposit + NASA (no cross-reference) | cross-reference, mark 152 data as subsumed | high |
| V5-E | rest of repository | NOT CONFIRMED: further duplicates exist (below) | | | high |

## Method of the independent scan
(a) accessions and publications: `scan_a_b_ids.py` (dossiers + all ISA text; 190 tokens shared by more than one study, 126 study pairs; 153 publications cited by more than one study, most are per-tissue splits). (b) sample names: `scan_b_names.py` (127 pairs, dominated by generic numbering). (c) manifest (163,326 files): same name stem and size, files >= 1 MB: 88 study pairs. (d) expression tables on disk: RNA-seq 191 tables, 5,285 samples, panel = gene ids with md5 mod 12 = 0 (2,700 Arabidopsis, 4,700 mouse, 5,400 human genes before filtering to expressed genes, 1,000-1,900 used); arrays 82 tables, 2,245 samples, probe panel md5 mod 6; each study read one at a time. Also an exact full-count-vector fingerprint.
Calibration (`d_compare_rnaseq.out`, `d_compare_array.out`): nearest distinct sample inside the same study: r 0.97-0.999 (99.9th percentile <= 0.9993, mouse/human/Arabidopsis/fly), at most 68% of panel counts equal. Known same-sample pairs (720/825, 313/314, 46/320, 152/157): r >= 0.99999 (RNA-seq) and 92-100% equal counts. No cross-study pair lies in between; cross-study pairs with r >= 0.995 are only 720/825, 193/218, 218/281, 313/314 (all true duplicates) and two coincidences (240/241 skin sites: 47% equal; 783/784: 59%). Arrays: only 46/320 and 152/157 reach identical values; 147/205 and 14/15 are same raw CEL by name+size with separate normalisation (r 0.9974, 0.93).
Limits: route (d) covers only studies whose processed tables are on disk (187 RNA-seq studies, 82 of 151 array tables); proteomics, metabolomics, 16S, scRNA-seq, spatial and imaging data were covered only by routes (a)-(c); microRNA arrays OSD-55/56/128/129 only at GEO level; I did not test NASA's web multi-study visualisation tools (can't say whether they de-duplicate).

## All duplications found (full detail in duplicate_scan.csv)
Whole-study duplicates: OSD-46/320 (44 samples), OSD-218/219 (32, NEW).
Shared samples, declared: OSD-720/825 (20).
Shared samples, undeclared: OSD-313/314 (6), OSD-152/157 (50), NEW: OSD-193/218 (16), OSD-218/281 (16), OSD-55/128 (24), OSD-56/129 (10), OSD-147/205 (10), OSD-14/15 (2). Total double-counted samples: 44+32+20+6+50+16+16+24+10+10+2 = 230.
File-listing overlap only (NEW): OSD-217/218 (74 raw files), OSD-833/834 (140 raw run files + 28 QC pools), OSD-815-818 (one supplement).
Not duplication: same animals in different tissues/assays (654/660-664, 583/557/715, 679-681, 896/897/939, 310/351, 738/751/752, 969/970, 363/364, 980/981, 374/611, 215/216, 267-269), study splits of one GEO series with distinct data (109/117, 240/241, 781/787, 783/784, 863/871, 973/974, 990/998, 999/1000, 682/685/698/699, 918-933), generic names ("10", "11").
Other things noticed (NEW, not duplicates): OSD-44's assay table carries GEO ids GSM360120-131 that belong to C. elegans samples of OSD-40 (identifier collision, live too); OSD-418: PWB100_571576 and PWB40_571577 have identical processed output while the submitted FASTQ differ (possible processing mix-up; not verified beyond manifest/md5 lists).

## Why it happened
Same deposit imported from two archives (46/320, 218/219 by the same pattern); one GEO series split into two OSD studies (720/825); same lab reusing controls in two papers (313/314); GEO itself re-deposited older arrays or re-registered the same runs (152/157, 193/218/281, 55/128, 56/129, 147/205, 14/15).

## Consequences
Pooling the repository double-counts 230 samples in the 11 sample-sharing pairs. Each study's processed tables hold its own copy (counts identical; normalised/VST/differential-expression values differ per study because each is normalised separately), so any cross-study aggregation over processed tables counts them twice; I found no flag or link in the records that would let a tool remove them (except the free-text note in 720/825).

## Corrections
Add reciprocal cross-references (a "related/shared samples" field and a sentence in the description) for every pair above; for 46/320 and 218/219 mark one entry as duplicate/superseded; do not delete (each has its own DOI). Five-minute check for each: compare sample ids in the two file lists and the md5/size of the same-named data file.
