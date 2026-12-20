# R2-013, Sample s-microg_1h_laminin is recorded 'Non-coated' although its name and GEO record say laminin

*Finding R2-013 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-013 |
| Working id (needed only to find the evidence files) | LB10 |
| Studies | [OSD-936](https://osdr.nasa.gov/bio/repo/data/studies/OSD-936) |
| Seriousness | 1 |
| Where the error is | NASA's record |
| What is built on it | a NASA processed result |
| Script on the live record | [OSD-936_laminin_sample_recorded_noncoated.py](../../verification-kit/OSD-936_laminin_sample_recorded_noncoated.py) |
| Evidence sheets | [LB10.md](../evidence/label-reading/verification_B/claims/LB10.md), [F4.md](../evidence/label-second-check-x9/claims/F4.md) |

## What is wrong

In the OSD-936 sample table, the sample named 's-microg_1h_laminin' has the coating 'Non-coated'. The sample's own name and the depositors' Gene Expression Omnibus (GEO) record say it was cultured with a laminin coating, and the same condition at 24 hours, 's-microg_24h_laminin', is 'Laminin coated'. NASA's SampleTable file for the ground samples therefore puts the sample in the 1 hour non-coated group and has no 1 hour laminin group.

## Where

Study OSD-936, sample table s_OSD-936.txt, column 'Factor Value[Coating]', 1 of 16 rows: Source Name and Sample Name 's-microg_1h_laminin' (GEO sample GSM6938076). The same value is in the run sheet GLDS-764_rna_seq_bulkRNASeq_v2_runsheet_Ground.csv (column 'Factor Value[Coating]') and gives the group in the SampleTable file GLDS-764_rna_seq_SampleTable_Ground_GLbulkRNAseq.csv (column 'condition'); NASA's file list for OSD-936 carries these processed files under the name GLDS-764.

## What NASA's record says

In s_OSD-936.txt, 's-microg_1h_laminin' has 'Factor Value[Coating]' 'Non-coated', 'Factor Value[Altered Gravity]' 'uG by random positioning machine' and 'Factor Value[Altered Gravity Duration]' '1' hour. 's-microg_24h_laminin', '1g_laminin_1' and '1g_laminin_2' have 'Laminin coated'. In GLDS-764_rna_seq_SampleTable_Ground_GLbulkRNAseq.csv, 's-microg_1h' and 's-microg_1h_laminin' both have the same group, written in the contrasts file as '(Not Applicable & uG by random positioning machine & 1 hour & Non-coated)' and in the SampleTable with dots in place of spaces and symbols.

## What the independent source says

GEO series GSE222998: sample GSM6938076 has the title 'RNA_s-microg_1h_laminin' and the characteristics 'treatment: simulated microgravity with laminin-coating' and 'time: 1 h'. GSM6938077 ('RNA_s-microg_24h_laminin') has 'treatment: simulated microgravity with laminin-coating' and 'time: 24 h'. GSM6938072 ('RNA_s-microg_1h') has 'treatment: simulated microgravity'. Archive records read on 20 December 2026 (UTC).

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

**Basis note.** A further line from NASA's own files, which does not depend on expression: in the run sheet GLDS-764_rna_seq_bulkRNASeq_v2_runsheet_Ground.csv and in the assay table, the raw file of 's-microg_1h_laminin' is 'GLDS-764_rna-seq_SIYK103C_S99_L002_R1_001_raw.fastq.gz', in the file-name series SIYK103 with the three samples recorded as laminin coated (SIYK103A, SIYK103B, SIYK103E), while the other four samples recorded 'Non-coated' (1g_1, 1g_2, s-microg_1h, s-microg_24h) are SIYK101C to SIYK101F. This is a file-name series and no more.

## How we know

NASA's own sample name and the depositors' GEO title and treatment agree that the sample is laminin-coated, and only the Coating value differs. The name and GEO text are the evidence; expression data are consistent with laminin but could not decide.

## What is built on it

A NASA processed result is built on it: the SampleTable file GLDS-764_rna_seq_SampleTable_Ground_GLbulkRNAseq.csv has a 1 hour non-coated group of 2 samples, 's-microg_1h' and 's-microg_1h_laminin', and no 1 hour laminin group. In GLDS-764_rna_seq_contrasts_Ground_GLbulkRNAseq.csv, 8 of the 20 contrasts involve the 1 hour non-coated group.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. The sample's name and GEO treatment say laminin and its Coating value is 'Non-coated'. |
| Second, independent check | Confirmed. A separate run of the tool found the same row, the same GEO treatment and the same placement in the processed ground table. |
| Defence review | Stands. The defence review, a separate run of the tool arguing NASA's side, confirmed the row and the processed group, found no 1 hour laminin group, and found that only a statement from the laboratory that the coating was applied at 24 hours alone would change the finding, which would contradict the sample's own name and GEO treatment. |
| Reprocessing with corrected labels | Confirmed, with a caveat. The prediction written beforehand was that the sample would resemble the laminin samples. NASA's ground table holds 7 samples (1g_2 is not in it): the sample in question and 6 undisputed samples, 3 laminin coated and 3 non-coated. The nearest-centroid call for the sample was laminin (distance 4.5 against 60.6 for non-coated), and the leave-one-out call of the 6 undisputed samples was correct 6 of 6, but a permutation over the 20 possible labellings (3 against 3 among the 6) gives P = 0.10, so expression cannot exceed that with 6 undisputed samples. A second readout, the gene-by-gene difference between this sample and 's-microg_1h' compared with the laminin effect measured on the undisputed samples, correlated at r = 0.73 across genes but ranked 12th among the 42 ordered pairs of the 7 samples, so it did not decide. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service: 4 samples have 'laminin' in their name, 3 are 'Laminin coated' and 1 of 16 samples, s-microg_1h_laminin, is 'Non-coated'. |

## Limits

Expression cannot decide the coating of a single sample here: NASA's ground table has only 6 undisputed samples besides it, and the permutation gives P = 0.10. The finding rests on the sample's name and on the GEO title and treatment. No 1 hour laminin sample other than this one exists to compare against.

## Check it yourself

1. Open s_OSD-936.txt in study OSD-936 and find 's-microg_1h_laminin': 'Factor Value[Coating]' is 'Non-coated'; for 's-microg_24h_laminin' it is 'Laminin coated'.
2. Open GEO sample GSM6938076: the title is 'RNA_s-microg_1h_laminin' and the characteristic is 'treatment: simulated microgravity with laminin-coating'.
3. Open GLDS-764_rna_seq_SampleTable_Ground_GLbulkRNAseq.csv: 's-microg_1h_laminin' is in the same group as 's-microg_1h' (the group is written with dots in place of spaces and symbols; in the contrasts file it is '(Not Applicable & uG by random positioning machine & 1 hour & Non-coated)').
4. In GLDS-764_rna_seq_bulkRNASeq_v2_runsheet_Ground.csv compare the raw file names of the 8 rows: 's-microg_1h_laminin' has 'SIYK103C', as do 'SIYK103A' (1g_laminin_1), 'SIYK103B' (1g_laminin_2) and 'SIYK103E' (s-microg_24h_laminin), whereas 1g_1, 1g_2, s-microg_1h and s-microg_24h have 'SIYK101C' to 'SIYK101F'.

## Correction requested

In s_OSD-936.txt, column 'Factor Value[Coating]': row Sample Name s-microg_1h_laminin, present 'Non-coated', requested 'Laminin coated'. Make the same change in column 'Factor Value[Coating]' of GLDS-764_rna_seq_bulkRNASeq_v2_runsheet_Ground.csv, and regenerate the SampleTable file GLDS-764_rna_seq_SampleTable_Ground_GLbulkRNAseq.csv, GLDS-764_rna_seq_contrasts_Ground_GLbulkRNAseq.csv and GLDS-764_rna_seq_differential_expression_Ground_GLbulkRNAseq.csv so that the sample forms a 1 hour laminin group.

## Open for the depositing laboratory

The coating of the sample s-microg_1h_laminin from the depositors' records; the expression data of the 6 undisputed samples cannot decide it.

## Script and evidence

Script on the live record: [OSD-936_laminin_sample_recorded_noncoated.py](../../verification-kit/OSD-936_laminin_sample_recorded_noncoated.py). Evidence sheets: [LB10.md](../evidence/label-reading/verification_B/claims/LB10.md), [F4.md](../evidence/label-second-check-x9/claims/F4.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
