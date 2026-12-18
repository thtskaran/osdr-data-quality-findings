# X1-I: three more animals recorded female with male-like Xist and no Y expression: M57 (OSD-202), F38 (OSD-720), F39 (OSD-881)

## Claim as given
Three further animals recorded as female have a male-like level of the female-specific transcript Xist and no Y-gene expression, like a set already known: `M57` in OSD-202, `F38` in OSD-720, `F39` in OSD-881.

## What I would see if it were false
Xist at the level of the other females of the same study (all other recorded females: OSD-202 at least 312 CPM, median 480; OSD-720 at least 94.6, median 121; OSD-881 at least 30.3, median 120) in processed and raw data.

## What NASA's record says today
Live 2026-12-18 14:31 UTC (`checks/live_check.out`); sex fields identical to local copies. All three recorded Female:
- OSD-202 `Mmus_C57-6J_BRN_HLU_IR_1mon_Rep2_M57` (brain; the whole 40-sample RNA-seq set is female; ISA `Characteristics[Sex]` Female for all 84 samples).
- OSD-720 `GSM8394999` = Source Name F38 (left ventricle; 30 F + 30 M).
- OSD-881 `GSM9055417` = Source Name F39 (right ventricle; 38 F + 38 M).

## What the original deposit and paper say
- GEO GSM8394999 (GSE272168) title F38: `Sex: female`, left ventricular tissue, gamma 100 cGy, normal diet; GEO GSM9055417 (GSE300189) title F39: `Sex: female`, right ventricle, gamma 100 cGy, RIN 5.7 (`external/.../geo/GSM8394999.txt`, `GSM9055417.txt`). OSD-202 has no GEO series (OSDR only); its paper (Int J Mol Sci 2019, PMID 31443374, doi 10.3390/ijms20174094): "Six-month-old, female C57BL/6J mice", so the whole study is female by design. Papers for OSD-720 (Sci Rep 2025, doi 10.1038/s41598-025-89815-2) and OSD-881 (npj Microgravity 2025, doi 10.1038/s41526-025-00506-8) use male and female mice; none mentions an anomalous animal.

## Method
Processed counts (`checks/rnaseq_sex.py`, `escape_check.py`, `escape_score.py`, outputs `escape_720.out`, `escape_881.out`, `escape_202.out`, `escape_score_*.out`); QC (`qc_focal.py/.out`); raw reads: R1 reads of the NASA fastq of the focal animal and of a female control in the same study (202: 560k reads; 720 and 881: 710k to 750k reads), blacklisted Xist and Y-gene k-mers (`rescan_big.tsv`); X-escape gametolog dosage score (Ddx3x, Kdm5c, Eif2s3x, Kdm6a: 0 = female mean, 1 = male mean). Controls: 3,349 NASA RNA-seq samples (X1-C).

## Result
| animal | recorded | Xist CPM (study females) | Y genes | raw reads Xist / Y (focal vs female control) | escape-gene score |
|---|---|---|---|---|---|
| M57 OSD-202 | F | 0.9 (513 +/- 148) | 0 | 1 / 0 vs 239 / 0 | z -1.3 vs females (no males in study) |
| F38 OSD-720 | F | 0.12 (128 +/- 27) | 0 | 0 / 0 (711k reads) vs 78 / 0 | 0.68 (F 0.02 +/- 0.41; M 1.00 +/- 0.30) |
| F39 OSD-881 | F | 1.15 (116 +/- 38) | 0 | 0 / 0 (747k reads) vs 12 / 0 (low-Xist control) | 1.48 (F 0.03 +/- 0.44; M 1.01 +/- 0.47) |
Xist absent in all three (males in OSD-720 and OSD-881 show at most 0.5 CPM); no Y-gene read in processed counts or raw reads (males of OSD-720 and OSD-881 show Ddx3y about 40 CPM and Eif2s3y 35 to 40 CPM). Other quality indicators are normal (OSD-202 M57 RIN 8.4; OSD-881 F39 RIN 5.7, study 3.6 to 9.1, median 6.6; 3'/5' coverage ratios inside study ranges), so degradation of a long transcript is not the explanation. The X-escape score of F39 (1.48) is the highest of 38 females and at male level; F38 (0.68) is in the upper tail of females but inside the female range; M57 is not informative.

## Innocent explanations considered
- Tumour or culture loss of Xist: not applicable (normal tissue).
- Tissue not expressing the marker: other females of the same tissue express Xist (and the same animals' tissue samples are not special).
- Platform without probes: RNA-seq; fine.
- Pooled/mixed: no Y at all, so not a male component.
- Sample swap inside the study: a swap with a male would bring Y genes; there is none. A swap with another female would bring Xist. So no named-sample exchange explains it.
- Biological: an X0 (Turner-like) female, which is viable in mice, has no Xist expression and no Y; F39 shows the single-X dosage in escape genes. This is the leading innocent explanation and would mean the record "female" is right.
- Recording error in paper/deposit: not shown; a male cannot be the source (no Y).

## Verdict
**CONFIRMED IN PART.** The observation is confirmed in processed and raw data for all three animals (Xist at male level, no Y genes). That the record is WRONG is not shown: the animals are not male, and an X0 female is compatible with every measurement (supported by escape-gene dosage for F39 only). It is an anomaly to flag, not a label to change.

## Who appears to be wrong
Nobody demonstrably; possibly nobody (X0 animal). If the animals are XX, the laboratory/sample handling.

## Correction to request
No change of `Sex`. Optional data-quality note for samples `Mmus_C57-6J_BRN_HLU_IR_1mon_Rep2_M57` (OSD-202), `GSM8394999` (OSD-720) and `GSM9055417` (OSD-881): "no Xist and no Y-linked expression; sex chromosome complement unconfirmed (possible X0 female)"; the depositing laboratories could genotype the stored DNA/tissue.

## Five-minute check
In each study's RSEM counts, filter Xist (ENSMUSG00000086503) and Ddx3y (ENSMUSG00000069045): the named sample has both at about zero; all other recorded females have Xist 30 CPM or more, males Ddx3y about 40 CPM and Xist below 1.

## Confidence
High for the observation, low for any claim that the record is wrong. Genotyping would settle it.

## Scripts and outputs
`checks/escape_check.py`, `escape_score.py`, `qc_focal.py`, `scan_remote.sh`, `queue_big2.tsv`, `rescan_all.py`, `rescan_big.tsv`, `raw_big_scan.tsv`, `all_rnaseq_sex.py`.
