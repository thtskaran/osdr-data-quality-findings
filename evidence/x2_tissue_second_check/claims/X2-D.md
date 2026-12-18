# X2-D  OSD-580 (heart): FY7 "mostly blood"

## Claim as given
In OSD-580 (labelled heart), `RRRM2_HRT_FLT_ISS-T_YNG_FY7` is mostly blood.

## What I would see if it were false
Haemoglobin transcripts (Hba-a1, Hba-a2, Hbb-bs, Hbb-bt) in the range of the other 77 hearts (CPM of Hbb-bs median 8,190; haemoglobin share of non-structural reads median 3%) and heart-specific genes (Myh6, Tnnt2, Ttn, Myl2, Nppa) at normal levels.

## What NASA's record says today
Live file list 2026-12-18 13:26 UTC: `GLDS-573_rna_seq_RSEM_Unnormalized_Counts.csv` (the OSD-580 processing carries GLDS-573 file names), 13,257,204 B, updated 2023-07-19, identical to my local copy; DE table updated 2024-12-05. 78 samples. Protocol (ISA): LAR animals exsanguinated by cardiac puncture + thoracotomy; ISS-T carcasses were frozen and dissected after thawing, so ISS-T hearts have not been drained.

## What the original deposit and paper say
Not examined.

## Method (including controls and error rate)
(1) Raw/CPM of haemoglobin and heart genes against the other 77 samples. (2) Because 89% of this library is small RNA (7SL/Rn7s1, Rn7s2, Rn7sk, Rpph1, Rmrp, Rny, snoRNAs, mitochondrial genes), CPM of the whole library is misleading, so I removed small-RNA and mitochondrial genes (regex on symbol, chrM ids ENSMUSG000000643xx) from all 78 libraries, renormalised the rest, and compared shares (`p1_08_heart580.py`). (3) Whole-profile typicality (Spearman to the median of the others). No mixture model.

## Result
- Hbb-bs 2,598,347 raw = 40,381 CPM (study median 8,190, range 666-75,023; rank 3 of 78 - not extreme); Hba-a1 710 CPM (median 1,475, rank 68); Hba-a2 1,631 (median 2,543, rank 63); Hbb-bt 2,251 (median 1,210, rank 21). On raw CPM the blood signal is NOT extreme.
- Heart genes: Myh6 19,810 raw = 308 CPM (median 12,376; rank 77 of 78), Tnnt2 58 (median 2,303; rank 78), Ttn 711 (14,451), Myl2 1,076 (7,076), Atp2a2 312 (6,050), Mb 270 (5,521).
- 89.5% of all reads are small-RNA/mito "junk" (rank 1 of 78; study median 50%); usable reads 6.78 million (rank 77 of 78; median 40.3 million).
- After removing the junk and renormalising: globin genes = 42.7% of the remaining reads (rank 1 of 78; study median 3.0%; 3 samples > 20%: FY7 42.7%, plus two others), heart-structural genes (Myh6, Ttn, Tnnt2, Myl2, Myl3, Actc1, Myl7, Nppa, Mb, Atp2a2) = 3.2% (rank 78 of 78; median 10.8%); heart-to-blood ratio 0.075 vs median 3.6 (lowest of 78). Source: `checks/out/osd580_composition.csv`.
- Whole-profile Spearman against the median of the others 0.795, second lowest of 78 (median 0.973).
- NEW: `RRRM2_HRT_VIV_ISS-T_OLD_VO12` behaves almost the same (junk 87.7%, heart-to-blood 0.13, second lowest). ISS-T samples are a priori blood-richer (median globin share 3.7% vs 2.2% in LAR).

## Innocent explanations considered
- Blood content of a heart depends on collection: ISS-T carcasses were frozen without exsanguination, so ISS-T hearts keep intracardiac blood; this explains globin up to ~20% in a few samples (3 of 78 exceed 20%) and also the fact that ISS-T median globin share is higher.
- A very small or atrophic heart piece with a poor library: the 89% small-RNA content and 6.8 M usable reads (a tenth of the study median) say that the library, not only the tissue, is atypical; globin mRNA is abundant in whole blood and survives where cardiac content is low.
- Not an identity error: heart transcripts are present (Myh6 2,922 per million usable reads, 12% of the median), so the sample is a heart with a lot of blood, not blood from another tissue.

## Verdict
CONFIRMED IN PART. FY7 is the most blood-rich and most heart-poor library of 78 (globin 43% of usable reads, heart structural 3% vs 11% median) and a poor-yield library; "mostly blood" is true for the non-small-RNA transcriptome only in the sense of ~43% globin, and not true for raw CPM. It is within the plausible range for an un-exsanguinated heart and is not a wrong-tissue label. NOT recommended as a tissue-identity report; at most a QC note (with VO12).

## Who appears to be wrong
Nobody in the record. Sample handling (blood retained) and library quality.

## Correction to request
Optional QC remark for FY7 and VIV_ISS-T_OLD_VO12 in the sample table (low usable read count, globin-dominated). No change of tissue label.

## Five-minute check
OSD-580 count table: Myh6 (`ENSMUSG00000040752`) for FY7 = 19,810 reads, the lowest of all 78 columns, against a median of 970,123 (next lowest 20,112); sum of all columns for FY7 vs others shows 64 M in-gene reads of which ~58 M are Rn7s1 / Rn7s2 / Rpph1 / chrM rows. Hbb-bs raw is high but not an outlier.

## Confidence
High for the numbers; medium for "not a label error" (depends on the unknown handling).

## Scripts and outputs
`checks/p1_04_evidence.py/.out`, `p1_05_topgenes.py` -> `p1_05_topgenes_FY7_M34.out`, `p1_08_heart580.py/.out`, `p1_15_580_groups.py/.out`, `checks/out/osd580_composition.csv`.
