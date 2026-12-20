# R2-002, Three of eight arrays of OSD-29 are rotated among three sample names

*Finding R2-002 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-002 |
| Working id (needed only to find the evidence files) | A03 |
| Studies | [OSD-29](https://osdr.nasa.gov/bio/repo/data/studies/OSD-29) |
| Seriousness | 1 |
| Where the error is | NASA's record |
| What is built on it | a NASA processed result |
| Script on the live record | [OSD-29_three_arrays_rotated.py](../../verification-kit/OSD-29_three_arrays_rotated.py) |
| Evidence sheets | [A03.md](../evidence/fourth-batch/claims/A03.md), [LB20.md](../evidence/label-reading/verification_B/claims/LB20.md), [E2.md](../evidence/fourth-batch-x8/claims/E2.md) |

## What is wrong

In NASA's assay table the arrays GSM424838, GSM424841 and GSM424843 are listed under the wrong samples, in a rotation of three. The sample table, the run sheet's Source Name and GEO's sample titles agree with each other on which sample each GSM number is. In the assay table, the sample name attached to each of these three extracts and files differs from that. Each group in this study is a single array, so three of the eight groups are represented by the array of another group.

## Where

Study OSD-29. Assay table a_OSD-29_transcription-profiling_dna-microarray_Affymetrix.txt, columns 'Sample Name', 'Labeled Extract Name' and 'Array Data File'; run sheet GLDS-29_array_microarray_v0_runsheet.csv, columns 'Sample Name', 'Source Name' and 'Array Data File Name'. 3 of 8 rows: 'Mmus_C57-6CR_BMSC_FLT_1G_os-ind' (Source Name 'GSM424838 1'), 'Mmus_C57-6CR_BMSC_GC_not-ind' ('GSM424841 1') and 'Mmus_C57-6CR_BMSC_GC_os-ind' ('GSM424843 1'). The other five rows are consistent.

## What NASA's record says

Sample table s_OSD-29.txt: 'GSM424838 1' is 'Mmus_C57-6CR_BMSC_FLT_1G_os-ind', 'GSM424841 1' is 'Mmus_C57-6CR_BMSC_GC_not-ind', 'GSM424843 1' is 'Mmus_C57-6CR_BMSC_GC_os-ind'. Assay table: 'Mmus_C57-6CR_BMSC_GC_os-ind' has Labeled Extract Name 'GSM424838 LE 1' and file 'GLDS-29_microarray_GSM424838.CEL'; 'Mmus_C57-6CR_BMSC_FLT_1G_os-ind' has 'GSM424841 LE 1' and 'GLDS-29_microarray_GSM424841.CEL'; 'Mmus_C57-6CR_BMSC_GC_not-ind' has 'GSM424843 LE 1' and 'GLDS-29_microarray_GSM424843.CEL'. Run sheet: Source Name 'GSM424838 1' has Array Data File Name 'GLDS-29_microarray_GSM424841.CEL' (Factor Value[Spaceflight] 'Space Flight', [Treatment] 'Osteo-induced', [Altered Gravity] '1G with centrifugation'); 'GSM424841 1' has 'GLDS-29_microarray_GSM424843.CEL'; 'GSM424843 1' has 'GLDS-29_microarray_GSM424838.CEL'.

## What the independent source says

GEO series GSE17696 (the study's data source accession in NASA's investigation file is E-GEOD-17696). GSM424838: title 'BOI-FC', source name 'Bone marrow from flight experiments on a 1g centrifuge, maintained in osteo-inductive conditions', 'sample type: flight control', 'osteo-induced: yes'. GSM424841: title 'BMSC-GC', source name 'bone marrow from cells from ground experiments', 'sample type: ground control', 'gravity type: normal', 'osteo-induced: no'. GSM424843: title 'BOI-GC', 'sample type: ground control', 'gravity type: normal', 'osteo-induced: yes'. One GEO field disagrees: GSM424838 also carries 'gravity type: microgravity'. The ArrayExpress record E-GEOD-17696 lists, for each of the 8 source names 'GSMn 1', the extract 'GSMn extract 1', the labeled extract 'GSMn LE 1' and the array data file 'GSMn.CEL' with the same number; it gives GSM424838 'sample type' 'flight control' and 'osteo-induced' 'yes', GSM424841 'ground control' and 'no', and GSM424843 'ground control' and 'yes'. Archive records read on 20 December 2026 (UTC).

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

The GEO title, the GEO source name, NASA's sample table and NASA's run sheet Source Name agree on which sample each GSM number is; only the assay table's attachment of names to arrays differs. The GEO field 'gravity type: microgravity' of GSM424838 contradicts that record's own title and source name (a flight control on a 1g centrifuge), so GEO's records are not free of error on this point.

## What is built on it

A NASA processed result is built on it: the columns of NASA's normalized expression table hold the arrays the run sheet names (each of the 8 columns has a rank correlation of 0.9999 or higher with the depositors' array that the run sheet names for it, and of at most 0.990 with any other array). Any flight-versus-ground or induced-versus-not-induced comparison that uses sample 'FLT_1G_os-ind', 'GC_not-ind' or 'GC_os-ind' uses another group's array. OSDR's file list for OSD-29 holds no differential expression table, contrasts file or SampleTable, so no group comparison of NASA's is affected.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. 3 of 8 rows disagree; the three arrays form one cycle of three (GSM424838, GSM424841, GSM424843). |
| Second, independent check | Confirmed (3 of 8). GEO's records place GSM424838 as flight control, osteo-induced, and GSM424841 as ground control, not induced; the assay table gives each of the three arrays to a different sample. |
| Defence review | Stands. The strongest objection, that GEO's characteristics field gives 'gravity type: microgravity' for GSM424838, does not change that the title, source name and NASA's sample table agree and the assay table agrees with none. |
| Reprocessing with corrected labels | Could not decide. With one array per group the test has no power: all 28 tested cell-cycle genes were lower in the corrected induced pair, but this also happens in 17 of 56 random array pairs. The test did show that the 8 columns of NASA's table hold the files the run sheet names. |
| Script on the live record | Reproduced against NASA's live service on 20 December 2026 (UTC): exactly GSM424838, GSM424841 and GSM424843 of 8 rows carry another GSM's file. |

## Limits

GEO's field 'gravity type' of GSM424838 says microgravity, so a curator can say that the right table is unclear for that array. Title, source name and NASA's sample table all point the other way. The expression test could not decide because there is one array per group.

## Check it yourself

1. Open s_OSD-29.txt and a_OSD-29_transcription-profiling_dna-microarray_Affymetrix.txt. Row 'Mmus_C57-6CR_BMSC_FLT_1G_os-ind' has Source Name 'GSM424838 1' in the sample table and 'GSM424841 LE 1' with 'GLDS-29_microarray_GSM424841.CEL' in the assay table.
2. Open GEO sample GSM424841: title 'BMSC-GC', 'sample type: ground control', 'osteo-induced: no'. The assay table gives this array to the osteo-induced flight sample.
3. Open GLDS-29_array_microarray_v0_runsheet.csv: Source Name 'GSM424841 1' has file 'GLDS-29_microarray_GSM424843.CEL', and 'GSM424843 1' has 'GLDS-29_microarray_GSM424838.CEL'.

## Correction requested

The pairing we ask for is the one already in NASA's own s_OSD-29.txt (Source Name 'GSMn 1' with Sample Name), and the GEO sample titles give the same pairing. In a_OSD-29_transcription-profiling_dna-microarray_Affymetrix.txt, column 'Sample Name', rows identified by 'Extract Name': 'GSM424838 extract 1': present 'Mmus_C57-6CR_BMSC_GC_os-ind', requested 'Mmus_C57-6CR_BMSC_FLT_1G_os-ind'; 'GSM424841 extract 1': present 'Mmus_C57-6CR_BMSC_FLT_1G_os-ind', requested 'Mmus_C57-6CR_BMSC_GC_not-ind'; 'GSM424843 extract 1': present 'Mmus_C57-6CR_BMSC_GC_not-ind', requested 'Mmus_C57-6CR_BMSC_GC_os-ind'. The 'Labeled Extract Name' and 'Array Data File' of each row already carry the same GSM number and stay as they are. Then regenerate GLDS-29_array_microarray_v0_runsheet.csv, GLDS-29_array_normalized_expression_probeset_GLmicroarray.csv and GLDS-29_array_normalized_intensities_probe_GLmicroarray.csv.

## Open for the depositing laboratory

Which table is right for GSM424838, GSM424841 and GSM424843 would be settled by the depositors' sample sheet, because GEO's field 'gravity type' of GSM424838 says microgravity while its title and source name say a flight control on a 1g centrifuge.

## Script and evidence

Script on the live record: [OSD-29_three_arrays_rotated.py](../../verification-kit/OSD-29_three_arrays_rotated.py). Evidence sheets: [A03.md](../evidence/fourth-batch/claims/A03.md), [LB20.md](../evidence/label-reading/verification_B/claims/LB20.md), [E2.md](../evidence/fourth-batch-x8/claims/E2.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
