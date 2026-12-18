# V2-A  OSD-576 (tibialis anterior, RR-23): sample RR23_R-TA_VIV_V1

## Claim as given
`RR23_R-TA_VIV_V1` is not muscle, and also shows a female-type expression pattern although every animal of the mission is recorded male. The same animal's samples in the mission's other tissue studies are said to be normal.

## What I would see if it were false
The sample would have the muscle markers (Myh4, Acta1, Atp2a1, Ckm) at the level of the other 26 samples of the study; Xist would be at background (about 0 to 0.1 counts per million) as in every male sample; Y-linked genes (Ddx3y, Eif2s3y, Kdm5d, Uty) would be at the level of the other males; the raw reads would show the same thing; and nothing in the read headers would differ from the study's other samples.

## What NASA's record says today
- Looked 2026-12-18 about 11:21 UTC (`external/verification/v2_tissue_identity/live/looked_at.txt`).
- `https://osdr.nasa.gov/osdr/data/osd/files/576` (saved as `live/files_576.json`): `GLDS-570_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv`, date_updated 2025-08-27T02:37:52Z, 5,409,890 bytes, identical in size to our 17 December copy; ISA zip date_updated 2026-02-19. So the record is unchanged: NOT corrected.
- ISA `s_OSD-576.txt` row `RR-23_V1` / `RR23_R-TA_VIV_V1`: organism Mus musculus, strain C57BL/6J, material "Right tibialis anterior", Vivarium Control, age 16-17 weeks, sex Male. Nothing there marks the sample as abnormal.
- The sample is in NASA's counts, VST, normalised-count and differential-expression tables (27 samples; GLDS-570 files) and in NASA's contrasts FLT-vs-VIV and GC-vs-VIV.

## What the original deposit and paper say
No separate public deposit (GEO/ENA) is listed in the ISA investigation file; the raw FASTQ files are on OSDR (`GLDS-570_rna-seq_RR23_R-TA_VIV_V1_R1/R2_raw.fastq.gz`, 7.1 and 7.5 GB). So the OSDR copy is the primary record. No paper was linked in the ISA file.

## Method (including controls and error rate)
Full method in `summary.md`. In brief: tissue markers chosen from two public mouse tissue atlases (Soellner et al. 2017, ArrayExpress E-MTAB-6081; Expression Atlas E-MTAB-2801) plus canonical adipocyte and erythroid genes, curated against NASA labelled samples; sample profile (counts per million after removing mitochondrial, 7SK-like, rRNA-like reads) regressed (weighted non-negative least squares) on reference profiles made from labelled samples of OTHER studies. Validation: 19,800 artificial mixtures (recovery unbiased; 5% admixture found 90% of the time, 10% found 99%, pure samples 0 false calls at the 10% bar in 2,200 trials); 44 independent atlas samples (1 flagged, and that one is itself mislabelled in the atlas). Extra checks here: sex genes on all samples, exact 25-mer matching of marker transcripts in the first 150,000 raw reads (partial download by HTTP range), read headers, same-animal cross-check.

## Result (numbers)
Raw counts (`GLDS-570_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv`; library sizes similar, 73.1 M for V1 vs 76.9 M for V2):

| gene (Ensembl) | V1 | V2 | F1 | G1 |
|---|---|---|---|---|
| Myh4 (ENSMUSG00000057003) | 0 | 1,458,140 | 2,567,459 | 1,514,820 |
| Acta1 (ENSMUSG00000031972) | 421 | 793,439 | 816,561 | 795,161 |
| Atp2a1 (ENSMUSG00000030730) | 84 | 527,542 | 737,252 | 550,047 |
| Xist (ENSMUSG00000086503) | 19,691 | 4 | 3 | 1 |
| Ddx3y (ENSMUSG00000069045) | 2,160 | 5,325 | 8,735 | 6,586 |

- Model: muscle fraction of V1 0.00 (95% interval 0.00 to 0.01); the other 26 samples median 0.99. Best fit to the nine tissue profiles is poor (thymus 0.47, kidney 0.26, colon 0.18 with intervals up to 0.74; log-profile correlation 0.44 against 0.97 to 0.99 for the other muscle samples), which means V1 is not any of the atlas tissues. Secondary method (correlation over 3,000 tissue-variable genes): nearest labelled references are cultured cells (r 0.76) and skin (r 0.77); correlation with its own class 0.27. Top expressed genes: 7SK/7SL-like small RNAs (Rn7s1, Rn7s2, Rn7sk), Malat1, Eef1a1, Ahnak, Lgals1, Spp1, Fn1, ribosomal proteins: the profile of a connective-tissue or stromal sample, or a very low-input library, with less than about 1% muscle.
- Sex: Xist 431 CPM (nuisance-corrected) against 0.00 to 0.08 in all 26 other samples; Y-linked genes present at about 45% of the level of the other males (sum of four genes 67.8 against 133 to 211). So the pattern is MIXED (female-type Xist plus male-type Y genes), not purely female. In the raw reads (first 150,435 R1 reads): Xist 25-mer hits 248 per 100,000 reads (peers 27 to 36), Kdm5d 190 (peers 82 to 125), Myh4 0 (peers 1,771 to 2,966), Atp2a1 1 (peers 548 to 728), Acta1 98 (peers 728 to 884).
- Read headers: V1, V2, V3, F1, G1 all `A00654:71:H2JHKDSX5:1` (NovaSeq 6000, run 71, flow cell H2JHKDSX5, lane 1; `checks/16_read_kmers.tsv`). So V1 was not sequenced in a different run; the problem is in the library or the tissue, not in a foreign flow cell.
- Strain: Nnt (deleted in C57BL/6J) is 0.0 CPM in V1 as in the others, consistent with the recorded strain; Nnt cannot reveal a C57BL/6J contaminant.
- Same animal (RR-23 V1), 10 other studies (`checks/17_crosscheck_animals.out`): liver 1.00, lung 0.96, spleen 0.94, kidney 0.97 (two technical replicates), cerebellum 1.00, EDL 1.00, quadriceps 1.00, soleus 0.96, thymus 0.70 (typical for OSD-515), all male-type. Adrenal (OSD-512) is flagged (adipose 0.35, liver 0.15) but 8 of the 30 samples of that study are flagged in the same way: adrenal glands are embedded in fat and the profile is poorly modelled, so I treat it as unrelated. So "the same animal's other samples are normal" is CONFIRMED.
- Effect on results (`checks/14_de_rerun.out`; my simplified analysis; 3,114 of my 3,398 significant genes, 92%, are also significant in NASA's own DESeq2 table, which has 4,811): FLT vs VIV: 3,398 significant genes with V1, 6,226 without (19 lost, 2,847 gained, none change sign); GC vs VIV: 1,410 with, 3,554 without (0 lost, 2,144 gained). V1 does not create false findings but inflates the variance of the vivarium group and hides about half of the true differences.

## Innocent explanations considered
- A genuinely male muscle with a low-input library: does not explain Xist 19,691 counts (several thousand times background: 1 to 6 counts in the 26 others) or the absence of every fast-muscle gene.
- Sex genes in male muscle: Xist is silent in male somatic tissue; the other 26 samples show 1 to 4 counts.
- A different run/lane: excluded by headers. Index hopping from a female sample on the same lane: would give a few percent, not 55 to 60% of the reads (the Y genes are down by 55%).
- Reference mismatch in my method: the same method gives 0.96 to 1.00 for 26 of the 27 samples and for the same animal's other muscles.

## Verdict
CONFIRMED. V1 is not tibialis anterior muscle (muscle under 1% of the RNA). "Female-type" is true for Xist but the sample is a MIX (Y genes still present): the exact wording "female-type pattern" should be "mixed male/female signal". Same-animal other tissues are normal.

## Who appears to be wrong
Not NASA's processing (tables reproduce the files). The sample itself is wrong at source (wrong tissue taken or a contaminated or mixed library); NASA's metadata label ("Right tibialis anterior", Male) is wrong for this one sample. Whether the tube was mislabelled before NASA received it cannot be told from public data. No tibialis-like partner exists among the other three RR-23 muscle studies, so it is not a simple swap with a muscle sample.

## Correction to request
File `GLDS-570_rna_seq_SampleTable_GLbulkRNAseq.csv` and the ISA sample sheet `s_OSD-576.txt`, sample `RR23_R-TA_VIV_V1`: add a flag/comment "RNA is not tibialis anterior muscle (muscle markers absent; Xist high with Y genes present); exclude". Remove it from the counts, normalised, VST and differential-expression tables and re-run DESeq2 for the contrasts that use the Vivarium group (FLT vs VIV, GC vs VIV). Value to change: group membership of V1 (Vivarium Control, 9 samples to 8). Evidence: the table above. If the depositing laboratory (RR-23 team) can identify the tube, NASA should record what it really is; this cannot be known from public data.

## Five-minute check
1. Download `GLDS-570_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv` from the study page (OSD-576, Files).
2. Open in a spreadsheet; find the rows ENSMUSG00000057003 (Myh4), ENSMUSG00000031972 (Acta1), ENSMUSG00000086503 (Xist).
3. Compare column `RR23_R-TA_VIV_V1` with any other column: Myh4 0 against 1.5 to 2.6 million, Xist 19,691 against 1 to 6.

## Confidence
High that it is not muscle and that Xist is abnormally high (raw counts, raw reads, model all agree). Medium on what it is (unidentified stromal-type tissue). Would be raised by: the depositing laboratory's tube records; or the unaligned reads (`..._R1_unmapped.fastq.gz`) of V1.

## Scripts and outputs
`checks/02_build_cpm.py`, `08_sex_genes.py`, `11_renormalise.py`, `05_estimate_all.py`, `12_flags.py`, `14_de_rerun.py`, `15_sample_neighbours.py`, `16_read_kmers.py`, `17_crosscheck_animals.py` and the `.out` files beside them; raw read pieces in `external/verification/v2_tissue_identity/raw/`; gene table `claims/gene_evidence_claimed_samples.csv`.
