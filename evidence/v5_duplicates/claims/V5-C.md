# V5-C: OSD-313 and OSD-314 share 6 wild-type samples

## Claim as given
Same names, near-identical data, probably intended reuse of controls between two papers, not stated in the metadata.

## What I would see if it were false
Different names or very different counts; or a statement of the reuse in the records.

## NASA record today
Live 2026-12-18 ~11:06 UTC; file lists identical to manifest (284 and 270 files).
- OSD-313 (iScience 2020, PMID 33163940): nucleolin mutants, ground reference, 18 samples; OSD-314 (IJMS 2021, DOI 10.3390/ijms22020899, SpaceX-4/-6 Seedling Growth): 17 samples. Neither has a Data Source Accession (empty in both; no GEO series). 
- Shared: 21H5/22A6/23B6 (WT RED Col0 1g Rep1-3) and 30H7/31A8/32B8 (WT DARK Col0 1g Rep1-3) = 6 samples. In 313 they are "Wild Type, 48 h red light / dark"; in 314 "Ground Control, 1G on Earth, Red Light/Dark".
- No mention of the other study in either ISA, description, live JSON (`scan_declared_refs.tsv`, live meta ids: only own). The 314 paper (PMC7830483) cites the 313 paper in its reference list but I found no sentence stating reuse of its 1 g samples; its data statement says the sequencing data "have been deposited as GLDS-314" (`PMC7830483.xml`).

## Original deposit
None found: no GEO/SRA accession listed. The submitted FASTQ files carry the same names and byte sizes in both studies (e.g. `rna-seq_21H5_WT_RED_1g_R1_1.fastq.gz` 547,167,416 B in both; 30H7 519,527,755 B), so the reads were submitted twice by the same lab.

## Method
`pair_compare_rnaseq.py 313 314`; md5 lists; manifest sizes; full-vector fingerprints.

## Result
- STAR and RSEM unnormalised counts: 6/6 shared samples exactly identical on all 32,833 genes (not "near-identical"). Normalised/VST differ slightly (per-study normalisation; r >= 0.99998 / 0.9997).
- Processed md5 (each study's processed_md5sum tsv): `Aligned.sortedByCoord` BAM and its .bai and `SJ.out.tab` md5 IDENTICAL for the examples checked (30H7: 6b65199f..., 632238094...); `trimmed.fastq.gz` same size (997,293,984 B) but different md5 (gzip metadata); GeneLab "raw.fastq.gz" differ in size between the studies (1,147,107,321 vs 1,044,113,164 B for 21H5) for a reason I could not determine from public data (the submitted R1/R2 files have identical sizes in both studies); so the raw md5 lists do not match (0/6) although the underlying reads are the same.
- Within-study replicates differ (frac of identical panel counts <=0.68), so this identity is not coincidence.

## Innocent explanations
The same plant RNA libraries used as the 1 g ground reference in both Seedling Growth analyses: biologically sound (the iScience paper is about the importance of Earth reference controls). Re-sequencing of the same RNA is excluded by identical counts.

## Verdict
CONFIRMED IN PART: shared and identical, but the data are byte-/count-identical rather than near-identical; reuse is undeclared in NASA's metadata; intent is likely but cannot be proven from public data (only the submitters can confirm).

## Who appears to be wrong
NASA's record is incomplete (no cross-reference); the double submission of the same reads is the laboratory's/curators' decision.

## Correction
Add to the 314 description and protocol (and 313's): "The six 1 g reference samples (21H5, 22A6, 23B6, 30H7, 31A8, 32B8) are shared with OSD-313" plus a structured related-study link. Do not delete.

## Five-minute check
Download both STAR_Unnormalized_Counts csv files; the six columns with the same name have identical numbers. Or compare sizes of the submitted `*_WT_RED_1g_R1_1.fastq.gz` in the file lists.

## Confidence
High on identity; medium on intent.

## Scripts and outputs
checks/pair_compare_rnaseq.py, pair_compare_rnaseq_313_314.out, d_rnaseq_exact_fingerprints.tsv, external/.../PMC7830483.xml, PMC7607443.xml.
