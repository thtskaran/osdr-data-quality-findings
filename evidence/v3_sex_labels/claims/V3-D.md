# V3-D  OSD-160 (4T1 tumour model, female): "low Xist and low Y genes, expected for a tumour cell line"

## Claim as given
OSD-160 (female-labelled tumour model) shows low Xist and low Y genes, read as expected behaviour of a tumour cell line and not an error.

## What I would see if it were false
Either (a) normal female-like Xist (high) in the tumours, or (b) male-like Y genes in some tumours.

## What NASA's record says today
OSD-160 "Gene expression data from 4T1 irradiated tumors treated with TGFbeta blockade", BALB/c, 4T1 tumour, Characteristics[Sex] = Female for all 12 samples (live 2026-12-18, identical; files date_updated 2024-08-01). Table: `GLDS-160_array_normalized_expression_probeset_GLmicroarray.csv` (Affymetrix Mouse 430 2.0, 45,101 probe sets).

## What the original deposit and paper say
GEO series for these 4T1 tumours (accession not opened; GEO returned HTTP 500 for GSM1499565 at the time). Paper PMID 25858148 (Cancer Res 2015) was not read for per-sample sex.

## Method
Probe-level log2 values of Xist, Tsix, Ddx3y, Eif2s3y, Kdm5d, Uty and X escapees for each sample (`23_osd160_80.out`) plus percentile ranks (`07`, `12`).

## Result
11 of 12 tumours: Xist probes 1427262_at 8.55-9.46 and 1436936_s_at 10.85-11.86 log2 (rank 0.94-0.97, i.e. high); Y genes at the array floor (Ddx3y 1426438_at 3.13-3.66; Eif2s3y 1417210_at 3.35-3.62; Kdm5d 1424903_at 3.27-3.68; Uty 1426598_at 3.68-3.92). That is a normal female pattern, not "low Xist".
1 of 12 (GSM1499565, `Mmus_BAL-TAL_4T1-Tumor_shamIR_IsoCTRL_Rep1`): Xist 3.70 and 6.36 log2 (about 35-45x lower), and Y genes at male level (Ddx3y 8.90, 6.87, 8.18; Eif2s3y 8.22; Uty 6.63; Kdm5d 6.26, i.e. 5.5, 3.0 and 4.5 log2 above the others; on this chip males sit at ~9.4 for Ddx3y 1426438_at, from other studies). Its overall transcriptome is unremarkable (r = 0.985 vs 0.986 among the others; median 5.95 vs 5.97), so it is a tumour-type sample, not a failed array.

## Innocent explanations considered
- Tumour cell line lost Xist and Y: this would affect all samples that derive from the same cell line, not 1 of 12, and a female line cannot gain Y genes.
- Host stroma contribution: the host is a BALB/c female, stroma would add Xist, not Y.
- Probe noise: four Y genes (six probes) and two Xist probes all point the same direction.
- A male host mouse (4T1 grows in males too) or a mislabelled/swapped tumour: both fit; public data cannot tell.

## Verdict
The claim as stated is **NOT CONFIRMED**: the tumours are not "low Xist, low Y"; 11 of 12 are clean female. But one sample, GSM1499565, is **CONFIRMED** as contradicting the recorded sex (male-like), a finding not in the claim.

## Who appears to be wrong
The sample's origin (laboratory or GEO deposit); NASA copied it. Not NASA processing.

## Correction to request
Flag `Mmus_BAL-TAL_4T1-Tumor_shamIR_IsoCTRL_Rep1` (GSM1499565): "Sex genes indicate a male host/sample; recorded Female". Ask the depositors which animal. No value can be corrected from public data.

## Five-minute check
Open the normalized-expression CSV; filter SYMBOL = Xist and Ddx3y; compare the column `..._shamIR_IsoCTRL_Rep1` with the 11 others (Xist ~9-11 vs 3.7-6.4; Ddx3y 8.9 vs ~3.3).

## Confidence
High (6 Y probes + 2 Xist probes). Would be raised by the GEO sample description/animal ID.

## Scripts and outputs
`checks/23_osd160_80.py/.out`, `checks/07`, `12`.
