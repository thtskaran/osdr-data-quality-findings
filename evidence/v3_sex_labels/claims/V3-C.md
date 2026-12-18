# V3-C  Mixed signal: OSD-240 FLT_Rep8_F8 and OSD-759 HGC07

## Claim as given
OSD-240 `FLT_Rep8_F8` (female-level Xist with clear Y-gene expression) and OSD-759 `HGC07` (elevated Xist in a male with normal Y genes) show mixed signals, read as admixture of another animal's RNA or carry-over between libraries.

## What I would see if it were false
F8 with Y genes at the level of ordinary female libraries (0 CPM), or HGC07 with Xist at the male peer level (0.3 CPM). A single count table error would show in only one of two independent processings.

## What NASA's record says today
Recorded sex: F8 Female (OSD-240, BALB/c dorsal skin), HGC07 Male (OSD-759, optic nerve), unchanged live (2026-12-18). OSD-759 has two count tables (`GLDS-665_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv` and `GLDS-665_rna-seq_RSEM_Unnormalized_Counts.csv`); both give the same picture (Xist 19.3 and 21.4 CPM).

## What the original deposit and paper say
Not read (no statement about sex of individual libraries is expected).

## Method
RSEM CPM of the four Y genes and Xist, compared with same-tissue references (`20_admixture.py/.out`). Male share from Y genes = mean over four genes of sample CPM / median CPM of male samples of the same tissue; female share from Xist = sample Xist / median Xist of XX females of the same tissue. Read headers: first read of R1 of every OSD-240, OSD-241 (28) and OSD-759 (35) library via a 150 kB HTTP range (`checks/18_*`). Raw reads: first 9.38 M reads of F8 R1 (600 MB range) screened with 31-mers from Ddx3y, Eif2s3y, Kdm5d, Uty, Zfy1, Xist cDNAs minus their X paralogs (`19_*`), with a female library (G2, 154 k reads) as control.

## Result
**F8 (OSD-240, 32.9 M reads, dorsal skin):** Xist 1,203 CPM; Ddx3y 15.3, Eif2s3y 3.6, Kdm5d 9.3, Uty 7.4 CPM. Male dorsal-skin median (24 Y-positive libraries, other studies): 68.1, 46.6, 46.5, 45.0 CPM; female skin Xist median 2,455 (OSD-240 females: 1,738). So male-RNA share about 17% from the Y genes; from Xist 1 - 1,203/1,738 = 31% (1 - 0.49 using the pooled female median). Estimate: **roughly 15-30% male RNA** (strain/library differences make the two estimates differ). The other 19 OSD-240 libraries have no Y gene above 0.5 CPM.
**HGC07 (OSD-759, optic nerve):** Y genes 77.6/64.5/59.9/70.6 CPM (male peer medians 86.0/47.0/40.7/50.9: 1.0-1.3x, normal); Xist 19.3-21.4 CPM vs male peers 0.3 (robust z = 13). There are no female optic-nerve libraries to scale Xist against (female CNS tissues in this archive range from 20 to 1,300 CPM, so Xist alone cannot give a fraction). Y genes at 100-130% of the male median bound a female share to about 10-20% at most (noise of the male reference is of that size); the real value is probably smaller.
**Run/headers:** OSD-240 and OSD-241: all 28 libraries read are on flowcell HFY5YDSXX lane 1 (instrument A00654, run 12) with distinct 8+8 nt dual indexes; F8's index is NCCTAAGG+CAGGAGAT. OSD-759: all 35 libraries read on HCGC5DSX7 lane 1 (A00654 run 76), 10+10 nt indexes; HGC07 TGAACGCGGA+TCCTTCGAAG. In both lanes every library I could read belongs to the same study; OSD-240/241 libraries are all females (BALB/c), OSD-759 males. So no male library of OSD-240/241 shares F8's lane, and no female library of OSD-759 shares HGC07's; other studies on the same flowcell were not examined. Carry-over by index hopping typically moves well below 1-2% of reads and is a one-way effect between libraries in the same lane; 15-30% (F8) is far above that, so pre-library admixture (dissection, extraction, pooling) is much more likely for F8. For HGC07 (small female share) hopping cannot be excluded, but there is no female library in the lane that I could read to be the source.
**Raw-read check (limited):** In 9.38 M F8 reads the Y-"specific" 31-mer hit rates were Kdm5d 2,278, Uty 2,942, Ddx3y 183, Eif2s3y 130 reads per million; the female control G2 gives 2,524, 3,565, 189, 137: the same. These k-mer sets are therefore dominated by background (repeat-containing sequence) and do not discriminate; with Y transcripts at about 35 CPM total only ~300 informative reads exist in 9 M reads. The raw-read test is inconclusive; the estimate rests on the processed counts. The index barcode of the Y-hit reads follows the file's overall barcode distribution (97% F8's own index), as expected for background hits, so also uninformative.

## Innocent explanations considered
- F8 as a male with female contamination or a real female with male-cell contamination: Xist (1,203 CPM) is at the low end of female skin but Y is far below male, so a female dominant sample with male admixture is the fit.
- Biology: Y genes cannot be expressed by an XX animal; low-level male cells in a female (microchimerism) at 15-30% is implausible.
- HGC07: a Xist increase in male optic nerve could be tissue variation, but the peers are tightly distributed (z = 13) and the same value appears in two independent count tables; elevated Xist is not documented for male optic nerve. Alternatively a small (<~20%) female contamination.
- Counting error: HGC07 gives the same Xist in both of its count tables; for F8 only the one OSD-240 RSEM table exists and I did not recompute it from reads (see the inconclusive raw-read check).

## Verdict
**CONFIRMED** for the observation (both samples show mixed sex-gene signals) and for the F8 admixture estimate (15-30% male). Cause not determinable from public data; for HGC07 the signal is small and could also be carry-over.

## Who appears to be wrong
F8: the laboratory/processing before library preparation (or the sample sheet at the sequencing core); the NASA record is not wrong but the library is not a clean female. HGC07: the lab or sequencing run (small). NASA processing is not at fault.

## Correction to request
A data-quality flag on `Mmus_BAL-TAL_DSKN_FLT_Rep8_F8` (OSD-240) "contains ~15-30% male-derived RNA (Y genes at 17-30% of male level)" and on `MHU-8_ON_HGC_HGC07` (OSD-759) "Xist about 60x the peer level; possible small share (<~20%) of female RNA". No change of the Sex value. Authors or the core could say which animal's tissue was handled before/with these.

## Five-minute check
OSD-240 counts table: columns for F8 (Rep8_F8) vs others: Ddx3y (ENSMUSG00000069045), Kdm5d (ENSMUSG00000056673) are 0 in every column except F8. OSD-759 table, row Xist (ENSMUSG00000086503): HGC07 is 19-21 CPM-scale (about 800 raw counts) vs under 15 raw counts for peers.

## Confidence
High that both are atypical; medium on the F8 fraction (15-30%), low on HGC07 (small, under about 20%). Raise by: the flowcell's complete sample sheet, other studies on HFY5YDSXX/HCGC5DSX7, or a Y-specific read count with a unique-k-mer set against the whole transcriptome.

## Scripts and outputs
`checks/18_read_headers.sh`, `18_read_headers_240_241.out`, `18_read_headers_759.out`, `19_read_kmers.py`, `19_F8_kmers.out`, `19_G2_kmers.out`, `19_HGC01_kmers.out` (tiny, 175 reads: unusable), `20_admixture.*`; reads in `external/verification/v3_sex_labels/reads/`.

## Also found (NEW), same kind
OSD-576 `RR23_R-TA_VIV_V1` (recorded male, tibialis anterior, 73 M reads): Xist 269.5 CPM (peers 0.03), Y genes 29.6/8.7/16.7/12.2 vs male medians 81/39/12/20 (about 65% of male): mixed. OSD-566 sample 1 (recorded female; adrenal): Y genes 98/35/31/46 CPM (male median 98/36/20/26: full male level) and Xist 203 (19% of female level): looks male with ~20% female RNA, so the recorded sex is probably wrong; sample 8 (recorded male): Y at ~70% and Xist 421 (40% of female level): mixture. OSD-949 `GSM7711944` (soleus, male): Xist 7.4 vs 0.07, about 14% of female level, Y normal. Same assessment: flag, not correct.
