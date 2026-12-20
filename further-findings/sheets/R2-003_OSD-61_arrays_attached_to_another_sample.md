# R2-003, All six skin arrays of OSD-61 are linked to another sample's CEL file

*Finding R2-003 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-003 |
| Working id (needed only to find the evidence files) | A02 |
| Studies | [OSD-61](https://osdr.nasa.gov/bio/repo/data/studies/OSD-61) |
| Seriousness | 1 |
| Where the error is | NASA's record |
| What is built on it | a NASA processed result |
| Script on the live record | [OSD-61_arrays_attached_to_another_sample.py](../../verification-kit/OSD-61_arrays_attached_to_another_sample.py) |
| Evidence sheets | [A02.md](../evidence/fourth-batch/claims/A02.md), [E1.md](../evidence/fourth-batch-x8/claims/E1.md) |

## What is wrong

In NASA's assay table each of the six samples is linked to the CEL file (the Affymetrix array data file) of a different sample. The depositors' own sample sheet gives the correct pairs, and NASA's sample table and the assay table's Extract Name column agree with it. Because of this, 4 of 6 samples are linked to an array of the other flight or ground group and the other 2 to an array of the other genotype (transgenic or wild type).

## Where

Study OSD-61. Assay table a_OSD-61_transcription-profiling_dna-microarray.txt, columns 'Sample Name', 'Extract Name' and 'Array Data File'; run sheet GLDS-61_array_microarray_v0_runsheet.csv, columns 'Sample Name', 'Source Name' and 'Array Data File Name'; sample table s_OSD-61.txt. 6 of 6 rows. Flight or ground wrong (4): Mmus_C57-10J_SKN_PTN-OSF1_FLT_Rep1, Mmus_C57-10J_SKN_PTN-OSF1_FLT_Rep2, Mmus_C57-10J_SKN_PTN-OSF1_GC_Rep1, Mmus_C57-10J_SKN_WT_GC_Rep1. Genotype wrong (2): Mmus_C57-10J_SKN_WT_FLT_Rep1, Mmus_C57-10J_SKN_PTN-OSF1_GC_Rep2.

## What NASA's record says

Sample table s_OSD-61.txt: Source Name 'Flight Tg2' is 'Mmus_C57-10J_SKN_PTN-OSF1_FLT_Rep1' ('Space Flight', 'over-expressing PTN/OSF1'); 'Flight Tg1' is 'Mmus_C57-10J_SKN_PTN-OSF1_FLT_Rep2'; 'Flight WT3' is 'Mmus_C57-10J_SKN_WT_FLT_Rep1' ('Wild Type'); 'Ground Tg1' is 'Mmus_C57-10J_SKN_PTN-OSF1_GC_Rep1'; 'Ground Tg2' is 'Mmus_C57-10J_SKN_PTN-OSF1_GC_Rep2'; 'Ground WT3' is 'Mmus_C57-10J_SKN_WT_GC_Rep1'. Assay table and run sheet give these files: PTN-OSF1_FLT_Rep1 'GLDS-61_microarray_Ground_t1_tail.CEL' (the assay row's Extract Name is 'Ground Tg1'); PTN-OSF1_FLT_Rep2 'Ground_t2_tail.CEL'; WT_FLT_Rep1 'Flight_t2_tail.CEL'; PTN-OSF1_GC_Rep1 'Flight_t1_tail.CEL'; PTN-OSF1_GC_Rep2 'Ground_t3_tail.CEL'; WT_GC_Rep1 'Flight_t3_tail.CEL' (all with the prefix 'GLDS-61_microarray_').

## What the independent source says

The depositors' sample sheet for ArrayExpress E-MTAB-2871 (the data source named in NASA's investigation file), read on 20 December 2026 (UTC): 'Flight Tg1' is 'Flight_t1_tail.CEL', 'Flight Tg2' 'Flight_t2_tail.CEL', 'Flight WT3' 'Flight_t3_tail.CEL', 'Ground Tg1' 'Ground_t1_tail.CEL', 'Ground Tg2' 'Ground_t2_tail.CEL', 'Ground WT3' 'Ground_t3_tail.CEL'; growth condition 'microgravity (0g)' for the three Flight sources and 'normogravity (1g)' for the three Ground sources; genotype 'over-expressing PTN/OSF1' for Tg1 and Tg2 and 'wild type genotype' for WT3.

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

The depositors' sample sheet pairs each source name with one CEL file, and NASA's sample table and the assay table's Extract Name column follow that pairing; only the 'Sample Name' column of the assay table, which the run sheet takes, links the files to other samples. An expression test fixed in advance (the hair-keratin signal of each mouse and the direction of 97 genes in the paper) agrees with the depositors' pairing and not with NASA's links.

## What is built on it

A NASA processed result is built on it: the columns of NASA's normalized expression table hold the arrays the run sheet names, in the run sheet's assignment (each of the 6 columns has rank correlation 1.0 with that CEL file). The 12 contrasts in GLDS-61_array_contrasts_GLmicroarray.csv compare the four groups made of 'Space Flight' or 'Ground Control' with 'Wild Type' or 'over-expressing PTN/OSF1', and the differential expression table holds their Log2fc and Adj.p.value columns. Every one of the six arrays belongs to a group other than that of the sample it is linked to, so each of the four groups, and therefore every contrast, uses arrays of the wrong group.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. 6 of 6 samples are linked to a CEL file that the depositors' sheet gives to another source. |
| Second, independent check | Confirmed (6 of 6; 4 flight or ground, 2 genotype). |
| Defence review | Stands. The objection that genotype and flight or ground have no expression test of their own is met by the reprocessing test below; the depositors' sheet, read on the live archive, names all 6 pairs, and the CEL file names NASA uses are the deposit's file names. |
| Reprocessing with corrected labels | Confirmed. Prediction written before the computation: the per-mouse hair-keratin signal in Table 3 and the direction of 97 genes in Tables 2 and 4 of Neutelings et al., npj Microgravity 2015 (PMID 28725708, PMC5515501) follow the depositors' identity. With the depositors' identity the keratin rank correlation is 1.00 (the highest of the 720 possible assignments, exact P = 0.0014) and the fold-change sign agrees for 96 of 97 genes (r = +0.761); with NASA's assignment the keratin rank correlation is 0.14 (P = 0.38) and the sign agrees for 6 of 97 (r = -0.647). |
| Script on the live record | Reproduced against NASA's live service on 20 December 2026 (UTC): 6 of 6 attached files differ from the depositors' file for that source, 4 of them across flight and ground. |

## Limits

With 3 mice against 3 the reprocessing test reproduces the paper in direction and rank, not in the number of changed genes. The pairing rests on the depositors' sample sheet, which NASA's sample table and the assay table's Extract Name column follow.

## Check it yourself

1. Open a_OSD-61_transcription-profiling_dna-microarray.txt: the row 'Mmus_C57-10J_SKN_PTN-OSF1_FLT_Rep1' has Extract Name 'Ground Tg1' and file 'GLDS-61_microarray_Ground_t1_tail.CEL'.
2. Open s_OSD-61.txt: 'Ground Tg1' is 'Mmus_C57-10J_SKN_PTN-OSF1_GC_Rep1', a ground control, not the flight sample.
3. Open the sample sheet of ArrayExpress (BioStudies) E-MTAB-2871: source 'Ground Tg1' has array data file 'Ground_t1_tail.CEL' and growth condition 'normogravity (1g)'.

## Correction requested

The pairing we ask for is the one already in NASA's own s_OSD-61.txt, which agrees with the depositors' sample sheet. In a_OSD-61_transcription-profiling_dna-microarray.txt, column 'Sample Name', rows identified by 'Extract Name' (the 'Array Data File' of each row already belongs to that extract and stays as it is): 'Ground Tg1': present 'Mmus_C57-10J_SKN_PTN-OSF1_FLT_Rep1', requested 'Mmus_C57-10J_SKN_PTN-OSF1_GC_Rep1'; 'Ground Tg2': present 'Mmus_C57-10J_SKN_PTN-OSF1_FLT_Rep2', requested 'Mmus_C57-10J_SKN_PTN-OSF1_GC_Rep2'; 'Flight Tg2': present 'Mmus_C57-10J_SKN_WT_FLT_Rep1', requested 'Mmus_C57-10J_SKN_PTN-OSF1_FLT_Rep1'; 'Flight Tg1': present 'Mmus_C57-10J_SKN_PTN-OSF1_GC_Rep1', requested 'Mmus_C57-10J_SKN_PTN-OSF1_FLT_Rep2'; 'Ground WT3': present 'Mmus_C57-10J_SKN_PTN-OSF1_GC_Rep2', requested 'Mmus_C57-10J_SKN_WT_GC_Rep1'; 'Flight WT3': present 'Mmus_C57-10J_SKN_WT_GC_Rep1', requested 'Mmus_C57-10J_SKN_WT_FLT_Rep1'. Then regenerate GLDS-61_array_microarray_v0_runsheet.csv, GLDS-61_array_SampleTable_GLmicroarray.csv, GLDS-61_array_normalized_expression_probeset_GLmicroarray.csv, GLDS-61_array_normalized_intensities_probe_GLmicroarray.csv, GLDS-61_array_contrasts_GLmicroarray.csv and GLDS-61_array_differential_expression_GLmicroarray.csv.

## Open for the depositing laboratory

Nothing.

## Script and evidence

Script on the live record: [OSD-61_arrays_attached_to_another_sample.py](../../verification-kit/OSD-61_arrays_attached_to_another_sample.py). Evidence sheets: [A02.md](../evidence/fourth-batch/claims/A02.md), [E1.md](../evidence/fourth-batch-x8/claims/E1.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
