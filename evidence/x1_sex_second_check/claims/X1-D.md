# X1-D: OSD-160 (4T1 tumours, recorded female): GSM1499565 male-like, the other eleven clearly female

## Claim as given
OSD-160 (a mouse tumour model recorded as female): sample GSM1499565 is male-like, while the other eleven tumours are clearly female.

## What I would see if it were false
All 12 arrays with high Xist and no Y-gene signal, in NASA's table and in the raw CEL files.

## What NASA's record says today
- Live 2026-12-18 14:31 UTC: `meta/160` and `files/160` (ISA zip date_updated 2024-08-01), sex field identical to local copy (see checks/live_check.out). `s_OSD-160.txt` `Characteristics[Sex]` = Female for all 12 samples. NASA sample name `Mmus_BAL-TAL_4T1-Tumor_shamIR_IsoCTRL_Rep1` = GEO GSM1499565 (via `a_OSD-160_...txt`, Hybridization Assay Name GSM1499565).

## What the original deposit and paper say
- GEO GSE61208 (GSM1499565 to 1499576, Affymetrix Mouse430_2), CEL files `GSM1499565_Isotype_control_mouse_1.CEL.gz` etc. GEO sample record GSM1499565 itself says `gender: Female`, `strain: Balb/C`, `tissue: 4T1 tumor`, source 'Flank tumor 22 days after 4T1 implantation' (external/.../geo/GSM1499565.txt); the paper states: "Six weeks old BALB/c female mice from Taconic" (Vanpouille-Box et al., Cancer Res 2015, doi 10.1158/0008-5472.CAN-14-3511, PMC4522159; `external/.../papers/tgfb.xml`). So NASA's record 'Female' is identical to GEO's and to the paper.

## Method
1. NASA's normalised probeset table (`checks/all_array_sex.py`, and the probeset values listed in `checks/osd160_cel.out`).
2. The ORIGINAL CEL files of all 12 arrays (binary v4) parsed in plain Python (`checks/osd160_cel.py`): PM intensities for all sex-marker probesets located with the Bioconductor `mouse4302probe` x/y table (cell index = y*1002 + x, orientation validated: raw-vs-NASA correlation across arrays r = 0.97 to 0.99 for Xist 1436936_s_at, Ddx3y 1426438_at, Eif2s3y 1417210_at, Ddx3y 1452077_at). Median log2 PM minus array median.
3. Controls on the same platform (NASA tables): OSD-61 (6 males, Mouse430_2) and OSD-87/OSD-153 (6 + 17 females, Mouse430_2).
4. Similarity of the rest of the profile to the other 11 arrays (`checks/osd160_similarity.py`).

## Result
Raw CEL (log2 PM above array median; `checks/osd160_cel.out`, `osd160_cel_probesets.tsv`):
| probeset | GSM1499565 | the other 11 arrays |
|---|---|---|
| Xist 1436936_s_at | -0.2 | 3.0 to 4.6 |
| Xist 1427262_at | -0.7 | 1.3 to 2.8 |
| Ddx3y 1426438_at | +1.8 | -1.1 to -0.6 |
| Eif2s3y 1417210_at | +1.3 | -1.0 to -0.7 |
| Uty 1426598_at | +0.5 | -0.8 to -0.5 |
| Kdm5d 1424903_at | +0.4 | -0.9 to -0.6 |
NASA processed values (log2): Ddx3y 1426438_at 8.90 (others 3.1 to 3.7), Eif2s3y 8.22, Kdm5d 6.26, Xist 1436936_s_at 6.36 (others 10.8 to 11.9; male controls OSD-61: 4.3 to 4.8; male Ddx3y 9.5 to 10.1, Eif2s3y 9.1 to 9.8, Kdm5d 6.7 to 7.1). So the Y genes are at about 90 percent of male-control level and Xist at about 4 percent of the female tumours (6.4 vs 11.4; unexpressed baseline ~4.5).
The other 11 arrays: Xist high, no Y signal, all consistent with female.
Rest of expression: GSM1499565 correlates with the others as well as they correlate with each other (mean r 0.986 vs 0.986, sex genes removed); its top up-regulated genes are keratinocyte/skin and mast-cell genes (Krt6a/6b, Krtdap, Dsc1/3, Dmkn, Sprr1b, Mcpt1) and down-regulated granzymes (Gzmd/e/f/g): extra skin/stroma, fewer immune cells.

## Innocent explanations considered
- Tumour loss of Y or Xist expression: cannot produce Y expression in a tumour from a female mouse; 4T1 cells are female-derived and express Xist in the other 11 tumours. Loss of Xist alone (cells) would not give 90 percent of male Y signal.
- Tissue not expressing the marker: both marker families are expressed in all other arrays.
- Platform without usable probes: no, same probes give clean results in 11 arrays and male controls.
- Pooled/mixture: a tumour grown in a male host would still contain 4T1 (female) cells and Xist; here Xist is nearly absent and Y near male-level, so the RNA is almost entirely male-derived.
- Sample swap inside the study: no other array in the study is male-like, so a swap with a named sample is impossible (no female sample missing a female partner).
- Recording error in the paper/deposit: possible (this animal or specimen was male, or the array belongs to another experiment); cannot be tested.

## Verdict
**CONFIRMED**: GSM1499565 (NASA sample `Mmus_BAL-TAL_4T1-Tumor_shamIR_IsoCTRL_Rep1`) is male-like from raw CEL data; the other 11 arrays are female.

## Who appears to be wrong
Original deposit/laboratory (the specimen behind this array is male-derived or mixed up); NASA recorded Female consistently with the paper.

## Correction to request
`s_OSD-160.txt`, row `GSM1499565 1` / sample `Mmus_BAL-TAL_4T1-Tumor_shamIR_IsoCTRL_Rep1`, `Characteristics[Sex]`: currently Female. The correct value cannot be proven from public data (the evidence says the RNA on that array is male-derived). Request: add a flag/comment on this sample ("expression of Xist/Y genes indicates male-derived RNA, inconsistent with female BALB/c design; query sent to depositors") and ask the corresponding author of the paper which specimen this array is. Differential-expression results of the study use this array in the sham-irradiated isotype group (n=3 -> 2 if excluded).

## Five-minute check
Open `GLDS-160_array_normalized_expression_probeset_GLmicroarray.csv`; filter SYMBOL = Xist (1436936_s_at) and Ddx3y (1426438_at). Column `Mmus_BAL-TAL_4T1-Tumor_shamIR_IsoCTRL_Rep1`: Xist 6.4, Ddx3y 8.9. Every other column: Xist 10.8 to 11.9, Ddx3y 3.1 to 3.7.

## Confidence
High (raw CEL and processed agree; clean positive controls on the same platform). Raise: the authors' specimen log.

## Scripts and outputs
`checks/osd160_cel.py` (`.out`, `osd160_cel_probesets.tsv`), `osd160_similarity.py` (`.out`), `all_array_sex.py`, `dbg_cel.py` (orientation test), `rda_to_csv.py`.
