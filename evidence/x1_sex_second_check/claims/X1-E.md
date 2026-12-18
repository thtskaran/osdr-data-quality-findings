# X1-E: OSD-148 (lung, K-ras LA1 mice): GSM1036010 contradicts its recorded sex

## Claim as given
OSD-148: sample GSM1036010 contradicts its recorded sex (the first checker had only medium confidence).

## What I would see if it were false
GSM1036010 would look like the 19 other females: Xist probes high (log2 1.4 to 3.6 above background), Y probes at background.

## What NASA's record says today
- Live 2026-12-18 14:31 UTC (`checks/live_check.out`); ISA zip date_updated 2024-08-27; no processed expression table exists in NASA's OSD-148 folder (`data/OSD-148/` holds only ISA files and an array design file), so NASA's record of the sex is only `Factor Value[Sex]` in `s_OSD-148.txt`: GSM1036010 = Female (ISA study file has 42 sample rows: 20 Female, 22 Male).

## What the original deposit and paper say
- GEO GSE42233, platform GPL6887 (Illumina MouseWG-6 v2). GSM1036010 (title 5355441026_B): `Sex: F`, strain 129S2 K-rasLA1, lung left lobe, "1.0Gy x 1 56Fe Irradiated". GEO and NASA agree for all 42 arrays (0 differences; `checks/osd148_illumina.out`).
- Paper (Clin Cancer Res 2014, PMID 24486591, doi 10.1158/1078-0432.CCR-13-2589): "Male and female K-ras LA1 mice", no per-array sex table in the text I could read.

## Method
Authors' non-normalised probe summary `GSE42233_non-normalized.txt.gz` (AVG_Signal and detection p) for all 42 arrays; probe symbols from GPL6887 annotation. log2 signal per probe centred on each array's median, then quantile-normalised for the whole-array score. Xist probes: ILMN_3123341, ILMN_1224091, ILMN_3022688, ILMN_2475156. Informative Y probes: ILMN_2899599 (Ddx3y), ILMN_1241001 (Eif2s3y), ILMN_1224210 (Kdm5d), ILMN_2907351 (Uty); the other Y probes do not separate the sexes on this platform. Scripts `checks/osd148_illumina.py`, `checks/osd148_probes_and_fraction.py`. Validation: the 41 other arrays (19 female, 22 male; GEO and NASA labels identical): the Xist-minus-Y gap sign agrees with the label in 41 of 41 (error rate 0 of 41; Xist probes alone separate them with no overlap).

## Result
- Xist probes (log2 above median): GSM1036010 = -0.05, -0.32, -0.21, -0.31 for the four probes; the 19 other females 1.40 +/- 0.47, 3.41 +/- 0.43, 2.45 +/- 0.43, 3.58 +/- 0.42 (z of -3.1, -8.7, -6.2, -9.3); males -0.07 to -0.30. So the array is Xist-negative at male level.
- Y probes: Ddx3y ILMN_2899599 2.74 (females 1.03 +/- 0.38, males 4.13 +/- 0.46: between, z +4.5 / -3.0); Eif2s3y ILMN_1241001 0.34 (females -0.26 +/- 0.11, males 2.20 +/- 0.30: female-like); Kdm5d ILMN_1224210 -0.22 (females -0.19, males 0.39: female-like); Uty ILMN_2907351 0.17 (females 0.18, males 0.38).
- Whole-array sex score (0 = mean female, 1 = mean male, leave-one-out): 0.28 (females 0.16 +/- 0.35; males 0.86 +/- 0.43): inside the female range.
Overall: Xist absent (strongly contradicts XX female), but Y genes not convincingly present (mostly female-like). The array is neither a clear male nor a clear female.

## Innocent explanations considered
- Tissue/ tumour loss: whole lung, but K-ras tumours are present; loss of Xist in tumour cells would not lower Xist in a whole-lung mix to nothing when other lung cells express it in the other 19 females.
- X0 (monosomy X) female: gives no Xist and no Y, matches this pattern; cannot be excluded from expression data.
- Male with weak Y signal: Eif2s3y and Kdm5d probes would be clearly elevated in a male (males 2.20 and 0.39); here they are at female level, so a male is unlikely.
- Platform: Y probes have low dynamic range, and Xist is a very robust marker; the Xist result stands.
- Sample swap: no other female-labelled array is male-like and no male-labelled array is female-like (41 of 41 concordant), so a swap with a named sample is excluded.

## Verdict
**CONFIRMED IN PART**: the array is Xist-null (so it contradicts "female with normal X inactivation") but Y-negative, so a "male" label correction is not justified. It is an unexplained anomalous array (possible X0 or failed Xist signal, or a poor/atypical sample). Not a swap.

## Who appears to be wrong
Cannot be assigned: record (Female) may be correct for an X0 animal; the deposit and NASA agree.

## Correction to request
No change of value. At most a quality note on GSM1036010: "Xist not detected (all 4 probes at male level), Y-linked probes not elevated; sex/karyotype uncertain." The depositing laboratory (UT Southwestern) could genotype the stored tissue or check the animal sheet.

## Five-minute check
Open GSE42233 on GEO, series matrix; filter Xist probes ILMN_1224091 and ILMN_2475156; the sample titled 5355441026_B (GSM1036010) has the same low value as the males while 19 other `Sex: F` samples are 6 to 10 times higher in linear terms.

## Confidence
Medium (as the first checker said). Xist result is high confidence; interpretation is not. What would raise it: lab genotyping.

## Scripts and outputs
`checks/osd148_illumina.py/.out` (`osd148_calls.tsv`), `osd148_probes_and_fraction.py/.out` (`osd148_fraction.tsv`).
