# Predictions written before any computation (C1). Each is stated so that it can fail.

## 1. OSD-3 (paper PMC3019151, Tables 1 and 2, text; fold change = flight / ground, 3rd-instar larvae)
Source: the paper's Tables 1 and 2 as read from the open text on 19 Dec 2026. Direction D = lower in flight.
Table 1 (probe set, fold): He 1640654 0.29; l(3)mbn 1633919 0.53; Pxn 1640097 0.72; Pvf2 1630642 0.69; lz 1633299 0.74;
Sr-CI 1631821 0.63; Sr-CIV 1624817 0.56; Dscam 1637619 0.79; Lectin-galC1 1633378 0.60; TepI 1637734 0.25; TepII 1630067 0.76;
GNBP3 1635470 0.67; PGRP-SB1 1636490 0.31; PGRP-SA 1628884 0.62; PGRP-LA 1625486 0.74; PGRP-LF 1633145 0.68; PGRP-SC2 1629118 1.41 (U).
Table 2 (first rows): imd 0.80, spz 0.72, SPE 1.49 (U), spheroide 1.90 (U), Ect4 1.44 (U), CalpA 1.49 (U), dl 0.60, Mtk 0.16 ... (36 probe sets in all; values in checks/paper_values.json).
Text: 30 of 37 defence-response genes down in flight larvae; adults: "no significant changes" in constitutive immune genes by microarray.
Prediction P1: with the corrected assignment (labels from the GEO sample records and from the NASA sample table s_OSD-3), the larval
flight-over-ground log2 fold changes of the 36 probe sets correlate positively with log2 of the paper's values (r > 0.8), >= 30 of 36 have the
paper's sign, thousands of probe sets are significant in larvae and few (<= 50) in adults. With NASA's assignment (CEL file -> label of the runsheet) the
correlation is negative (r < -0.5) and signs agree in fewer than 10 of 36.  This fails if NASA's assignment gives positive r, or if the corrected one gives r < 0.5.
Could it fail? Yes: if the paper had been computed from a different labelling or if the exchange claim were wrong, NASA's assignment would reproduce the paper.

## 2a. OSD-61 (Neutelings et al., npj Microgravity 2015, PMC5515501; E-MTAB-2871)
Prediction source: the paper's Tables 2 and 4 (fold change space/ground, 20 + 77 distinct genes; checks/paper61_values.json) and Table 3 (raw signal of
13 hair-follicle keratins in each of the six mice: space WT, Tg1, Tg2 and ground WT, Tg1, Tg2). Paper: 434 transcripts changed (292 up, 142 down) at fold >= 2, P <= 0.05;
muscle genes up (Mylk2 17.5, Trim63 4.98, Ttn 2.04 ...); Ctgf 2.65, Cyr61 2.84, Serpine1 3.96 up; Emilin2 -2.55 down.
Table 3 pattern: hair keratins high in all three space mice and in ground Tg1 (e.g. Krt25 54017), intermediate in ground Tg2 (8177), absent in ground WT (37).
The depositors' own file names (E-MTAB-2871 SDRF) say which array is which mouse: Flight_t1 = Tg1, Flight_t2 = Tg2, Flight_t3 = WT3, Ground_t1 = Tg1, Ground_t2 = Tg2, Ground_t3 = WT3.
Prediction P2a: (i) Per-array mean log2 hair-keratin signal, arrays ordered by the depositors' mouse identity, rank-correlate with the paper's Table 3 per-mouse
profile at rho >= 0.9; under NASA's mouse identity the rank correlation is lower (< 0.6). (ii) With corrected assignment the 97 paper genes' log2 fold change (space - ground, 3 v 3)
correlates with log2|paper fold| signed at r > 0.8, and with NASA's assignment (NASA's SampleTable groups) at r < 0.5. Fails if NASA's assignment gives r >= corrected.
Null: all 720 ways to assign the six arrays to the six mice (exact permutation).
Could it fail? Yes. If the mismatch of names were only cosmetic, the paper's table would still match NASA's grouping.

## 2b. OSD-29 (Monticone et al., J Cell Biochem 2010; abstract only; GSE17696)
Source: abstract (PubMed 20658479): 1,599 genes changed after spaceflight; decreased expression of cell-cycle genes (proliferation inhibited in flight); neural-development genes up.
Only one array per group (8 arrays), so no test of significance is possible; only effect direction in a gene set fixed here.
Fixed set (30 mouse cell-cycle genes): Ccna2 Ccnb1 Ccnb2 Cdk1 Cdc20 Cdc25c Plk1 Aurka Aurkb Mki67 Top2a Bub1 Bub1b Mad2l1 Kif11 Kif20a Birc5 Cenpa Cenpe Cenpf Ube2c Ccne1 Pcna Mcm2 Mcm5 E2f1 Cdc6 Nusap1 Ccnf Tpx2.
Truth about files (GEO sample records for GSE17696, depositors' titles): 746 FC non-induced (flight 1g control), 747 FE non-induced (microgravity), 837 LC non-ind (lab), 838 BOI-FC (flight 1g, induced),
839 BOI-FE (microgravity, induced), 841 BMSC-GC (ground, non-induced), 843 BOI-GC (ground, induced), 851 BOI-LC (lab, induced).
Prediction P2b: with the corrected assignment, microgravity minus ground-control mean log2 of the set is negative in both pairs (non-induced 747 v 841; induced 839 v 843) and
in >= 70% of the 30 genes. With NASA's assignment (non-induced: 747 v 843, which is an induced ground array; induced: 839 v 838, which is a flight 1g array) the induced pair shows a
smaller drop than the corrected one. Fails if NASA's pairing gives an equal or larger, or if the corrected pairing shows no drop.
Could it fail? Yes, but only weakly: the paper's cell-cycle statement concerns flight vs all controls and n = 1, so a null result would not refute the claim, only fail to support it.

## 3. OSD-289 (thymus, MHU-1 and MHU-2; independent evidence = MHU-1 microgravity minus artificial gravity)
Gene set fixed in advance: genes (NASA's VST table, all 18 samples) with Welch t-test p < 0.01 between the three MHU-1 uG and three MHU-1 1G-centrifuge samples
and mean VST >= 5 (expressed). Fallback if fewer than 100 genes: the 300 genes with largest |t|. MHU-1 labels are not disputed.
Statistic: Pearson r (and Spearman) over the set between (MHU-2 group A minus group B VST mean) and (MHU-1 uG minus 1G).
Prediction P3: with the corrected labels (NASA's 'uG' and '1G' triples exchanged for MHU-2 flight), r > 0.3 and positive; with NASA's labels r < 0 (the same number with sign reversed).
Permutation null: all 20 ways of splitting the six MHU-2 flight samples 3/3 (10 distinct partitions, each with its mirror). The corrected labelling should be the single most positive of the 20.
Because a split and its mirror have exactly opposite r, the smallest attainable permutation p is 1/20 = 0.05 for the direction and 1/10 for the partition. This is stated, not hidden.
Could it fail? Yes: if NASA's labels are right r(NASA) would be positive. Also fails if the NASA partition has |r| small (then no information).

## 4. OSD-455 (GSE123xxx, Agilent; GSM3537693 and GSM3537708 said to carry the file of the neighbour GSM3537692 and GSM3537707)
No paper numbers are needed: the prediction is internal and is about the raw feature-extraction files that GEO holds under each GSM (the depositors' own files).
P4a: NASA's published columns GSM3537693 and GSM3537708 are identical (max abs difference 0) to their neighbours' columns, while the depositors' own files for the two
samples (GEO suppl files with the sample's own number) are different arrays: Spearman rho of own-693 with own-692 well below 1 (< 0.995), and own-693 does not reproduce NASA's 693 column.
P4b (day-3 claim): GSM3537708 is a 10 Gy day-3 sample (own file name contains '3D_10Gy_5'). A day score fixed on undisputed arrays (projection on mean(day 3) - mean(day 2) over all undisputed arrays,
after removing the mean of each dose group; leave-one-out error rate reported) places own-708 with day 3 and NASA's column 708 (which is the data of GSM3537707, day 2) with day 2.
Fails if own-708 scores as day 2, or if the day score has an error rate over 25% on undisputed arrays (then the test cannot decide).
Could it fail? Yes.

## 5. OSD-936 (HEK293, RNA-seq; s-microg_1h_laminin recorded 'Non-coated')
Test fixed in advance: on NASA's ground-experiment normalised counts (log2(x+1), genes with mean >= 10), build a coating profile from the other undisputed samples:
for each of the 'Laminin coated' and 'Non-coated' groups use the samples of OTHER conditions (not the sample's own condition: exclude the 1 h microgravity pair).
Primary statistic: the Pearson correlation of the sample with the leave-out group means (leave-one-out over all ground samples), compared as r(laminin group) - r(non-coated group) after subtracting
the time-point effect (each sample centred on the mean of its own time-point group made of the other samples). Prediction P5: coating assignment by this rule recovers the labels of the 15
undisputed samples with an error rate < 20%, and places s-microg_1h_laminin with the laminin group (score > 0). Fails if the undisputed error is >= 35% (cannot test) or if the score is < 0.
Also reported: the genes most different between laminin and non-coated samples at 24 h only (undisputed pair), used as a second, coarser predictor.

## 6. OSD-178 (IMR90, GSE21059; one array labelled directly irradiated that the deposit calls bystander: GSM526647)
Fixed set: 15 p53/radiation-response genes (CDKN1A, MDM2, GADD45A, BAX, BBC3, PPM1D, TP53INP1, SESN1, DDB2, XPC, FDXR, ZMAT3, TNFRSF10B, RRM2B, PHLDA3), as in earlier work only the idea is reused.
Score = mean of per-gene z-scores (z over all 72 arrays of log2 expression). Error rate: leave-one-out nearest-centroid classification direct vs not-direct (bystander + control) at 4 h on the 11 undisputed arrays
(direct 4: GSM526642-645; non-direct: 646, 648, 649 and controls 650-653).
Prediction P6: GSM526647 scores as non-direct (score below the midpoint between the direct and non-direct centroids). Fails if it scores with the direct arrays. 
Honest limit: the score cannot separate bystander from control, so only 'direct vs not' can be tested.

## 7. OSD-14 with OSD-15 (Crabbé et al., Environ Microbiol 2010; PAO1 low-shear modelled microgravity, GSE16970) -- predictions entered after reading the text (see section below).
## 8. OSD-561/562 and 9. OSD-720 -- predictions entered below before computation.

### Amendment to 5 (made before computing, after seeing the table layout): NASA's ground table holds only 7 samples (1g_1, s-microg_1h, s-microg_24h, s-microg_1h_laminin,
s-microg_24h_laminin, 1g_laminin_1, 1g_laminin_2); 1g_2 is not in it. Undisputed: laminin = {24h_laminin, 1g_laminin_1, 1g_laminin_2}; non-coated = {1g_1, 1h, 24h}.
Test 5a (paired): d_lam = mean over (24h_laminin - 24h) and (mean 1g_laminin - 1g_1) on log2(norm+1) of genes with mean >= 10; disputed difference d_x = (1h_laminin - 1h).
Prediction: Pearson r(d_x, d_lam) > 0.2 over those genes; if the sample were truly non-coated, d_x would be unrelated (null: r of (A - B) vs d_lam for the other pairs of non-coated/same-time samples, and
the 20 sign-free re-pairings below).  Test 5b: leave-one-out nearest-centroid on the 6 undisputed (centroid = mean over the 300 genes with largest |Welch t| computed without the left-out sample),
then classify the disputed sample with all 6. Permutation p for the LOO accuracy over the 20 three/three labelings of the 6 samples.
Verdict is capped at STANDS WITH A CAVEAT because the claim also rests on the sample's own name, GEO title and treatment text, which no expression test can overrule.

## 7. OSD-14 / OSD-15 (Crabbé et al., Environ Microbiol 2010;12:1545, PMID 20236169; abstract only, no open full text or open supplement found in PubMed Central)
From the abstract: RWV low-shear modelled microgravity (LSMMG) compared with normal gravity (NG) shows AlgU involvement, increased alginate production and upregulation of AlgU-controlled transcripts;
the global transcriptional response in the random positioning machine (RPM) is highly similar to NG.
Fixed gene set (13 probe sets in the PAO1 array by locus tag): algU PA0762 and the alginate operon algD PA3540, alg8 PA3541, alg44 PA3542, algK PA3543, algE PA3544, algG PA3545, algX PA3546,
algL PA3547, algI PA3548, algJ PA3549, algF PA3550, algA PA3551.
P7a: the RWV group that is LSMMG shows higher mean log2 of this set than the other RWV group (> +0.3 log2 on average, majority of genes up).
P7b (label-free): the RWV group more correlated with the RPM arrays genome-wide (profiles centred per gene across all 8 arrays, group means) is NG.
Decision rule: if P7a and P7b point the same way and the set shift exceeds a random-13-gene-set null (1000 draws, one-sided p < 0.05), that way is the likely truth. If they disagree or P7a is inside the null, state CANNOT DECIDE.
Under the depositors' labels (horizontal RWV-H = NG, vertical RWV-V = LSMMG): H < V on the alg set and H closer to RPM. Under NASA's OSD-14 labels (H = uG): the opposite.
Could it fail? Yes. Limit: n = 3 v 2; abstract only, so the size of the effect is not known beforehand; Hfq-related genes not tested (the abstract names none).

## 8. OSD-561 / OSD-562 (RRRM-2 cerebellum / hippocampus)
Cohort truth from the sample names (not from the disputed 'euthanasia location' labels): ISS-T = animals euthanised on the ISS (flight) and their ground partners; LAR = live animal return (dissected on the ground at return).
Prediction P8a (internal, fixed in advance): a preservation/route signature is fixed on undisputed samples only: the 300 genes of largest |Welch t| between ISS-T flight samples labelled 'On ISS' (YNG FY: 5 in 561, 5 or 6 in 562)
and LAR flight samples (labelled 'On Earth', not disputed: FO2/3/5, FY7/10 in 561; the LAR set in 562), on VST values. The disputed rows (561: FO12, FO13, FO15, FO18 [FO11 absent]; 562: FO18, FY10, GO20) are NOT used to build it.
Score = projection on the centroid difference; leave-one-out error rate over the undisputed samples reported. Prediction: the disputed flight rows (labelled On Earth) score on the ISS-T side; GO20 (ground) in 562 scores with the ground controls.
Fail: if they score on the LAR side, or if LOO error > 25% (then CANNOT TEST).
P8b: regroup with the corrected location and compare 'flight ISS-T old (On ISS)' against 'ground ISS-T old'. Compare the number of genes with BH < 0.05 (Welch on VST) and the correlation of my log2FC with NASA's published log2FC
for the same contrast under NASA's grouping (validates my method) and under the corrected grouping. Prediction (weak): the corrected grouping removes the LAR animals from the flight group; the fold changes under the corrected grouping
correlate less with NASA's published ones than my NASA-grouping reproduction does (r(corrected) < r(NASA-reproduction)), which shows the labels matter. This is not a test of truth, only of consequence.

## 9. OSD-720 (heart, GSE272168; GEO labels diet per animal; NASA's table has no diet factor)
Finding before any computation: NASA's 60 samples are the Normal-diet animals only except the two disputed rows (937 -> animal M15 Western sham; 971 -> animal F11 Western), so
no undisputed Western-diet animal is in NASA's table and a diet signature cannot be built and cross-validated on undisputed animals. Diet signature: CANNOT BE FIXED. This is stated before computing.
Substitute test (fixed in advance, weak): PCA of NASA's VST table (all 60), top 5 PCs after centring within sex; residual distance of each sample to the centroid of its labelled group (sex x radiation x day);
z-score of that distance against the distance of undisputed samples (the 52 not named in the claim) computed leave-one-out. Prediction: GSM8394937 and GSM8394971 are among the 5 most distant samples of the 60.
Radiation signature (males, 440 d, sham vs Cs-137): 300 genes of largest |t| from undisputed samples, leave-one-out error reported; score 937. If the LOO error is > 35% the radiation part is CANNOT TEST.
