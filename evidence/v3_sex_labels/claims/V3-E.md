# V3-E  "Nine studies with no recorded sex (six mouse, three human) contain both sexes by their genes; the record is incomplete"

## Claim as given
Nine studies with no recorded sex (six mouse, three human) contain both sexes by their genes, so the record is incomplete.

## What I would see if it were false
Those studies carry a sex for each sample somewhere in NASA's record (e.g. a Factor Value column), and the genes agree with it.

## What NASA's record says today
Live metadata (2026-12-18; `checks/21_live_sex.out`) for OSD-566, 719, 720, 825, 881, 949, 516, 539, 787 (and 689): the ISA sample table has no Characteristics[Sex] column but does have **Factor Value[Sex]** (Male/Female) for every sample (`checks/01b_isa_factor_sex.out`: 33 studies in the archive record sex only as a factor). The live values equal the local ones. `catalogue/samples.csv`/`studies.csv` (which read only the characteristic) show blank, which is where the "no recorded sex" impression comes from.

## What the original deposit and paper say
The papers/descriptions state the sexes: OSD-566/719 "24-week-old C57Bl/6J male and female mice" (6 + 6 each); OSD-720 "non-IR male and female (10 each)" and 30 + 30 mice; OSD-881 "30 males and 30 females"; OSD-825 "male/female 10/10" per diet group; OSD-949 "Female (n = 23) and male (n = 22)"; OSD-539 "three male (57-64) and three female (59-64) donors"; OSD-787 "2 males and 2 females per group" (4 healthy + 4 sarcopenia donors); OSD-516 has the factor for 77 samples (39 male, 38 female).

## Method
Sex genes as in V3-A; `22_scan_tables.out`, `25_summary_tables.out`.

## Result
| study | species | recorded (factor) M/F | called by genes F / M / other | agreement |
|---|---|---|---|---|
| OSD-566 adrenal | mouse | 6 / 6 | 5 F, 5 M, 2 mixed | 10 agree; samples 1 (rec F) and 8 (rec M) mixed (see V3-C) |
| OSD-719 blood | mouse | 6 / 6 | 7 F, 5 M | 5 contradictions (V3-A) |
| OSD-720 left ventricle | mouse | 30 / 30 | 29 F, 30 M, 1 no-signal | 59 agree; F38 no Y/no Xist (V3-B) |
| OSD-825 left ventricle | mouse | 20 / 20 | 20 F, 20 M | 40/40 agree |
| OSD-881 right ventricle | mouse | 38 / 38 | 37 F, 38 M, 1 no-signal | 75 agree; F39 (V3-B) |
| OSD-949 soleus | mouse | 15 / 15 | 15 F, 14 M, 1 ambiguous | 29 agree; one male has ~14% female-level Xist |
| OSD-516 kidney chip | human | 39 / 38 | 37 F, 37 M, 3 ambiguous | 72 agree, 2 contradictions, 3 undeterminable |
| OSD-539 cartilage | human | 9 / 9 | 6 F, 12 M | 3 contradictions: ScADR4a-c (recorded female) are male |
| OSD-787 muscle chip | human | 4 / 4 | 4 F, 4 M | 8/8 agree |
So all nine studies do contain both sexes by their genes (the claim's observation is right), the sexes ARE recorded (as a Factor), and for 6 of 9 studies they match every sample; for three (719, 516, 539) some samples contradict the genes.
Genuinely unrecorded (neither characteristic nor factor) AND both sexes by genes: **OSD-432** (mouse radiation-induced thymic lymphomas, 129/Sv, GSE71975, Agilent GPL10787: 20 female-like, 20 male-like; tumours, so Y/Xist status can also reflect tumour chromosome changes; the GEO record gives no sex) and **OSD-813** (mouse placenta; 15 female-like, 2 male-like, 10 mixed: placenta mixes maternal and fetal tissue, so "mixed" is expected; no sex value for the dams/fetuses in the record). Sex values to add for OSD-432 cannot be taken from the record; they would have to come from the authors (PMID 26575021). OSD-577 (HUVEC cells): both Xist and Y genes are detected in all 74 libraries (consistent with pooled-donor or mixed cells; sex not applicable). OSD-936, 940, 993, 1010 and several other unrecorded cell-culture studies are called as a single sex by their genes (no contrast, nothing to add; values are in `sex_calls.csv`).

## Innocent explanations considered
Sex recorded as an experimental factor is a legitimate ISA choice (the studies are about sex differences). The deficiency is in the catalogue/export, not in NASA's ISA record; the repository's per-sample "characteristic" field is empty for these, which a user filtering on Characteristics[Sex] will miss.

## Verdict
**NOT CONFIRMED as stated** (the record is not incomplete: the nine studies record sex as Factor Value[Sex] and the papers state the sexes). **CONFIRMED IN PART**: (a) sex is missing from the Characteristics column for these nine (and 24 other) studies, which breaks tools that read only that column (the local catalogue does); (b) in three of the nine (719, 516, 539) the recorded factor contradicts the genes for 10 samples; (c) two other studies (OSD-432, OSD-813) really have no recorded sex.

## Who appears to be wrong
For (a) NASA's metadata design (sex as factor only) / the catalogue's reader; for (b) the deposit or NASA's table (see V3-A); for (c) the deposit.

## Correction to request
Add `Characteristics[Sex]` (copy from the Factor Value) for the 33 factor-only studies (nine named here), or document the convention. For OSD-432 add sex per sample from the authors; the gene-based calls are in `../sex_calls.csv` (rows with `recorded_sex` empty) as supporting evidence only.

## Five-minute check
Open `s_OSD-720.txt` in a spreadsheet: there is no column Characteristics[Sex], but column Factor Value[Sex] exists, filled Male/Female.

## Confidence
High for the factor finding (read in local and live metadata); high that OSD-432 has no sex in ISA/GEO text I read (ISA grep, GEO sample titles/characteristics: strain, genotype, treatment only).

## Scripts and outputs
`checks/01b_isa_factor_sex.*`, `22_scan_tables.*`, `25_summary_tables.*`, `21_live_sex.*`.
