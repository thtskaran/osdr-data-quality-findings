# X1-F: OSD-566 (mouse adrenal gland): sample 1 (recorded female) male-level Y, "probably male"; sample 8 (recorded male) a mixture with a large female share

## Claim as given
OSD-566: sample 1 (recorded female) has male-level Y-gene expression and is probably male; sample 8 (recorded male) is a mixture with a large female share.

## What I would see if it were false
Sample 1: Xist at female level and no Y. Sample 8: Y at male level and no Xist.

## What NASA's record says today
Live 2026-12-18 14:31 UTC; ISA zip `OSD-566_metadata_OSD-566-ISA.zip` date_updated 2026-12-02; counts 2026-04-24; sex field identical to local copy (`checks/live_check.out`). `Factor Value[Sex]`: samples 1, 2, 3, 5, 6, 7 Female; 4, 8, 9, 13, 14, 21 Male (runsheet `GLDS-567_rna_seq_bulkRNASeq_v2_runsheet.csv`). The OSD number is 566, the GLDS number in file names is 567.

## What the original deposit and paper say
No GEO series (OSDR only). Paper: Burke et al., Sci Rep 2024 (doi 10.1038/s41598-023-33629-7, PMC10897391; the ISA also gives PubMed 38409284): "bulk RNA sequencing of male and female blood and adrenal tissues was performed on 14-days post-irradiation (0 and 50 cGy) samples", "n = 3 per group" (text in external/.../papers/burke2023.xml). So the plan is 3 females and 3 males per dose, 6 and 6, the same as the ISA labels. No statement about mixed samples.

## Method
1. NASA RSEM counts: Xist and Y genes (Ddx3y, Kdm5d, Eif2s3y, Uty, Zfy1, Zfy2; `checks/rnaseq_sex.py`, `proc_566.tsv`).
2. Independent whole-transcriptome estimate of male fraction from the 300 most sex-different non-marker genes between reference males (Y >= 100 CPM) and reference females (Xist >= 300 CPM), leave-one-out (`checks/mixture_fraction.py`, `mix_566.out`).
3. Raw reads (NASA raw R1 fastq, first about 220,000 reads): exact k-mer counts of Xist and Y genes (`checks/scan_remote.sh`, results in `checks/raw_misc_scan.tsv`, `rescan_all.tsv`); read-header barcodes counted to rule out index hopping.
Controls: the 10 other samples of the study (5 females: Xist 836 to 1108 CPM, Y 0 to 0.2; 5 males: Xist 0.1 to 0.7, Y 249 to 314).

## Result
| sample | recorded | Xist CPM | Y CPM | Y as fraction of male mean | Xist as fraction of female mean | transcriptome male fraction | raw reads Xist / Y (of ~220k) |
|---|---|---|---|---|---|---|---|
| 1 | Female | 202.8 | 209.7 (4 genes) | 0.76 | 0.20 | 0.55 | 44 / 17 |
| 8 | Male | 420.8 | 112.0 | 0.41 | 0.42 | 0.31 | 74 / 13 |
| female controls (2,3) | F | 929, 1108 | 0 | 0 | 0.9-1.1 | -0.01-0.02 | 206, 200 / 0 |
| male controls (4,9) | M | 0.1, 0.4 | 292, 266 | 1.0 | 0 | 0.86-1.0 | 6, 7 / 24, 19 |
Sample 1 is NOT a male: a male adrenal has Xist 0.1 to 0.7 CPM, sample 1 has 203 (300 times more) and its transcriptome is 55 percent male. It is a mixture in which male material dominates (about 75 percent by Y). Sample 8 is a roughly even mixture (Y 41 percent, Xist 42 percent; Y+Xist fractions sum to 0.96 and 0.83: consistent with RNA from two animals of opposite sex pooled in one library). Both mixtures are visible in the raw reads, so they are not produced by NASA's pipeline. Reads carry their own sample barcode in over 99 percent (sample 1: 219,119 of 220,159 first-chunk reads have the dominant barcode, sample 8: 219,276 of 221,819), so index hopping cannot explain 20 to 75 percent foreign content.

## Innocent explanations considered
- Cultured-cell/tumour loss: not applicable (adrenal tissue).
- Tissue not expressing the marker: other adrenals express both.
- Platform: RNA-seq, fine.
- Pooled samples/mixtures: this is the finding; consistent with two adrenal glands (or a gland plus adhering tissue) of opposite sex combined, cross-contamination during dissection or library preparation (adrenals are tiny, which makes mixing at dissection plausible).
- Sample swap inside the study: not a clean swap. Samples 1 and 8 are both mixed, so exchanging their labels does not restore consistency; also male-minority/female-majority are not symmetrical (1: 75 percent male, labelled F; 8: 41-58 percent female, labelled M). Only the lab can say.
- Recording error: the label for sample 8 (M) is the minority sex in the library by Xist/Y; the label for sample 1 (F) is the minority sex.

## Verdict
**CONFIRMED IN PART.** Sample 8: confirmed as a mixture with a large (about 40 to 60 percent) female share. Sample 1: it does have high Y-gene expression (76 percent of male level) but it is not "probably male": it is a mixture with a clear female component (Xist 20 percent of female level, transcriptome 55 percent male). Both samples are contaminated/pooled; neither is a pure sample of its recorded sex.

## Who appears to be wrong
The laboratory (mixing at dissection, pooling or library preparation) - the effect is already in the raw reads. NASA's metadata faithfully records the intended sex.

## Correction to request
No change of the sex value is justified. Request a quality note on samples 1 and 8 of OSD-566 (file `s_OSD-566.txt` / study description): "RNA contains both male and female material (Xist and Y-linked genes both expressed)". Researchers using sex as a covariate should exclude or down-weight them. The depositors (the paper authors) could say how the glands were collected and whether glands were pooled.

## Five-minute check
`GLDS-567_rna_seq_Normalized_Counts_GLbulkRNAseq.csv`: look up Xist (ENSMUSG00000086503) and Ddx3y (ENSMUSG00000069045) in columns 1 and 8; both are expressed there; in every other column exactly one of them is.

## Confidence
High for the mixture (processed, transcriptome-wide, raw). Medium for the quantitative shares.

## Scripts and outputs
`checks/rnaseq_sex.py`, `proc_566.tsv`, `mixture_fraction.py`, `mix_566.out/.tsv`, `scan_remote.sh`, `kmer_scan.py`, `raw_misc_scan.tsv`, `rescan_all.tsv`.
