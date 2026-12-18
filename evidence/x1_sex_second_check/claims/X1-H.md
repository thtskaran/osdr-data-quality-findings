# X1-H: OSD-432 (thymic lymphomas): no sex recorded; genes show about 20 female-like and 20 male-like

## Claim as given
OSD-432 has no sex recorded anywhere, and by its genes contains about 20 female-like and 20 male-like samples.

## What I would see if it were false
A sex field somewhere in NASA's ISA files, GEO sample records or the paper; or sex genes that do not separate the 40 arrays into two groups.

## What NASA's record says today
- Live look 2026-12-18 14:31 UTC (`checks/live_check.out`): `meta/432` has 40 samples and no sex characteristic/factor; identical to local copy (0 differences). ISA zip date_updated 2024-07-10.
- Local ISA files `data/OSD-432/OSD-432_metadata_GLDS-432-ISA/s_`, `a_`, `i_*.txt`: no occurrence of sex, gender, male, female (`checks/osd432_sex.out`). Factors are Genotype, Ionizing Radiation, Treatment only.

## What the original deposit and paper say
- GEO GSE71975 (40 samples, series matrix header lines): no sex/gender/male/female line (`checks/osd432_sex.out`, first line).
- Paper (Oncotarget 2015, doi 10.18632/oncotarget.6328, PMC4792592, text in external/.../papers/fbxw7.xml): no sentence mentioning male, female, sex or gender (grep `checks/paper_grep.py`). Mice: 129/Sv, p53+/- and p53+/-Fbxw7+/-; sex is not given anywhere I could read.

## Method
Authors' two-colour log2 ratios (GEO series matrix) with probe-to-gene mapping from the platform annotation file shipped in NASA's record. Xist probes (A_52_P113537, A_52_P300376) and Y probes (Ddx3y, Eif2s3y, Kdm5d, Uty, Zfy1, Zfy2) averaged per array. Script `checks/osd432_sex.py`, output `checks/osd432_sex.out`, `checks/osd432_calls.tsv`. Method validation: same marker logic on mouse arrays of known sex in OSD-61 (6 males), OSD-87 (6 females), OSD-153 (17 females) (checks/all_array_summary.out: 0 discordances in 14 array studies of recorded sex). Raw Agilent feature files were not downloaded because the series matrix values are the authors' own processing of them and the separation is large.

## Result
Clear bimodality, no intermediate array (log2 ratios to the authors' reference): 20 arrays with Xist 0.8 to 7.2, Y-gene mean -1.4 to -0.2 (Ddx3y -3.3 to -2.5, Eif2s3y -5.1 to -2.2); 20 arrays with Xist -2.1 to -1.0, Y-gene mean 0.6 to 3.9 (Ddx3y 2.5 to 7.6, Eif2s3y 2.2 to 7.9).
- 20 female-like: GSM1848842, 843, 845, 850, 851, 853, 854, 855, 856, 857, 858, 859, 860, 861, 862, 863, 865, 870, 871, 874.
- 20 male-like: GSM1848844, 846, 847, 848, 849, 852, 864, 866, 867, 868, 869, 872, 873, 875, 876, 877, 878, 879, 880, 881.
Weakest female calls: GSM1848842 (Xist 1.2), GSM1848850 (0.8), GSM1848863 (1.9): Xist low but Y absent (Ddx3y -2.5 to -2.8), so not male.

## Innocent explanations considered
- Tumour loss of Xist in female lymphomas: possible (cancer cells can lose the inactive X marker), which is why three female calls rest on Y absence as well; no Y gene is expressed in them, so they are not male. Tumour loss of Y in male lymphomas: would make males look "none/female"; none of the 20 male-like arrays has Y absent, and none of the 20 female-like arrays has Y expression, so no loss event is visible.
- Mixed or pooled: no array has both signals.

## Verdict
**CONFIRMED**: no sex is recorded in NASA, GEO or the paper; the genes split the 40 arrays exactly 20 female-like and 20 male-like (the numbers match the claim).

## Who appears to be wrong
Nobody has recorded anything wrong; the metadata are incomplete (missing field) in the original deposit and therefore in NASA's record.

## Correction to request
Not a change of a value: a missing field. NASA could add `Characteristics[Sex]` to `s_OSD-432.txt` with the gene-inferred value clearly flagged as inferred (not authoritative), or add a study note "sex not recorded by the submitters; expression of Xist and Y-linked genes indicates 20 female-like and 20 male-like tumours (list)". The depositors (Oncotarget authors, Fbxw7 laboratory) could supply true sexes; the list by array is in `checks/osd432_calls.tsv`.

## Five-minute check
Open `s_OSD-432.txt`: no sex column. Open GSE71975 on GEO: no sex in any sample. In the GEO series matrix (or Agilent files) compare the Xist probe A_52_P113537 and Ddx3y probe A_51_P402994 across the 40 arrays: two groups of 20.

## Confidence
High that sex is unrecorded and that two sexes are present in 20/20 (three low-Xist females rest on Y absence). What would raise it: the lab's animal sheets.

## Scripts and outputs
`checks/osd432_sex.py`, `osd432_sex.out`, `osd432_calls.tsv`, `live_check.py/.out`.
