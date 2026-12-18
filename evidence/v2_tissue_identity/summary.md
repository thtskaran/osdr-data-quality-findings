# Independent checker v2: tissue identity in NASA OSDR mouse RNA-sequencing studies

Checked 2026-12-18 on the 17 December local copy, confirmed against the live OSDR file lists (looked at 2026-12-18 about 11:21 UTC; for all eight studies the RSEM counts files have the same byte size as the local copy and a `date_updated` earlier than the download, so nothing has been corrected). Interfaces used: `osdr.nasa.gov/osdr/data/osd/files/<n>` and `/meta/<n>` (saved under `external/verification/v2_tissue_identity/live/`); the visualization API and the study web page were not queried (no need: the faults are in the data files, not in how a page renders them). GEO (GSE240909) and ENA (SRR25647238) were read for OSD-949.

## Table of verdicts

| id | study | verdict | who appears to be wrong | correction (one line) | confidence |
|---|---|---|---|---|---|
| V2-A | OSD-576 `RR23_R-TA_VIV_V1` | CONFIRMED (not muscle: yes; "female-type" is really mixed: Xist 19,691 counts against 1 to 6, Y genes still at about 45%; same animal's 10 other studies normal) | laboratory (wrong or mixed tissue/library); NASA label and tables wrong for this sample | flag and exclude V1, rerun VIV contrasts | high |
| V2-B | OSD-244 five named thymus samples | CONFIRMED IN PART: all five are not thymus (thymus 0.00 to 0.10, ordinary 0.86); main contaminants are fat and B-lymphoid tissue, with lung/heart/muscle/liver secondary; 11 further tier-1 samples support "ten weaker" | laboratory dissection; NASA label/tables | flag 9 as "not thymus", 4 as contaminated; exclude and rerun DE | high (composition medium-high) |
| V2-C | OSD-248 `LNG_GC_ISS-T_Rep4_G4` | CONFIRMED IN PART: carries liver (21%) but is mostly fat (41%) and lymphoid (34%); lung only 2% | laboratory dissection; NASA label/tables | flag "not lung", exclude, rerun | high |
| V2-D | OSD-273 M83; OSD-379 GL5 | CONFIRMED both (M83 is 66% lung, 31% liver; GL5 is 37% skeletal muscle, 50% liver) | laboratory/preservation stage; NASA label/tables | flag, exclude, rerun | high |
| V2-E | OSD-515 F7-F9; OSD-563 F1; OSD-949 GSM7711936 | F7-F9 CONFIRMED (stronger: thymus 10 to 16%); F1 NOT CONFIRMED (cerebellum 1.00, nothing abnormal); GSM7711936 CONFIRMED (76% adipose; the depositor's own counts show it) | lab; for 949 the depositing laboratory (GEO label "Soleus" already wrong) | flag/exclude F7-F9 and GSM7711936; ask GSE240909 depositor to annotate; none for F1 | high / high / medium-high |
| V2-F | rate about 9 of about 2,900 (0.3%) | NOT CONFIRMED as complete: the nine are real but a lower bound; I find 17 (grade A) to 38 (tier 1) of 3,365 unique samples (0.5% to 1.1%), plus 88 indicative | the earlier count | use `all_flags.csv` | high that 9 is too low |

Claim sheets: `claims/V2-A.md` to `claims/V2-F.md`. Flags: `all_flags.csv` (every sample over the bar, 126 rows) and `all_flags_numeric.csv` (all fractions and intervals). Gene-level evidence for the claimed samples: `claims/gene_evidence_claimed_samples.csv`.

## Method, built from scratch

1. Data: raw RSEM expected counts of all 109 mouse studies with count tables (3,487 columns). Counts per million were computed after removing reads on mitochondrial genes, mitochondrial rRNA, 7SK/7SL-like small RNAs, Rn18s, Malat1, Rpph1, Rmrp, Atp6-ps and four unannotated high-copy non-coding loci, because their share swings from 0 to above 90% between libraries (`checks/10`, `11`).
2. Marker genes from independent sources (not from NASA's results): Soellner et al. 2017, Sci Data, mouse RNA-seq atlas (ArrayExpress E-MTAB-6081; C57BL/6 male, three animals, thymus, heart, liver, quadriceps, brain, kidney, colon and others) and Expression Atlas experiment E-MTAB-2801 (C57BL/6, CD1, DBA/2J: lung, spleen, liver, kidney, heart, skeletal muscle, brain, colon, testis). For each tissue, genes with the highest specificity (log ratio to the best other tissue of the atlas, expressed at 10 or more TPM/FPKM); tissues in both atlases had to be specific in both. Thymus markers come only from the first atlas, lung and spleen only from the second. Adipose and blood tissue are in neither atlas: canonical adipocyte-specific genes (Adipoq, Cfd, Plin1, Lep, Retn, Adig, Ucp1, Fabp4 and others) and globin/erythrocyte genes were taken from the literature, and generic lipogenic genes (Scd1, Fasn, Acaca) were deliberately excluded because liver expresses them. Candidates were then kept only if the NASA labelled references agreed (at least 3 CPM and at least 3 times any other of the 11 tissue families): 462 marker genes (thymus 47, heart 26, liver 45, muscle 62, brain 84, kidney 61, colon 8, lung 56, spleen/B-lymphoid 37, adipose 9, blood 14) (`atlas_markers_curated.csv`, `markers_final.csv`). Note: the "spleen" family is B-cell/lymphoid/erythroid-poor; it also reads out lymph nodes and lymphoid infiltrates.
3. Mixture model: for a sample, weighted non-negative least squares (weights 1/(0.5+fit)) of its marker-gene CPM on reference profiles; reference = median over studies of the per-study median profile of labelled samples of the tissue, EXCLUDING the sample's own study (and, in simulations, the foreign sample's study). The coefficients, normalised to sum to one, are the RNA fractions; intervals are 2.5 to 97.5 percentiles of 300 bootstraps over marker genes.
4. Flag rule (chosen from the validation below and the distribution of ordinary samples): a foreign family (not the home tissue, not blood) at or above 0.10 (0.20 for the lymphoid sets thymus/spleen in lymphocyte-bearing tissues, 0.15 for adipose) AND at least 5 robust standard deviations (1.4826 x MAD, floored at 0.02) above the study's median for that family; or the labelled tissue below 0.20. Tier 1 = the home tissue is one of the modelled tissues and the call is not lymphoid-only; tier 2 = indicative.
5. Secondary, model-free check: correlation of log2 CPM over the 3,000 most tissue-variable genes against every labelled (class, study) reference of other studies (`nearest_all.csv`).

## Validation: error rates and detection limit

- Artificial mixtures (`checks/07`, `sim_mixtures.csv`): 11 home tissues x 25 random home samples x 8 foreign tissues x 9 mixing fractions = 19,800 mixtures; counts re-drawn as Poisson at the home sample's depth; references excluding both samples' studies. Estimated minus true fraction: mean 0.0222 at true 0.02, 0.0542 at 0.05, 0.1066 at 0.10, 0.2083 at 0.20, 0.5005 at 0.50 (essentially unbiased); 95% of estimates at true 0.10 lie in 0.055 to 0.171.
- Detection: with a threshold of 0.03 on the estimate, 3% admixture is found 51% of the time, 5% 90%, 10% 99%; with the flag bar of 0.10, a true 10% is found 51% of the time and a true 20% 98%. So the smallest admixture found reliably is about 5% (threshold 0.03), and the flag bar itself corresponds to roughly 10 to 20%.
- False calls: pure samples (fraction 0): the largest single-tissue estimate in 2,200 simulations was 0.041, so 0 of 2,200 reach 0.10 (95% upper bound 0.14%); at a threshold of 0.03, 0.3%.
- Independent real samples that are certainly what they say (44 atlas samples of healthy adult tissue from other laboratories, `atlas_controls.csv`): 0 of 43 flagged by the final rule. The 44th, labelled "Heart" in Soellner 2017 (sample 199_11_Heart), is flagged correctly: it is a thymus (correlation 0.996 with the thymus samples, 0.58 with the other hearts; Myh6 0.0 TPM against 454 and 524; Cd3e 55 against 0.05) (`checks/22`). With a flat 0.10 bar 4 of the 43 would have been flagged (lymphoid signal in colon, adipose in one muscle); this is why the bar is raised for those pairs; I note that this adjustment used these same samples, so the 0 of 43 is optimistic. The NASA-wide flagged fraction (3.6% of columns exceed the bar, 1.1% in tier 1) is far above any of these false-call rates.
- Limits: only 11 tissue families are modelled; tissues without markers (skin, bone, eye, retina, adrenal, mammary, optic nerve, placenta, bone marrow, cells) are screened only indicatively (tier 2) and their studies show broad study-wide foreign signals that I do not interpret.

## Anatomy: does it explain the thymus findings?

Ordinary (unflagged) thymus samples of OSD-244, 289, 421, 457 and 515 carry: heart median 0.00, 90th percentile at most 0.01, maximum 0.05; lung median 0.00 to 0.02, 90th at most 0.06, maximum 0.08; muscle maximum 0.04; liver maximum 0.01 (`checks/18_context_tables.out`). The three atlas thymus samples carry at most 0.2% of anything else. So thymus on top of heart or lung does not explain 7 to 40% of heart, lung, muscle or liver in the named samples. Fat is different: thymus of 32-week-old RR-6 females (involuted) and of OSD-421 routinely carries fat (adipose median 0.02 to 0.16, maximum up to 0.47 in OSD-421), which is why adipose has its own bar and why every call is relative to the study. The bar (10%) sits above the ordinary traces and below the claimed cases.

## Label swap, contamination, or foreign sample?

- Label swap (the sample is wholly another tissue and a partner may carry its label): none found. No flagged sample is a near-pure (80% or more) copy of one other tissue: the largest single non-home components are 0.76 (GSM7711936, fat), 0.67 (OSD-244 `FLT_ISS-T_Rep4_F4`, lymphoid) and 0.66 (M83, lung), all with other tissues mixed in; and no sample in the same mission carries a missing profile: the other tissues of the same animals are normal (`same_animal_crosscheck.csv`). All 43 grade-A samples are therefore classed 'wrong region / mixture', none as a clean swap.
- Contamination or wrong dissection region: V2-B, C, D and OSD-515/949 cases are mixtures (several tissues, often fat and lymphoid tissue next to the organ).
- Sample not belonging to the study (wrong animal or experiment): tested with sex genes, strain gene Nnt, and raw read headers. Sex genes agree with the record for every claimed sample except V1 (mixed). Headers: V1, V2, V3, F1, G1 of OSD-576 all `A00654:71:H2JHKDSX5:1`; five OSD-244 samples (3 flagged, 2 ordinary) all `A00654:13:HFYFVDSXX:1`; OSD-248 G4 and G3 `A00654:14:HKKV5DSXX:1`; OSD-379 GL5 and GL6 `A00654:37:HKTTTDSXY:1`; OSD-949 GSM7711936 and a peer `A00421:559:HCHHCDSX7:1`. No flagged sample came from a different run or flow cell. For OSD-273 M83 (`A00654:30:H3H3TDSXY:1`) no peer was downloaded. For OSD-515 and OSD-563 headers were not downloaded. Strain: all RR-6 flagged samples express Nnt (C57BL/6N), V1 has no Nnt as C57BL/6J.
- V1 is the only case with a sex-gene anomaly; it could be a sample from the wrong tissue and a female-origin RNA source (mixed), which cannot be separated from a mix at the bench.

## Does it change NASA's results?

Simple stated method (`checks/14_de_rerun.py`): median-of-ratios size factors, y = log2(count/size factor + 8), one-factor model over all of the study's groups, variance shrunk towards the median (prior df 4), moderated t, Benjamini-Hochberg, significant = FDR < 0.05. Agreement with NASA's own DESeq2 table: 3,114 of my 3,398 (92%) in OSD-576; 3,807 of 5,843 in OSD-244 (30 d); 1,181 of 1,333 in OSD-515. Counts of significant genes with all samples and after removing the flagged ones (lost = significant only with them; gained = significant only without):

| contrast | all | without | lost | gained | NASA's own list |
|---|---|---|---|---|---|
| OSD-244 30 d live return flight vs ground, drop F4 and F8 (claimed) | 5,853 | 13 | 5,840 | 0 | 5,027 |
| same, drop the four flagged flight samples | 5,843 | 9 | 5,834 | 0 | |
| OSD-244 60 d ISS carcass flight vs ground, drop F8 (claimed) | 577 | 71 | 506 | 0 | 1,878 |
| same, drop the 3 flagged | 561 | 170 | 392 | 1 | |
| OSD-248 60 d flight vs ground (drop G4, G6) | 83 | 68 | 32 | 17 | 366 |
| OSD-515 flight vs ground (drop F7-F9) | 1,333 | 118 | 1,237 | 22 | 3,947 |
| OSD-515 flight vs vivarium (drop F7-F9) | 991 | 928 | 587 | 524 | 1,693 |
| OSD-576 flight vs vivarium (drop V1) | 3,398 | 6,226 | 19 | 2,847 | 4,811 |
| OSD-576 ground vs vivarium (drop V1) | 1,410 | 3,554 | 0 | 2,144 | 2,584 |
| OSD-379 flight vs ground young 40 d (drop GL5) | 49 | 31 | 25 | 7 | 163 |
| OSD-273 cryochiller vs liquid nitrogen whole carcass (drop M83) | 0 | 16 | 0 | 16 | none |
| OSD-949 female mKO unloaded vs normal (drop GSM7711936; only 2 controls) | 61 | 19 | 60 | 18 | none |
| OSD-563 flight vs ground (drop F1; a control, F1 is normal) | 15 | 13 | 3 | 1 | 3 |

No direction of any gene changes sign. Wording for a report: for OSD-244 (30-day contrast) and OSD-515 (flight vs ground) the published significant gene lists are largely driven by the contaminated flight samples (more than 90% of the calls disappear); for OSD-576, OSD-273 and OSD-379/248 the flagged sample hides or adds tens of genes to thousands. The results of these studies should be called unreliable until the samples are excluded. Caveat: these are my approximations of NASA's analysis, and dropping several flight samples also lowers power; the drop in OSD-244 (5,840 of 5,853 genes from two samples) is not explained by power alone, because the same two samples are the only ones with near-zero thymus signal.

## NEW findings (not in the brief)

All derived by the same model and bar; items marked (raw) were also checked in the raw count tables, (reads) in raw reads.
1. OSD-248 `LNG_FLT_ISS-T_Rep3_F3`: lung 0.56 (0.48-0.63) plus liver 0.40 (0.33-0.46) (raw: Alb 1,897,717 against median 1,328; this is the sample with the most liver in the whole study). Grade B. Sibling of the V2-C case. `GC_ISS-T_Rep6_G6` is grade A (lung 0.16, lymphoid 0.42, fat 0.25, liver 0.11).
2. OSD-244: 11 further tier-1 samples beyond the five (see V2-B); OSD-515 `GC_G7` (thymus 0.56) and `VIV_V9` (0.37) grade B, `VIV_V7` lymphoid (tier 2).
3. OSD-379 `FLT_ISS-T_OLD_FI16`, `FLT_ISS-T_OLD_FI17`, `VIV_ISS-T_OLD_VI14`: 12 to 19% skeletal muscle in liver (raw: FI17 Myh4 138,367 against median 3). OSD-245 `LVR_BSL_ISS-T_Rep9_B8` muscle 0.13 (raw Myh4 133,323 against median 1). OSD-248 `GC_ISS-T_Rep9_G9` muscle 0.14. OSD-236 `Quad_Euth_I_RNAlat_Rep2_M2`: liver 0.11 in a quadriceps.
4. OSD-274 (soleus, whole-carcass preservation): `WCar_CryoC_FirstSet_Rep3_M63` and `ThirdSet_Rep2_M41` carry 13 to 15% liver (raw Alb about 750,000 against median 13); `WCar_DI_CTRLSet_Rep1_M34` 13% heart.
5. OSD-580 `RRRM2_HRT_FLT_ISS-T_YNG_FY7` (heart): 76% blood-type signal, heart 0.15 (model only; the sample is mainly blood, not another organ). Grade A.
6. OSD-759 ("right optic nerve", MHU-8, 35 samples): study-wide skeletal-muscle component (median 0.75 of the RNA by the model, range 0.06 to 0.94; Myh4 median 9,977 CPM, Atp2a1 21,244, against 0.4 and 2.1 in the retina samples of the same mission and 56,463 and 22,989 in muscle samples; myelin genes present, Mbp 2,093). Extraocular muscle attached to the nerve is the likely cause. Medium confidence (no optic-nerve reference exists, so the fraction depends on the choice of muscle and brain references), high that muscle genes are present at tens of percent.
7. Study-wide foreign signals (not single samples; `study_level.csv`): OSD-421 thymus fat 0.16 median; OSD-270 heart skeletal-muscle 0.17 median; OSD-512 adrenal fat 0.40; OSD-100 eye brain 0.20; OSD-1003 femur, OSD-457 bone and OSD-239 skin (home profile poorly modelled).
8. Outside NASA: ArrayExpress E-MTAB-6081 (Soellner 2017) sample `199_11_Heart` is a thymus (see above). Not for NASA, but it matters if the atlas is used as a reference.
Tier 2 (88 samples in 17 studies, mostly skin OSD-238/239/240/241/243/254, bone OSD-457, adrenal OSD-512, optic nerve OSD-759, lymphoid-only calls in lung, colon and caecum) are in `all_flags.csv`; I do not recommend acting on them without a second method.

## What I could not settle

- Whether any flagged sample is a swap with a sample from another animal (no pure-tissue partner found; the true source tube is known only to the laboratories).
- What V1 (OSD-576) really is: an unidentified stromal-type tissue mixed with female-origin RNA.
- Lymph node versus spleen for the lymphoid component in OSD-244/248/515.
- Raw read headers for OSD-515, OSD-563 and a peer for OSD-273; raw reads of all other flagged samples.
- Detection of admixtures below about 5%, and of contamination by tissues without markers.
- Samples that are the right tissue from a wrong animal of the same sex and strain: invisible to this method.

## Files

`BRIEF.md`; `claims/` (six sheets plus gene table); `all_flags.csv`; `all_flags_numeric.csv`; `outputs/` (estimates for every sample, simulations, DE summary, same-animal table, atlas controls, study-level table, sex genes, nearest-class table); `checks/` (01 to 22 scripts and outputs; `tilib.py` shared functions; note: `09_deconvolve_wide` and `10_top_nan_genes` were run before the final normalisation and are exploratory only). Large files (counts, CPM matrices, atlas files, raw read pieces, GEO/ENA records) are in `external/verification/v2_tissue_identity/`. Order of scripts: 01 load, 02 samples, 03/04 markers, 11 renormalise, 05 estimates, 07 simulations, 12 flags, 13 atlas controls, 14 DE, 15/17/21 sample evidence, 16 reads, 18 context, 19/20 tables, 22 atlas heart.
