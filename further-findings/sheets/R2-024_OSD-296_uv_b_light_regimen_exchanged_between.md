# R2-024, UV-B light regimen exchanged between 2 of 36 samples, both cop1 controls, in the sample table

*Finding R2-024 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-024 |
| Working id (needed only to find the evidence files) | A16 |
| Studies | [OSD-296](https://osdr.nasa.gov/bio/repo/data/studies/OSD-296) |
| Seriousness | 1 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Evidence sheets | [A16.md](../evidence/fourth-batch/claims/A16.md) |

## What is wrong

OSD-296 grew wild-type, cop1 and uvr8 seedlings for 4 days under one of two UV-B light regimens, recorded as 'UV-B light regimen (305 nm)' or 'UV-B light regimen (345 nm)' and named in each Sample Name ('305nm-4d' or '345nm-4d'). In NASA's sample table the cop1 control grown under the 345 nm regimen (Atha_Col-0_sl_cop1_345nm-4d_CTRL_Rep1) carries the 305 nm regimen, and the cop1 control grown under the 305 nm regimen (Atha_Col-0_sl_cop1_305nm-4d_CTRL_Rep3) carries the 345 nm regimen. The samples' own names, the ArrayExpress record and NASA's own run sheet give each sample the regimen in its name.

## Where

Study OSD-296, sample table s_OSD-296.txt, column 'Factor Value[Light]'; 2 of 36 rows, both cop1 controls: Sample Name Atha_Col-0_sl_cop1_345nm-4d_CTRL_Rep1 (Source Name 'Ulm_3-1_cop1-345-4d_Rep1_ATH1') and Sample Name Atha_Col-0_sl_cop1_305nm-4d_CTRL_Rep3 (Source Name 'Ulm_3-12_cop1-305-4d_Rep3_ATH1').

## What NASA's record says

In s_OSD-296.txt, Factor Value[Light] is 'UV-B light regimen (305 nm)' for Atha_Col-0_sl_cop1_345nm-4d_CTRL_Rep1 and 'UV-B light regimen (345 nm)' for Atha_Col-0_sl_cop1_305nm-4d_CTRL_Rep3. In NASA's run sheet GLDS-296_array_microarray_v0_runsheet.csv the same two samples have 'UV-B light regimen (345 nm)' and 'UV-B light regimen (305 nm)' respectively, the regimen in their names. The other four cop1 controls carry the regimen of their name in both files.

## What the independent source says

ArrayExpress experiment E-MEXP-1957, sample and data relationship file E-MEXP-1957.sdrf.txt, read on 19 December 2026 (UTC): Source Name 'Ulm_3-1_cop1-345-4d_Rep1_ATH1' has Factor Value [light] 'UV-B light regimen (345 nm)', and Source Name 'Ulm_3-12_cop1-305-4d_Rep3_ATH1' has 'UV-B light regimen (305 nm)'.

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

The ArrayExpress record, the Sample Names and Source Names, and NASA's own run sheet and SampleTable file all agree with one another; only NASA's sample table differs, and there the two values are exchanged between one sample of each regimen.

## What is built on it

No NASA processed table uses this value. NASA's SampleTable file GLDS-296_array_SampleTable.csv follows the run sheet and places Atha_Col-0_sl_cop1_345nm-4d_CTRL_Rep1 in '(cop-1 & nan Not Applicable & UV-B light regimen (345 nm) & 0 hour)' and Atha_Col-0_sl_cop1_305nm-4d_CTRL_Rep3 in '(cop-1 & nan Not Applicable & UV-B light regimen (305 nm) & 0 hour)', the groups their names give. Anyone who groups the samples from the sample table puts these two in the wrong light group.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed, at medium confidence, because this check compared NASA's sample table with NASA's run sheet only and read no source outside NASA: a row-by-row comparison of every factor column found these 2 of 36 rows with exchanged Light values. The ArrayExpress record, read for this entry and by the blind check, gives both samples the regimen in their names. |
| Blind check | A separate run of the tool, asked to compare the UV-B regime of each cop1 sample in the sample table with the sample name and the archive record and not told what we had found, reported the same 2 rows, having examined all 36, with the ArrayExpress record, the run sheet and the SampleTable file as the correct side. |

## Limits

The finding rests on NASA's own Sample Names and run sheet and on the ArrayExpress record, read again live on 20 December 2026 (UTC), which all agree with one another. The array data themselves were not tested for the light regimen, and no defence review was run for this study.

## Check it yourself

1. Open s_OSD-296.txt from the OSD-296 metadata archive and read 'Factor Value[Light]' (column 27) for Sample Names Atha_Col-0_sl_cop1_345nm-4d_CTRL_Rep1 and Atha_Col-0_sl_cop1_305nm-4d_CTRL_Rep3: 'UV-B light regimen (305 nm)' and 'UV-B light regimen (345 nm)', the reverse of the regimen in each name.
2. Open GLDS-296_array_microarray_v0_runsheet.csv in the same study and read 'Factor Value[Light]' for the same two Sample Names: 'UV-B light regimen (345 nm)' and 'UV-B light regimen (305 nm)'.
3. In ArrayExpress (www.ebi.ac.uk/biostudies/arrayexpress), open experiment E-MEXP-1957, file E-MEXP-1957.sdrf.txt, and read 'Factor Value [light]' for Source Names Ulm_3-1_cop1-345-4d_Rep1_ATH1 and Ulm_3-12_cop1-305-4d_Rep3_ATH1: 'UV-B light regimen (345 nm)' and 'UV-B light regimen (305 nm)'.

## Correction requested

In s_OSD-296.txt set 'Factor Value[Light]' to 'UV-B light regimen (345 nm)' for Atha_Col-0_sl_cop1_345nm-4d_CTRL_Rep1 (present value 'UV-B light regimen (305 nm)') and to 'UV-B light regimen (305 nm)' for Atha_Col-0_sl_cop1_305nm-4d_CTRL_Rep3 (present value 'UV-B light regimen (345 nm)'). No processed table needs to be regenerated: the run sheet and GLDS-296_array_SampleTable.csv already carry these values.

## Open for the depositing laboratory

Nothing.

## Script and evidence

No script for this finding. Evidence sheets: [A16.md](../evidence/fourth-batch/claims/A16.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
