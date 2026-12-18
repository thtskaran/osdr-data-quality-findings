# X2-E  OSD-759 ("Right optic nerve", 35 samples): large skeletal-muscle component

## Claim as given
The whole study carries a large skeletal-muscle component, probably the eye muscles attached to the nerve.

## What I would see if it were false
Skeletal-muscle genes (Acta1, Ckm, Myh1, Myh4, Mylpf, Tnnt3) near zero (as in the retina taken from the same animals), and myelin/glial genes (Mbp, Plp1, Mog, Mobp) dominant.

## What NASA's record says today
Live file list 2026-12-18 13:26 UTC: OSD-759 processing carries GLDS-665 names; `GLDS-665_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv` 7,131,539 B, updated 2025-10-31, identical to local. ISA: material type "Right optic nerve" (FMA 50875), 35 samples (23 flight in four gravity levels, 12 habitat ground control), C57BL/6J males.

## What the original deposit and paper say
ISA protocol text (OSD-759 `i_Investigation.txt`): "The retina and optic nerve of the right eyes were dissected out from the eye globe and placed individually in sterile cryovials, snap frozen". Tissue was not weighed; homogenised in QIAzol. I did not read the associated paper.

## Method (including controls and error rate)
No model. For each of the 35 samples: CPM of 12 skeletal-muscle genes and of six myelin genes; the muscle fraction as median over genes of CPM / CPM in pure limb muscle (OSD-236 quadriceps; OSD-576 tibialis anterior), background set to zero (no muscle-free optic nerve exists on disk; assumption stated); Myh13 and Myh3 (extraocular / developmental myosins, ~2-11 CPM in limb muscle) as a test of the "eye muscle" hypothesis. Negative control: retina of the same animals (OSD-758, n = 35). Positive-control logic as in X2-A (method error about -25%).

## Result
- Muscle share: 35/35 samples have Acta1 > 300 CPM (33/35 > 1,000); fraction of reads equivalent to limb muscle: median 18% (quad ref) / 34% (TA ref); range 1.5-33% / 1.9-50%; 29 samples > 20% (TA ref), 4 in 10-20%, 2 below 10% (FLT02 2.0%, FLT18 1.9%). Raw counts: Acta1 median 220,862 (range 13,523-408,233), 12-gene muscle-panel median 45,708 CPM. (`checks/out/osd759_per_sample.csv`)
- Nerve share varies 250-fold: Mbp 52-11,135 CPM (median 1,784); four samples (FLT03, FLT04, FLT18, FLT21) have a myelin panel < 500 CPM, FLT03 only 65 CPM (Mbp 52 CPM; the lowest Mbp raw count in the study is 3,307 against a median of 93,190), i.e. essentially no myelinated nerve, with a 48,002 CPM muscle panel.
- Eye-muscle test: Myh13 median 1,133 CPM (raw median 49,645; range 356-153,168) versus 4.3 (quad), 2.1 (TA), 11.3 (soleus) CPM in limb muscles = 100-500x; Myh3 422 vs 1.4-37. Myh isoform pattern is not limb-like (Myh1 28%, Myh4 58%, Myh13 8.5%, Myh2 5%, Myh7 1% of the five-gene set).
- Negative control: OSD-758 retina (same animals): muscle panel median 19 CPM (max 2,177), Acta1 median 1.3 CPM, Myh13 0.03 CPM.
- No relation to treatment: muscle fraction flight 34.4% (n=23) vs ground 28.5% (n=12), Mann-Whitney p = 0.85; no correlation between muscle and myelin panels across samples (Spearman -0.06): the muscle is simply attached, in variable amounts.
- Exceptions: five muscle-rich samples with almost no Myh13 (FLT08 10 CPM, FLT19 21, FLT07 24, FLT18 13, FLT02 60) have limb-like fibre-type profiles; their muscle may be a different periorbital muscle.

## Innocent explanations considered
- Anatomy: in the mouse orbit the extraocular muscles and the retractor bulbi insert at the globe and surround the optic nerve; a nerve of ~1 mm cut flush with the globe, without weighing, will carry muscle. This explains the origin of the muscle and shows it is not a mislabel. It does not make the sample "optic nerve": 15-50% of reads from skeletal muscle (and in 4 samples almost no myelin) is far beyond a trace.
- Biological: optic nerve does not express Acta1, Ckm or Myh13; satellite/vascular cells cannot account for 4,000 CPM Acta1.
- Cross-contamination: ruled out as a primary cause (all 35 samples carry the signal; the retina from the same animals does not).

## Verdict
CONFIRMED. The claim (whole study, eye muscle) is supported by raw counts: 29 of 35 samples contain >20% skeletal-muscle reads, with an eye-muscle signature (Myh13 100-500x limb muscle).

## Who appears to be wrong
The laboratory's dissection (tiny structure, attached muscle) and the description "optic nerve" as a pure tissue; NASA's metadata copies the intended tissue. Not an error in processing.

## Correction to request
OSD-759 study description / sample sheet (`s_OSD-759.txt`, Material Type): add a note: "Samples contain substantial extraocular muscle (est. 2-50% of reads, median ~20-35%); muscle and nerve proportions vary between samples" and optionally a per-sample column with the estimate. Differential-expression users should adjust for muscle fraction. Not a change of tissue label.

## Five-minute check
OSD-759 count table: row Acta1 `ENSMUSG00000031972` (median 220,862 reads per sample; lowest 13,523) next to row Mbp `ENSMUSG00000041607` (median 93,190); compare with the retina study OSD-758 of the same animals, where Acta1 is a median 1.3 CPM against about 3,500-4,500 CPM here.

## Confidence
High for presence and size order; medium for the exact percentage (no pure optic-nerve reference on disk, muscle reference dependence). Would be raised by an independent optic-nerve RNA-seq of known purity.

## Scripts and outputs
`checks/p1_09_optic759.py/.out`, `p1_10_retina758.py/.out`, `checks/out/osd759_per_sample.csv`.
