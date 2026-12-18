# V1-B  OSD-152 and OSD-157: recorded dose contradicts well-established dose-responsive genes

## Claim as given
The radiation dose recorded for a sample contradicts well-established dose-responsive genes: within a donor, expression of those genes does not rise with the labelled dose as it must, and some samples labelled unirradiated show the high-dose pattern.

## What I would see if it were false
Within each labelled donor (five arrays: 0, 0.5, 2, 5, 8 Gy) the p53-pathway genes (CDKN1A, DDB2, FDXR, GADD45A, BBC3, MDM2, PHPT1, SESN1 ...) rise with dose, saturating at 5-8 Gy; the 0 Gy-labelled array has the lowest values; the five arrays of a labelled donor are one person.

## What NASA's record says today
Same as V1-A (live service checked 18 Dec 2026; files unchanged). Dose is `Factor Value[Absorbed Radiation Dose]` in s_OSD-152.txt / s_OSD-157.txt and `group` in the SampleTable (e.g. `(sham-irradiated & 0 gray & 6 hour)` for GSM225984). OSD-157 has 75 arrays: 50 on G4112A (6 h, 24 h; identical to OSD-152's 50, see V1-D) and 25 on G4112F (48 h).

## What the original deposit and paper say
GSE8917 titles `ExVivoBlood_6hr_0Gy_rep1` ... `ExVivoBlood_24hr_8Gy_rep5` laid out as five donors x five doses per time. Paper: "Five independent experiments were performed at each time using different donors"; leave-one-out nearest-centroid on the 74-gene signature: 78% correct for five doses (errors only 5<->8 Gy and one 2 -> 5), 98% for four dose ranges. GSE44201 (OSD-157) lists the 48 h raw files with the laboratory's own names `GSM1080614_a_0.5Gy.txt.gz` (donor letter a, b, X, Y, Z; dose).

## Method (including controls and error rate)
- Dose score per array (script vlib.dose_score): mean per-gene z-score over all probes of 23 a-priori radiation-induced genes (CDKN1A, DDB2, FDXR, GADD45A, BBC3, MDM2, PHPT1, SESN1, XPC, TNFRSF10B, ZMAT3, TRIAP1, PCNA, BAX, CCNG1, PPM1D, PLK3, EI24, POLH, TRIM22, RPS27L, GDF15, ASCC3), 35 probes in the raw GSE8917 files; plus single genes FDXR, DDB2, CDKN1A (checks/23).
- Test 1: per labelled donor block, Spearman and strict monotonicity of score against labelled dose.
- Test 2: label-free reconstruction (sex genes -> donor groups by residual-correlation clustering with exact group sizes -> dose assignment by three independent estimators). Validated on OSD-155 (labels believed right): all 95 arrays recovered (donor ARI 1.0, dose 95/95 on the NASA table; 96.8% on the GEO deposit values); scrambling audits: all 24 cyclic dose shifts, 18 swapped doses, 20 foreign-labelled arrays and 95 sex-inverted arrays detected, 0 false alarms of 95 unchanged (script 16). On OSD-157's 48 h arrays (labels from the lab's file names): sex 25/25, donor grouping ARI 0.81, dose 15/25 (profile) / 20/25 (rank) - the method is weaker there (saturating a-priori score, two similar young males), stated honestly. 
- OSD-152 grouping does not rest on the method alone: the label-free groups equal, with ARI 1.0, the groups of five arrays hybridised together (consecutive barcodes, same scan day) read from the raw file headers (script 11).

## Result
- **Labelled donor blocks (as deposited)**: only 4 of 10 are strictly monotone (6h rep1, 6h rep4, 24h rep3, 24h rep5); Spearman 0.6, 0.9, 0.2, -0.5, 0.0, -0.1 for the others (checks/23 .out).
- **Labelled 0 Gy**: 3 of the 10 arrays labelled 0 Gy have the full high-dose pattern: GSM226009 (FDXR log2 13.15, DDB2 12.35), GSM226014 (12.84, 12.30), GSM226024 (13.60, 12.82) - as high as any 5-8 Gy array; GSM226004 is intermediate (FDXR 11.11, like 0.5 Gy). The other six 0 Gy-labelled arrays have FDXR 7.94-8.83.
- **Labelled irradiated but control-like**: GSM226006 (label 2 Gy, FDXR 6.99), GSM226011 (2 Gy, 7.83), GSM226015 (0.5 Gy, 7.72), GSM226026 (2 Gy, 8.68). FDXR alone separates the ten control-like arrays (<= 8.83) from the 40 irradiated ones (>= 10.66) with no overlap; each of the ten hybridisation sets contains exactly one control-like array.
- Dose label differs from the dose supported by the data for **20 of 50 arrays** (GSM225990, 225992, 226004-226017, 226024-226027; column label_dose_ok in proposed_relabelling.csv); 46 reassignments are high-confidence (three estimators agree) and 4 arrays are 5-vs-8 Gy pairs whose order cannot be resolved (GSM225997/98, GSM226018, GSM226024).
- Within each *proposed* donor set (the physical sets) the dose score is monotone in the proposed dose in 8 of 10 sets (2 sets differ only by a 5/8 order within noise) - checks/23.
- The dose error pattern (V1-E): in sets P5 and P6 the deposited labels are the correct doses rotated by two positions (labels 2,5,8,0,0.5 on arrays that are in fact 0,0.5,2,5,8 in barcode order), in P7 rotated by one, P9 irregular, P2 two arrays (GSM225990 / GSM225992) swapped.
- **OSD-157**: its 50 six/24 h arrays are the same arrays with the same dose labels (50/50), so the claim holds for them. Its 25 48 h arrays do **not** show it: file-name dose equals the deposited dose label for 25/25 and the dose score is monotone in 4 of 5 donors (the fifth, donor Y, only differs by 5 vs 8 Gy, within noise), sex 25/25 correct. The claim as written ("OSD-157") is therefore true for two thirds of the study only.

## Innocent explanations considered
- Biological non-responder: would show in one donor, not in 4 labelled-0 Gy arrays carrying the full 5-8 Gy pattern while the matching sets each contain a control-like array labelled as irradiated; the "missing" control and the "extra" irradiated array are in the same hybridisation set every time.
- Saturation above 2 Gy (paper itself reports poor 5 vs 8 separation): accounted for; 5/8 order not claimed.
- Quality-control exclusion or reuse of samples as intended: no exclusion is documented; reuse is real (V1-D) but does not change labels.
- Time-in-culture or batch effect: dose and time are crossed within each donor set, and the control/irradiated split by FDXR is unaffected by time.
- Single-gene fluke: results hold for FDXR, DDB2, CDKN1A, GADD45A, BBC3 and for the 23-gene score.

## Verdict
CONFIRMED for OSD-152 (20 of 50 arrays carry a dose label not supported by the data). CONFIRMED IN PART for OSD-157: true for its 50 six/24 h arrays (identical to OSD-152's), not for its 25 48 h arrays.

## Who appears to be wrong
The original deposit (GEO GSE8917 labels, re-keyed into GSE44201 in 2013) and, upstream, whoever assigned sample names to the barcode-sorted array list; NASA copied it. NASA's normalised tables are not at fault.

## Correction to request
Files `s_OSD-152.txt` / `GLDS-152_array_SampleTable_GLmicroarray.csv` / runsheet (and the 50 G4112A rows of `s_OSD-157.txt`, `GLDS-157_array_SampleTable_G4112A_GLmicroarray.csv`, runsheet), field Absorbed Radiation Dose (and the SampleTable `group` string): replace the 20 listed values with those in `proposed_relabelling.csv` (`proposed_dose_gy`; "5 or 8" for four arrays) - or, better, hold the correction until the depositing laboratory confirms from its barcode sheet; in the meantime flag the study. `GLDS-152_array_differential_expression` and `contrasts` were built on the wrong groups (dose group means mix control and irradiated arrays) and should be recomputed after the fix.

## Five-minute check
In the NASA normalised table filter SYMBOL = `FDXR` (any probe). Sort samples by value: GSM225984/89/94/99, GSM226006, 226011, 226015, 226019, 226026, 226029 (the ten lowest, about 7-9) are the unirradiated ones; compare with the "group" column of the SampleTable: GSM226006, 226011, 226026 are listed as 2 gray, GSM226015 as 0.5 gray, whereas GSM226009, 226014, 226024 (FDXR about 13) are listed as 0 gray.

## Confidence
High that 6 of 10 labelled donors are not monotone and that the four 0 Gy-labelled arrays named are irradiated-like and the four irradiated-labelled arrays named are control-like; high for the other dose reassignments (three estimators agree on 46/50). Medium for the exact dose of arrays in the 5/8 pair. A barcode-to-sample sheet from the lab would raise this to certainty.

## Scripts and outputs
checks/04_nasa_dose_genes_152.py/.out, 09_raw152_core.py, 11_reconstruct_152.py/.out, 14/16 (OSD-155 control and scrambles), 17-18 (dose estimators), 20_build_proposed_relabelling_152.py/.out, 23_block_stats_and_gene_evidence.py/.out/23_per_array_dose_gene_evidence.csv, 13_osd157_48h.py/.out.
