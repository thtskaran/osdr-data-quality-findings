# V2-E  Weaker cases: OSD-515 thymus F7, F8, F9; OSD-563 `RR10_Cb_FLT_WT_F1` (cerebellum); OSD-949 `GSM7711936` (muscle)

## Claim as given
Weaker cases: OSD-515 thymus samples F7, F8, F9; OSD-563 `RR10_Cb_FLT_WT_F1`; OSD-949 `GSM7711936`.

## What I would see if it were false
Each sample would have its tissue's markers at the level of its study peers and foreign tissue markers below the bar.

## What NASA's record says today
Looked 2026-12-18 about 11:21 UTC (`live/files_515.json`, `files_563.json`, `files_949.json`; sizes of the RSEM counts files identical to our copies, i.e. unchanged since download):
- OSD-515: `GLDS-515_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv` date_updated 2025-06-17T07:09:16Z.
- OSD-563: counts file is named `GLDS-568_...` (the study's GLDS number is 568), date_updated 2025-07-22T05:37:44Z.
- OSD-949: `GLDS-774_...` date_updated 2026-04-22T04:53:34Z; ISA lists GEO series GSE240909.
None corrected.

## What the original deposit and paper say
OSD-515 and OSD-563: no external deposit listed. OSD-949: GEO GSE240909, sample GSM7711936 (`https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM7711936&targ=self&form=text&view=full`, saved in `external/.../geo/GSM7711936.txt`): title "20900X10 AMB mKO 32c", genotype mKO (AMPKalpha1/alpha2 muscle-specific double knockout), strain C57BL/6J, age 3-4 months, tissue "Soleus", sex F, ambulatory, NovaSeq 6000, SRA SRX21373731, run SRR25647238 (ENA header `A00421:559:HCHHCDSX7:1`). So NASA copied the laboratory's label faithfully. The depositor's own count matrix (`GSE240909_20900R_raw_counts.txt.gz`, column `20900X10` = GSM7711936; `external/.../geo/`) shows the same abnormality: Adipoq 19,954 against peer median 238, Cfd 79,455 against 1,074, Acta1 19,701 against 258,527, Myh4 16,268 against 37,496. NASA's re-processing therefore did not create it, and no NASA-side mix-up of the run is involved; the problem arose before deposit.

## Method (including controls and error rate)
As in V2-A / `summary.md`. For OSD-949 additionally: GEO and ENA records, ENA read header. For OSD-563 additionally: technical read-composition metrics and the same-animal cross-check.

## Result (numbers)
**OSD-515 F7, F8, F9 (thymus, RR-23): CONFIRMED, stronger than "weaker".** Thymus fraction F7 0.14 (0.07-0.21), F8 0.10 (0.03-0.15), F9 0.16 (0.12-0.24); ordinary thymus in this study median 0.88. Composition: F7 lung 0.27, adipose 0.27, lymphoid 0.17, blood 0.14; F8 lung 0.37, adipose 0.32, blood 0.13; F9 adipose 0.52, lung 0.24. Raw counts F8: Cd3e 1,145 against median 7,199; Dntt 4,770 against 42,137. All three are male-type as recorded (Y-linked genes present, sum 115 to 200 CPM, Xist 0 to 0.1) and the same animals' other tissues are normal (liver 0.99 to 1.00, spleen 0.95 to 0.99, kidney 0.89 to 0.97, cerebellum 1.00, EDL/quadriceps/TA/soleus 0.96 to 1.00; adrenal of F7 is flagged like 8 of 30 adrenal samples of OSD-512, a fat-embedded gland). Three more samples of the same study exceed the bar: `GC_G7` (thymus 0.56, adipose 0.27), `VIV_V9` (thymus 0.37, adipose 0.36, lung 0.14), `VIV_V7` (lymphoid 0.33; tier 2). Effect (`checks/14_de_rerun.out`): flight vs ground control: 1,333 significant genes (my method) with all samples, 118 without F7-F9: 1,237 lost, 22 gained, no sign changes; NASA's table lists 3,947 for `(Ground Control)v(Space Flight)` and 1,181 of my 1,333 are in it. Flight vs vivarium: 991 vs 928 with 587 lost and 524 gained (more than half of the calls change).
**OSD-563 F1 (cerebellum, RR-10): NOT CONFIRMED.** Model: cerebellum/brain family 1.00; no foreign family above 0.01. The sample is female-type (Xist 197 CPM) as recorded (B6129SF2/J, female). Technical metrics: share of reads on mitochondrial, 7SK-like and rRNA-like genes 0.62 against 0.38 to 0.68 for the other nine samples of the study (cerebellum samples of all studies: median 0.45, 95th percentile 0.86), 57.8 million counts (study range 36 to 109 million). Raw counts are unremarkable. Same animal: hippocampus (OSD-564) 1.00, cerebrum (OSD-612) 1.00, lung (OSD-900) 0.99, all normal. Removing F1 from the flight-vs-ground contrast changes 4 of 15 significant genes of mine (3 lost, 1 gained) and NASA's table has 3 significant genes: no effect. If someone saw F1 as odd, it is a heavy-in-noncoding-RNA library like many others, not a tissue problem.
**OSD-949 GSM7711936 (soleus, AMPK knockout study): CONFIRMED, stronger than "weaker".** Fractions: adipose 0.76 (0.58-0.89), skeletal muscle 0.11 (0.07-0.17), lung 0.07. Raw counts: Adipoq 21,705 against median 262; Cfd 94,503 against 1,443; Acta1 23,660 against 314,150 (7.5%). Female-type (Xist 1,633 CPM), consistent with GEO "Sex: F". Nearest labelled references: white fat (r 0.77) and mammary fat pad (0.76); soleus class r 0.74. Two further samples of the study (`GSM7711950`, `GSM7711951`) have 11 to 12% adipose: below my bar (0.15), so not flagged. Effect: this sample is one of only two in the group "AMPKalpha mKO Female Normally Loaded Control", so for hindlimb-unloaded vs normally loaded (female mKO) the comparison is effectively 5 vs 1 after removal; 61 significant genes (my method) with it, 19 without (60 lost, 18 gained, one common): the contrast is unusable either way.

## Innocent explanations considered
- OSD-515: thymus next to heart/lung and fat: ordinary thymus samples of this study carry lung median 0.01 (90th percentile 0.06, maximum 0.07) and adipose median 0.02 (90th 0.11, maximum 0.12); F7 to F9 carry 24 to 37% lung and 27 to 52% fat, and their thymus fraction (0.10 to 0.16) is far below that of the study's unflagged samples (all 0.65 or more).
- OSD-563: nothing found to excuse or accuse; the only unusual feature is a mid-high share of non-coding reads that is within the range of the study and of all cerebellum samples.
- OSD-949: a soleus has a fat sheath and the knockout changes the tissue's composition; but 76% adipose with 7.5% of the usual Acta1 is not soleus, and the study's median muscle fraction is 0.997 (next lowest 0.83 and 0.86, the two 11-12% adipose samples).

## Verdict
OSD-515 F7, F8, F9: CONFIRMED (they are wrong-tissue samples, thymus 10 to 16%, not weak cases). OSD-563 F1: NOT CONFIRMED (tissue identity normal; no effect). OSD-949 GSM7711936: CONFIRMED (adipose 76%).

## Who appears to be wrong
OSD-515: laboratory/dissection stage; NASA label wrong for the samples; tables include them. OSD-949: the depositing laboratory (GEO label "Soleus" already wrong for this sample); NASA propagated it. OSD-563: nobody.

## Correction to request
OSD-515: flag `RR23_TMS_FLT_F7`, `..._F8`, `..._F9` as "not thymus (thymus 10-16%)" and `..._GC_G7`, `..._VIV_V9` as "contaminated (thymus 37-56%)", exclude the first three from the DE tables, re-run. OSD-949: flag `GSM7711936` as "not soleus (adipose 76%)", exclude from DE, tell the depositing laboratory (GEO GSE240909) to correct or annotate GSM7711936; NASA meanwhile flags it. OSD-563: no change.

## Five-minute check
OSD-515 RSEM counts file, rows ENSMUSG00000032093 (Cd3e) and ENSMUSG00000025014 (Dntt): F7, F8, F9 columns about 1,000 and 700 to 4,800 against 7,000 and 42,000 for ordinary samples. OSD-949 RSEM counts file, rows ENSMUSG00000022878 (Adipoq) and ENSMUSG00000061780 (Cfd): column `GSM7711936` 21,705 and 94,503 against 262 and 1,443 (medians).

## Confidence
High for OSD-515 and OSD-949; medium-high that OSD-563 F1 is fine (a tissue test cannot detect non-tissue faults such as a sample from a wrong animal of the same sex and tissue).

## Scripts and outputs
`checks/12_flags.py`, `14_de_rerun.py`, `17_crosscheck_animals.py`, `18_context_tables.py`, `21_gene_evidence.py`; `all_flags.csv`.

## Raw read headers (added after partial download)
OSD-949: `GSM7711936` = ENA run SRR25647238 (header `A00421:559:HCHHCDSX7:1`, 45,469 reads read) and a peer sample SRR25647239 (same header; 37,603 reads): same run. Exact 25-mer hits per 100,000 reads: Cfd 308 against 0, Adipoq 62 against 0, Acta1 95 against 1,492, Myh4 152 against 1,183 (peer). So the raw reads, the depositor's counts and NASA's counts agree. OSD-515 and OSD-563: headers not downloaded (tables and same-animal checks decide the verdict).
