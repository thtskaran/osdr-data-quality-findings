# R2-016, OSD-510: All 24 mock samples lack their collection time, so contrasts pool mocks from six time points

*Finding R2-016 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-016 |
| Working id (needed only to find the evidence files) | TP03 |
| Studies | [OSD-510](https://osdr.nasa.gov/bio/repo/data/studies/OSD-510) |
| Seriousness | 1 |
| Where the error is | NASA's record |
| What is built on it | a NASA processed result |
| Script on the live record | [OSD-510_mock_samples_without_collection_time.py](../../verification-kit/OSD-510_mock_samples_without_collection_time.py) |
| Evidence sheets | [TP03.md](../evidence/third-batch/plants/claims/TP03.md), [LP25.md](../evidence/label-reading/verification_P/claims/LP25.md), [D3.md](../evidence/third-batch/x7/claims/D3.md) |

## What is wrong

Each of the 24 mock-treated samples of OSD-510 was collected at a stated time after the mock treatment, 20 minutes to 24 hours, two samples per time and genotype, as GEO and NASA's own Source Names record. NASA's sample table leaves the time factor of these 24 rows empty, its run sheet gives them 'Not Applicable', and its group table therefore puts all 12 mocks of each genotype into one group. Every irradiated time point is then compared with mocks collected at all six times, not with the mocks collected at the same time. No recorded value is wrong in itself; the fault is the missing time and the grouping that follows from it.

## Where

Study OSD-510: sample table s_OSD-510.txt, column 'Factor Value[Time of Sample Collection After Treatment]' and its 'Unit' column; run sheet GLDS-510_rna_seq_bulkRNASeq_v2_runsheet.csv, column 'Factor Value[Time of Sample Collection After Treatment]'; group table GLDS-510_rna_seq_SampleTable_GLbulkRNAseq.csv, column 'condition'. Rows: 24 of 48, the samples with Factor Value[Ionizing Radiation] 'non-irradiated': wild type GSM3072314 to GSM3072325 and sog1-1 GSM3072338 to GSM3072349.

## What NASA's record says

In s_OSD-510.txt the 24 mock rows have an empty Factor Value[Time of Sample Collection After Treatment], with 'Not Applicable' (Term Source REF 'NCIT') in its Unit column; the 24 irradiated rows have '20', '90', '180', '360', '720' or '1440' with Unit 'minute'. The run sheet gives the 24 mocks 'Not Applicable', and the group table has two mock groups of 12, 'non.irradiated...Not.Applicable...Wild.Type' and 'non.irradiated...Not.Applicable...sog1.1'. The mocks' Source Names in the same sample table keep the time, for example 'gIR_vs_mock_DREMmodel_wt_rep1_20min_-y' (GSM3072314) and 'gIR_vs_mock_DREMmodel_sog1-1_rep2_24h_-y' (GSM3072349).

## What the independent source says

GEO series GSE112531, read on 19 December 2026 (UTC), gives every mock sample 'treatment: mock' and a 'time after ir' of '20min', '1h30min', '3h', '6h', '12h' or '24h' (for example GSM3072314 '20min', GSM3072349 '24h'); for all 24 mocks this equals the time in NASA's Source Name. The paper (Bourbousse et al. 2018, PNAS 115:E12453, PMID 30541889, PMC6310815) states that 'mRNA sequencing (mRNA-seq) experiments were conducted at six time points from 20 min to 24 h after either mock or γ-IR treatments in wild-type plants'.

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

GEO and NASA's own Source Names give each mock its collection time; only NASA's time factor omits it, and because NASA's processing builds groups from factor values, the pooling follows from the missing value and is recorded nowhere as a design choice. NASA's records leave the time blank for non-irradiated controls in some other studies (OSD-46, OSD-115, OSD-329, OSD-508), but in OSD-115 and OSD-508 those controls are a single set with no time course (in OSD-508 they are the time-zero samples), whereas here the 24 controls were mock-treated and collected at six stated times, and NASA's records keep the collection time of sham-irradiated controls in OSD-73, OSD-152, OSD-178, OSD-360 and OSD-972.

## What is built on it

A NASA processed result is built on it: in GLDS-510_rna_seq_differential_expression_GLbulkRNAseq.csv and GLDS-510_rna_seq_differential_expression_rRNArm_GLbulkRNAseq.csv, 50 of the 182 contrasts involve one of the two pooled mock groups. Of these 50, 24 set one of the 12 irradiated groups (six times in each of two genotypes) against the pooled mocks of its own genotype, each such pair appearing twice (irradiated against mock, and mock against irradiated); 24 set an irradiated group against the pooled mocks of the other genotype, in the same two orders; and 2 set the two mock groups against each other. The mocks' expression differs by collection time (second check and defence review below), so these pooled contrasts may mix a time-of-collection signal into the irradiation response; the defence review gives the comparisons in which our recomputation could and could not separate this from the choice of mock pair.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. A recomputation with NASA's pooled groups reproduced NASA's wild-type contrasts (fold-change correlation 0.999 at each time point); the fold changes against the pooled mocks and against the time-matched mocks correlated 0.71 to 0.88 across the six wild-type time points. |
| Second, independent check | Confirmed. In NASA's counts the true time pairing of the 12 mocks is the tightest of 10,395 possible pairings in wild type and the second tightest in sog1-1 (p 0.0001 and 0.0002). At 20 minutes, the time-matched mock pair gives 1,083 wild-type genes at adjusted p below 0.05, and each mock pair from another time, at the same sample size, gives 3.8 to 5.5 times as many. |
| Defence review | Stands with a caveat. By a third method the time pairing of the mocks ranks 1 and 3 of 10,395 (wild type, sog1-1). By a rule fixed in advance (the gene count with the time-matched mocks must lie outside the range of gene counts given by the mock pairs of the other five times, or its fold-change correlation with the pooled result must be lower than all of theirs), the time of the mocks changes the result in 7 of the 12 same-genotype comparisons, always at 20 and 90 minutes; in the other 5 it cannot be separated from the choice of mock pair. The defence review's objection: NASA's records leave the time blank for non-irradiated controls by practice, and pooling all controls is a legitimate design. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service and GEO: in the run sheet all 24 mocks have time 'Not Applicable', while their Source Names and GEO give a time, equal in 24 of 24. Finding reproduced (the recomputed contrasts are not scripted). |

## Limits

The paper's supplement, which holds the design details, could not be read; that the authors compared each time point with the mocks collected at the same time is our inference from the sampling design and from the per-time results the paper reports.

## Check it yourself

1. In study OSD-510, open GLDS-510_rna_seq_bulkRNASeq_v2_runsheet.csv, row GSM3072314: Source Name 'gIR_vs_mock_DREMmodel_wt_rep1_20min_-y', Factor Value[Ionizing Radiation] 'non-irradiated', Factor Value[Time of Sample Collection After Treatment] 'Not Applicable'.
2. In the same study, open GLDS-510_rna_seq_SampleTable_GLbulkRNAseq.csv: 12 samples have condition 'non.irradiated...Not.Applicable...Wild.Type' and 12 have 'non.irradiated...Not.Applicable...sog1.1'.
3. In GEO (www.ncbi.nlm.nih.gov/geo), open sample GSM3072314: 'treatment: mock', 'time after ir: 20min'.

## Correction requested

We ask first for the mocks' times, because the deposit gives them and every regenerated table depends on them; we ask for them in the existing time factor, not in a new factor, because the irradiated rows already carry their time there. In s_OSD-510.txt, column 'Factor Value[Time of Sample Collection After Treatment]', on the 24 mock rows (present value empty, with Unit 'Not Applicable' and Term Source REF 'NCIT'), set the value as on the irradiated rows, with Unit 'minute', Term Source REF 'UO' and Term Accession Number 'http://purl.obolibrary.org/obo/UO_0000031': '20' for GSM3072314, GSM3072315, GSM3072338 and GSM3072339; '90' for GSM3072316, GSM3072317, GSM3072340 and GSM3072341; '180' for GSM3072318, GSM3072319, GSM3072342 and GSM3072343; '360' for GSM3072320, GSM3072321, GSM3072344 and GSM3072345; '720' for GSM3072322, GSM3072323, GSM3072346 and GSM3072347; '1440' for GSM3072324, GSM3072325, GSM3072348 and GSM3072349. In GLDS-510_rna_seq_bulkRNASeq_v2_runsheet.csv, column 'Factor Value[Time of Sample Collection After Treatment]', change 'Not Applicable' on the same 24 rows to the same times ('20 minute' to '1440 minute'). Then regenerate GLDS-510_rna_seq_SampleTable_GLbulkRNAseq.csv, GLDS-510_rna_seq_contrasts_GLbulkRNAseq.csv, GLDS-510_rna_seq_differential_expression_GLbulkRNAseq.csv and GLDS-510_rna_seq_differential_expression_rRNArm_GLbulkRNAseq.csv; with groups built from factor values, the regenerated contrasts include each irradiated time point against the mocks of the same time and genotype. If the curators also want the comparison with all mocks pooled, we ask that it be added as a separately labelled contrast.

## Open for the depositing laboratory

Whether the published analysis compared each irradiated time point with the mocks collected at the same time; the paper's supplement, which we could not read, holds the design details.

## Script and evidence

Script on the live record: [OSD-510_mock_samples_without_collection_time.py](../../verification-kit/OSD-510_mock_samples_without_collection_time.py). Evidence sheets: [TP03.md](../evidence/third-batch/plants/claims/TP03.md), [LP25.md](../evidence/label-reading/verification_P/claims/LP25.md), [D3.md](../evidence/third-batch/x7/claims/D3.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
