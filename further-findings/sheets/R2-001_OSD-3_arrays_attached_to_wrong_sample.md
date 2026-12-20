# R2-001, All 18 arrays of OSD-3 are listed under the sample at the mirror position

*Finding R2-001 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-001 |
| Working id (needed only to find the evidence files) | T01 |
| Studies | [OSD-3](https://osdr.nasa.gov/bio/repo/data/studies/OSD-3) |
| Seriousness | 1 |
| Where the error is | NASA's record |
| What is built on it | a NASA processed result |
| Script on the live record | [OSD-3_arrays_attached_to_wrong_sample.py](../../verification-kit/OSD-3_arrays_attached_to_wrong_sample.py) |
| Evidence sheets | [T01.md](../evidence/third-batch/claims/T01.md), [A01.md](../evidence/fourth-batch/claims/A01.md), [LA18.md](../evidence/label-reading/verification_A/claims/LA18.md), [C1.md](../evidence/third-batch/x6/claims/C1.md) |

## What is wrong

In NASA's assay table the 18 array files are listed under the sample names in the reverse order of NASA's own sample table, so each sample is linked to the array of the sample at the mirror position. The run sheet and the processed tables inherit this: all 18 samples are linked to an array of the other flight or ground group, and 12 of 18 to an array of the other developmental stage (larva or adult). NASA's own sample table and the sample records of the Gene Expression Omnibus (GEO) agree with each other and not with the assay table.

## Where

Study OSD-3. Assay table a_OSD-3_transcription-profiling_dna-microarray_affymetrix.txt, columns 'Sample Name', 'Extract Name' and 'Array Data File'; run sheet GLDS-3_array_microarray_v0_runsheet.csv, columns 'Sample Name', 'Source Name' and 'Array Data File Name'; sample table s_OSD-3.txt, columns 'Source Name' and 'Comment[Original Submitted Sample Name]'. All 18 of 18 rows: Source Name 'GSM588931 1' to 'GSM588948 1' (GSM numbers are GEO sample accessions; the array files are Affymetrix CEL files). In every row the GSM number of the Source Name and the GSM number of the CEL file in the run sheet add up to 1177879 (588931 with 588948, 588932 with 588947, and so on to 588948 with 588931), and in no row are they equal.

## What NASA's record says

Sample table s_OSD-3.txt: Source Name 'GSM588931 1' is sample 'Dmel_Hml-GAL4-UAS-GFP_wo_FLT_3rd-Instar-Larva_Rep1', Comment[Original Submitted Sample Name] 'GSM588931 extract 1', Factor Value[Spaceflight] 'Space Flight', Factor Value[Developmental Stage] 'third instar larva stage'; Source Name 'GSM588948 1' is 'Dmel_Hml-GAL4-UAS-GFP_wo_GC_Adult_Rep3', 'GSM588948 extract 1', 'Ground Control', 'adult'. Assay table: the row with Extract Name 'GSM588931 extract 1' and Array Data File 'GLDS-3_microarray_GSM588931.CEL' has Sample Name 'Dmel_Hml-GAL4-UAS-GFP_wo_GC_Adult_Rep3', and the row for 'GSM588948 extract 1' has 'Dmel_Hml-GAL4-UAS-GFP_wo_FLT_3rd-Instar-Larva_Rep1'. Run sheet row 1: Sample Name 'Dmel_Hml-GAL4-UAS-GFP_wo_FLT_3rd-Instar-Larva_Rep1', Source Name 'GSM588931 1', Array Data File Name 'GLDS-3_microarray_GSM588948.CEL', Factor Value[Spaceflight] 'Space Flight'.

## What the independent source says

GEO series GSE23880. Sample GSM588931 (title '1'): source name '6 sets of 50 mid 3rd instar larvae collected on the day of landing', 'developmental stage: mid 3rd instar larvae', 'environmental treatment group: collected on the day of landing'. Sample GSM588948 (title '18'): source name '3 sets of 20 adults each was prepared from adult females from the corresponding control cassettes', 'developmental stage: adult', 'sex: females', 'environmental treatment group: control'. Sample GSM588937 (title '7'): adult females 'that emerged during the flight and within 4 hours of landing'; sample GSM588940 (title '10'): '6 sets of 50 mid 3rd instar control larvae'. The GEO sample records do not use the words flight or ground; the series design names the groups 'FL' (6 larval samples reared in microgravity), 'GL' (6 control larvae), 'F1' (3 adult samples) and 'G1' (3 control adults). The ArrayExpress record E-GEOD-23880 is the data source that NASA's investigation file names ('Comment[Data Source Accession]'). Its sample table gives each of the 18 source names 'GSMn 1' (GSM588931 to GSM588948) the extract 'GSMn extract 1' and the array data file 'GSMn.CEL' with the same number. Its factor values are 'third instar larva stage' with 'microgravity' for GSM588931 to GSM588936, 'adult' with 'microgravity' for GSM588937 to GSM588939, 'third instar larva stage' with 'control' for GSM588940 to GSM588945 and 'adult' with 'control' for GSM588946 to GSM588948. Paper: Marcu et al. 2011, PMID 21264297 (PMC3019151), Table 2, 'Metchnikowin Mtk 1627613', adjusted P = 3.9e-7, direction 'D' (down), fold change '0.16' in spaceflight larvae. Archive records read on 20 December 2026 (UTC).

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

NASA's own sample table agrees with the GEO sample records (GSM588931 to GSM588936 are the 'collected on the day of landing' larvae and GSM588940 to GSM588945 the control larvae), and it is the assay table, the run sheet and the processed tables that follow the opposite order. The depositors' ArrayExpress sample table links each sample to the array file with its own number, so the reversed order is not in the deposit; it appears first in NASA's assay table, and NASA's run sheet takes it from there. Which of flight and ground is which rests on GEO's wording and on NASA's own sample table.

## What is built on it

A NASA processed result is built on it: the GLDS-3 differential expression table, its contrasts, the normalized expression tables, the probe-level table and the SampleTable file use the run sheet's assignment. In the differential expression table, probe set 1627613_at (Mtk) has log2 fold change +1.83 in column 'Log2fc_(third instar larva stage & Space Flight)v(third instar larva stage & Ground Control)', while the paper reports a decrease (fold change 0.16). In none of the 12 'Adj.p.value_' columns is any of the 18,952 probe sets below 0.05 (smallest value 0.0757).

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. All 18 rows of the run sheet link a Source Name to the CEL file of another sample; by GEO's records the linked array is of the other flight or ground group in 18 of 18 rows and of the other developmental stage in 12 of 18. |
| Second, independent check | Confirmed. The 18 CEL files NASA serves are identical to the 18 files GEO serves under the same GSM number, and the columns of NASA's normalized probe table correspond one to one to CEL files in the run sheet's assignment (rank correlation 1.0). A larva-minus-adult marker score (Lsp, Lcp and Yp genes) places 18 of 18 files at the stage GEO gives and 6 of 18 at the stage the run sheet gives. |
| Defence review | Stands. The strongest objection, that GEO's sample order is the depositors' and NASA follows the paper, is answered by NASA's own sample table, which agrees with GEO. A second marker set written before it was run (chorion and vitelline genes against glue genes) again finds 12 of 18 columns at the opposite stage; the 6 correct are Larva Rep4 to Rep6 of both groups. Which of flight and ground is which cannot be shown from expression. |
| Reprocessing with corrected labels | Confirmed. Prediction written before the computation: the 36 immune probe sets of the paper's Tables 1 and 2 change in the paper's direction in larvae. With NASA's assignment the correlation with the paper is -0.913 and the sign agrees for 1 of 36; with the corrected assignment r = +0.955 and the sign agrees for 36 of 36 (P = 0.004 among 2,000 random 6-against-6 splits of the 12 larvae). Limit: the corrected labels are GEO's own, so this test alone cannot exclude an exchange of flight and ground inside GEO and the paper; the stage markers settle larva against adult, not flight against ground. |
| Script on the live record | Reproduced against NASA's live service on 20 December 2026 (UTC): 18 of 18 rows link another sample's array, 18 of 18 across the flight and ground group, 12 of 18 across the developmental stage. |

## Limits

Which array is flight and which is ground rests on GEO's wording, the ArrayExpress factor values and NASA's own sample table, not on expression; we found no record that conflicts with them. The larva and adult side is independent of any label (marker genes).

## Check it yourself

1. Open the run sheet GLDS-3_array_microarray_v0_runsheet.csv and compare the columns 'Source Name' and 'Array Data File Name' row by row: row 1 shows 'GSM588931 1' beside 'GLDS-3_microarray_GSM588948.CEL', and the two GSM numbers differ in all 18 rows.
2. Open GEO sample GSM588948: it is an adult control ('environmental treatment group: control', 'developmental stage: adult'), and the run sheet gives this file to 'Dmel_Hml-GAL4-UAS-GFP_wo_FLT_3rd-Instar-Larva_Rep1'.
3. In the assay table, find the row with Extract Name 'GSM588931 extract 1' and read its Sample Name ('Dmel_Hml-GAL4-UAS-GFP_wo_GC_Adult_Rep3'); then find 'GSM588931 extract 1' in the sample table column 'Comment[Original Submitted Sample Name]' and read its Sample Name ('Dmel_Hml-GAL4-UAS-GFP_wo_FLT_3rd-Instar-Larva_Rep1').

## Correction requested

The pairing we ask for is the one already in NASA's own s_OSD-3.txt (column 'Comment[Original Submitted Sample Name]' names each sample's extract), and the GEO sample records give the same pairing. In a_OSD-3_transcription-profiling_dna-microarray_affymetrix.txt, column 'Sample Name', change the 18 rows below, each identified by its 'Extract Name'; the 'Array Data File' of each row already carries the same GSM number and stays as it is. Each change is written as: Extract Name, present Sample Name, requested Sample Name. Extract Name 'GSM588931 extract 1': present 'Dmel_Hml-GAL4-UAS-GFP_wo_GC_Adult_Rep3', requested 'Dmel_Hml-GAL4-UAS-GFP_wo_FLT_3rd-Instar-Larva_Rep1'. Extract Name 'GSM588932 extract 1': present 'Dmel_Hml-GAL4-UAS-GFP_wo_GC_Adult_Rep2', requested 'Dmel_Hml-GAL4-UAS-GFP_wo_FLT_3rd-Instar-Larva_Rep2'. Extract Name 'GSM588933 extract 1': present 'Dmel_Hml-GAL4-UAS-GFP_wo_GC_Adult_Rep1', requested 'Dmel_Hml-GAL4-UAS-GFP_wo_FLT_3rd-Instar-Larva_Rep3'. Extract Name 'GSM588934 extract 1': present 'Dmel_Hml-GAL4-UAS-GFP_wo_GC_3rd-Instar-Larva_Rep6', requested 'Dmel_Hml-GAL4-UAS-GFP_wo_FLT_3rd-Instar-Larva_Rep4'. Extract Name 'GSM588935 extract 1': present 'Dmel_Hml-GAL4-UAS-GFP_wo_GC_3rd-Instar-Larva_Rep5', requested 'Dmel_Hml-GAL4-UAS-GFP_wo_FLT_3rd-Instar-Larva_Rep5'. Extract Name 'GSM588936 extract 1': present 'Dmel_Hml-GAL4-UAS-GFP_wo_GC_3rd-Instar-Larva_Rep4', requested 'Dmel_Hml-GAL4-UAS-GFP_wo_FLT_3rd-Instar-Larva_Rep6'. Extract Name 'GSM588937 extract 1': present 'Dmel_Hml-GAL4-UAS-GFP_wo_GC_3rd-Instar-Larva_Rep3', requested 'Dmel_Hml-GAL4-UAS-GFP_wo_FLT_Adult_Rep1'. Extract Name 'GSM588938 extract 1': present 'Dmel_Hml-GAL4-UAS-GFP_wo_GC_3rd-Instar-Larva_Rep2', requested 'Dmel_Hml-GAL4-UAS-GFP_wo_FLT_Adult_Rep2'. Extract Name 'GSM588939 extract 1': present 'Dmel_Hml-GAL4-UAS-GFP_wo_GC_3rd-Instar-Larva_Rep1', requested 'Dmel_Hml-GAL4-UAS-GFP_wo_FLT_Adult_Rep3'. Extract Name 'GSM588940 extract 1': present 'Dmel_Hml-GAL4-UAS-GFP_wo_FLT_Adult_Rep3', requested 'Dmel_Hml-GAL4-UAS-GFP_wo_GC_3rd-Instar-Larva_Rep1'. Extract Name 'GSM588941 extract 1': present 'Dmel_Hml-GAL4-UAS-GFP_wo_FLT_Adult_Rep2', requested 'Dmel_Hml-GAL4-UAS-GFP_wo_GC_3rd-Instar-Larva_Rep2'. Extract Name 'GSM588942 extract 1': present 'Dmel_Hml-GAL4-UAS-GFP_wo_FLT_Adult_Rep1', requested 'Dmel_Hml-GAL4-UAS-GFP_wo_GC_3rd-Instar-Larva_Rep3'. Extract Name 'GSM588943 extract 1': present 'Dmel_Hml-GAL4-UAS-GFP_wo_FLT_3rd-Instar-Larva_Rep6', requested 'Dmel_Hml-GAL4-UAS-GFP_wo_GC_3rd-Instar-Larva_Rep4'. Extract Name 'GSM588944 extract 1': present 'Dmel_Hml-GAL4-UAS-GFP_wo_FLT_3rd-Instar-Larva_Rep5', requested 'Dmel_Hml-GAL4-UAS-GFP_wo_GC_3rd-Instar-Larva_Rep5'. Extract Name 'GSM588945 extract 1': present 'Dmel_Hml-GAL4-UAS-GFP_wo_FLT_3rd-Instar-Larva_Rep4', requested 'Dmel_Hml-GAL4-UAS-GFP_wo_GC_3rd-Instar-Larva_Rep6'. Extract Name 'GSM588946 extract 1': present 'Dmel_Hml-GAL4-UAS-GFP_wo_FLT_3rd-Instar-Larva_Rep3', requested 'Dmel_Hml-GAL4-UAS-GFP_wo_GC_Adult_Rep1'. Extract Name 'GSM588947 extract 1': present 'Dmel_Hml-GAL4-UAS-GFP_wo_FLT_3rd-Instar-Larva_Rep2', requested 'Dmel_Hml-GAL4-UAS-GFP_wo_GC_Adult_Rep2'. Extract Name 'GSM588948 extract 1': present 'Dmel_Hml-GAL4-UAS-GFP_wo_FLT_3rd-Instar-Larva_Rep1', requested 'Dmel_Hml-GAL4-UAS-GFP_wo_GC_Adult_Rep3'. Then regenerate GLDS-3_array_microarray_v0_runsheet.csv, GLDS-3_array_SampleTable_GLmicroarray.csv, GLDS-3_array_normalized_expression_probeset_GLmicroarray.csv, GLDS-3_array_normalized_intensities_probe_GLmicroarray.csv, GLDS-3_array_contrasts_GLmicroarray.csv and GLDS-3_array_differential_expression_GLmicroarray.csv.

## Open for the depositing laboratory

Nothing.

## Script and evidence

Script on the live record: [OSD-3_arrays_attached_to_wrong_sample.py](../../verification-kit/OSD-3_arrays_attached_to_wrong_sample.py). Evidence sheets: [T01.md](../evidence/third-batch/claims/T01.md), [A01.md](../evidence/fourth-batch/claims/A01.md), [LA18.md](../evidence/label-reading/verification_A/claims/LA18.md), [C1.md](../evidence/third-batch/x6/claims/C1.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
