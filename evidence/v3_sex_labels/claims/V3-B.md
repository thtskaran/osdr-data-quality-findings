# V3-B  "Female-labelled animals with male-like Xist and no Y genes: loss of one X, not a labelling error"

## Claim as given
Several animals recorded female show male-like Xist and no Y-gene expression in every tissue, read as a biological exception (single X) and not a labelling error: LAR GC 9 (OSD-243..248); G1 (OSD-240, 241); GR19, GR36 (OSD-253); M46, M54 (OSD-272, 273); BI17 (OSD-379); a mammary sample in OSD-80.

## What I would see if it were false
(a) A male whose Y genes are silent would be impossible: some Y genes would show reads or the animal would carry other male features. (b) If it were a swapped/mislabelled male, Y genes would be present. (c) A technically failed Xist measurement in an ordinary XX female would leave X-linked "escape" genes at the normal XX level (about 1.7-1.9 times the male level), not halved. (d) A one-tissue artefact would not repeat in all tissues of the animal.

## What NASA's record says today
All listed animals are Characteristics[Sex] = Female in the live service (queried 2026-12-18; identical to local, 0 differences; `checks/21_live_sex.out`). Strains: BALB/c (G1), C57BL/6NTac (LAR GC 9), C57BL/6J (M46, M54, M57), BALB/cAnNTac (BI17); GR19/GR36 strain empty.

## What the original deposit and paper say
Not read for sex statements beyond ISA; no source I found describes any of these animals as XO. The animals are mission/ground-control females whose sex came from the study design.

## Method
(`checks/14`, `15`, `17`, `26`, `27`; `../sex_calls.csv`.) Y genes: Ddx3y, Eif2s3y, Kdm5d, Uty (mouse RNA-seq CPM, all four = 0.00-0.17 CPM in each case; the same genes are 20-140 CPM in same-tissue males; libraries 13.6-102 M reads, so zero is informative). Xist vs same-tissue references (Y-positive males: tissue medians 0.03-1.2 CPM; XX females: 20 to 3,800 CPM depending on tissue). X-escapee dosage: CPM of Kdm6a, Kdm5c, Eif2s3x, Ddx3x relative to the median of same-study, same-tissue XX females. Reference XX:XY ratio in 7 study+tissue groups with both sexes: Kdm6a 1.78, Kdm5c 1.64, Eif2s3x 1.80, Ddx3x 1.39 (mean). One X (XO) predicts, relative to XX, about 1/1.78 = 0.56, 0.61, 0.56, 0.72 (partial escape); an XX female with a failed Xist call predicts about 1.0; an XY male predicts Y-gene reads. Selection: every Y-negative sample with Xist below 4.28 log2CPM (19 CPM) labelled female (`14_mouse_xist_reference.out`, 52 samples listed).

## Result
Animals found (all recorded female, Y genes ~0, Xist 0.00-5.9 CPM; same-tissue XX peers median in brackets):
| animal | study: tissue: Xist CPM [peer median] | tissues |
|---|---|---|
| LAR GC 9 (C57BL/6NTac) | OSD-243 dorsal skin 5.9 [3219]; 244 thymus 0.28 [3815]; 245 liver 0.26 [1024]; 246 spleen 3.0 [4029]; 247 colon 3.1 [1260]; 248 lung 0.92 [2184] | 6 of 6 tissues in RNA-seq (OSD-249 is feces, not RNA-seq) |
| G1 / GC1-LAR (BALB/c) | OSD-240 dorsal skin 0.46 [1738]; OSD-241 femoral skin 0.48 [1818] | 2 of 2 |
| GCRerun_19, GCRerun_36 | OSD-253 kidney 0.04, 0.08 [393] | one tissue exists |
| M46 | OSD-272 spleen 1.68 [2660]; 273 liver 2.21 [508]; 274 soleus 0.04 [49] | 3 of 3 |
| M54 | OSD-272 spleen 0.15; 273 liver 0.52; 274 soleus 0.00 | 3 of 3 |
| BL_ISS_17 / BI17 | OSD-379 liver 3.36 [618] | one RNA-seq tissue |
| NEW: M57 (C57BL/6J) | OSD-202 brain 0.88 [482] | one tissue |
| NEW: F38 | OSD-720 left ventricle 0.12 [121] (sex recorded as Factor Value) | one |
| NEW: F39 | OSD-881 right ventricle 1.15 [121] (Factor Value) | one |
| OSD-80 mammary sample Mmus_BAL-JL_MG_Hi-LET_30cGy_12wk_Rep3 (array) | Xist probe 10606178 6.63 log2 vs 11.00-11.59 in the other 36 (27x lower); Y probes at the floor (2.2-2.7, same as females) | one |
Escapee dosage (18 samples from 9 animals, medians; `26_dosage_medians.out`): Kdm6a 0.54 (IQR 0.44-0.61), Kdm5c 0.74 (0.57-0.84), Eif2s3x 0.64 (0.59-0.78), Ddx3x 0.84 (0.76-1.04) of XX peers: close to the one-X prediction (0.56, 0.61, 0.56, 0.72) and far from 1.0. F38/F39: Kdm6a 0.59/0.35, Kdm5c 0.67/0.25, Eif2s3x 0.67/0.40 (F39 low in everything, so weaker). OSD-80 sample: Kdm6a 0.57x, Kdm5c 0.72x, Ddx3x 0.98x of the other 36 (array). Not XO-like despite low Xist: RRRM-2 samples GO14, FO12, BO19, GO15, VO12 (OSD-561, 562, 580) have Xist 10-18 CPM and all X genes at 0.1-0.45 of peers (sample-wide low expression); and all 12 females of OSD-419 (gastrocnemius, RR1) have Xist 5-13 CPM but also Kdm6a 0.27, Kdm5c 0.20, Eif2s3x 0.08, Ddx3x 0.24 of other gastrocnemius females (libraries are different, not XO).
Numbers of animals: female-labelled RNA-seq animals (approx. key = study + source name; the same animal in several tissue studies is counted once per study) 2,128 study-animal units, about 900-1,100 distinct animals plus ~36 arrays; XO-like animals 10 in RNA-seq (LAR GC 9, G1, GR19, GR36, M46, M54, BI17, M57, F38, F39) plus the OSD-80 mammary array animal = 11. Rate ~1.0% (11 / ~1,100; exact Poisson 95% interval for 10-11 events in ~1,100 animals about 0.5-1.8%). The denominator is approximate (heuristic animal key).
Same-run check (G1): OSD-240 and OSD-241 libraries (all 28 headers read) share flowcell HFY5YDSXX lane 1; LAR GC 9: not read.

## Innocent explanations considered
- Male with silenced/undetected Y: rejected. Four Y genes at 0.00-0.17 CPM in libraries of 13-102 M reads where males show 20-140 CPM, in every tissue of three animals (LAR GC 9: 6 tissues; M46, M54: 3 each); Y genes are not silenced in male somatic tissue. A male lacking the Y genes is the same genotype as XO.
- Sample swap: rejected for the multi-tissue animals (every tissue of an animal agrees) and no male sample can supply zero Y reads. For single-tissue animals (GR19, GR36, BI17, M57, F38, F39) a swap with another XO/Xist-low female is the only swap that fits, which is as unlikely as the event itself.
- XX female with failed Xist expression: contradicted by halved escapee dosage (0.54-0.74 vs 1.0). Xist promoter variants: not tested at sequence level; mice of three strains (BALB/c, C57BL/6J, C57BL/6NTac) are involved, so a single strain-specific variant is not supported. XX with Xist loss would also be expected to show X-linked gene dysregulation (not examined).
- Very young age: Y genes are expressed in male somatic tissue at all postnatal ages; G1 was 30 weeks old (ISA); ages of the others were not checked, and no age explains absent Y genes.
- Technical dropout: no; all samples have normal libraries; Xist and Y both low in several tissues independently prepared.
- Cell contamination/mixing with a male: would give Y reads; none.
- Raw-read heterozygosity/coverage: not done (inbred strains, no variants; RNA coverage is not a copy-number measure under X-inactivation; no DNA data).
Conclusion on cause: single X (XO, 39,X) is the explanation that fits all three independent observations (Y absent, Xist absent, escapee genes about one-half). It is NOT possible to exclude, from RNA, an XX animal with a Xist defect plus other genes, but that is not supported.

## Rate against published frequency
I could not find a primary source for a spontaneous XO frequency in laboratory colonies. What I read/saw: (1) Hunt P.A. 1991 Development 111:1137 (abstract/secondary summary; full text blocked, HTTP 403): XO females at very low frequency (about 1%) in a Y*-rearrangement system on C57BL/6J, not a spontaneous rate. (2) PMC7473787 (Mus XO breeding paper): says explicitly it gives no spontaneous frequency; only XO from deliberate crosses (about 20% of female pups from XO mothers x C3H; 2.3-4.4% in later backcrosses). (3) Burgoyne & Evans 2000 (Cytogenet Cell Genet 91:57): about 19% of daughters of XPaf males are XO (not spontaneous). So the observed ~1% (0.5-1.8%) in this archive is of the same order as the only "about 1%" figure I found, but that figure is from a system known to generate XO, so I cannot say whether 1% is high or normal for a spontaneous rate. If the true spontaneous rate is much lower (tenths of a percent), a colony carrying an X-linked non-disjunction variant (Paf-like) or a vendor-batch effect would be the next hypotheses; the animals come from four unrelated projects/vendors (Taconic BALB/c, C57BL/6NTac, Jackson C57BL/6J), which argues against one batch.

## Verdict
**CONFIRMED IN PART.** Pattern confirmed for every named animal: female-labelled, no Y, male-level Xist. "Every tissue of the animal" holds for the three animals that have several tissues (LAR GC 9, M46, M54) and G1 (2); the others have a single tissue. The XO explanation is supported by X-escapee dosage (new test) and is the best fit; it is not proven (no karyotype). Extra animals not in the claim: M57 (OSD-202), F38 (OSD-720), F39 (OSD-881). Not an error of the record: no correction of the sex value is needed.

## Who appears to be wrong
Nobody (biological exception), but the record gives no way to know. 

## Correction to request
None to the Sex field. Optional curator flag: "Y-chromosome genes absent and Xist at male level in all tissues sequenced: probable X0 female" on OSD-243..248, 240, 241, 253, 272-274, 379, 202, 720, 881, 80, so analysts do not treat them as ordinary XX controls (they would, e.g., bias a sex-term or X-chromosome analysis). The lab could confirm by karyotype/DNA.

## Five-minute check
OSD-245 `GLDS-245_rna_seq_Normalized_Counts_GLbulkRNAseq.csv` (liver): column ..._Rep7_G9: Xist (ENSMUSG00000086503) about 0 while the other ~57 females have thousands; Ddx3y (ENSMUSG00000069045) 0 (males of that tissue elsewhere: tens).

## Confidence
High that the animals lack Y genes and Xist; medium-high for XO. Raise by: karyotype/DNA, or DNA-read coverage of X vs autosomes from the lab's tissue.

## Scripts and outputs
`checks/14_mouse_xist_reference.*`, `15_mixed_candidates.*`, `17_xo_dosage_animals.*`, `26_dosage_medians.*`, `27_f38_f39.*`, `23_osd160_80.*`, `21_live_sex.*`.
