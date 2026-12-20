# R2-025, OSD-301: Treatment values 'Dry' and 'CAAT' exchanged on all 18 of 18 seed samples

*Finding R2-025 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-025 |
| Working id (needed only to find the evidence files) | LP01 |
| Studies | [OSD-301](https://osdr.nasa.gov/bio/repo/data/studies/OSD-301) |
| Seriousness | 1 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-301_treatment_dry_and_CAAT_exchanged.py](../../verification-kit/OSD-301_treatment_dry_and_CAAT_exchanged.py) |
| Evidence sheets | [LP01.md](../evidence/label-reading/verification_P/claims/LP01.md), [G1.md](../evidence/label-second-check-x10/claims/G1.md) |

## What is wrong

OSD-301 sequenced seeds of salad rocket (Eruca sativa, recorded under the taxon Eruca vesicaria) from three seed batches, nine as dry seeds and nine after 15 days of controlled artificial ageing treatment (CAAT). NASA's sample table gives the Treatment value 'CAAT' to the nine dry-seed samples and 'Dry' to the nine aged samples. The same samples' Source Names, Sample Names and raw-file names, and every archive record of the runs, say the opposite.

## Where

Study OSD-301, sample table s_OSD-301.txt, column 'Factor Value[Treatment]'; 18 of 18 rows: the nine rows whose Sample Name contains '_noCAAT_' (Eves_Miller_Seeds_CTRL_noCAAT_Rep1 to Rep3, Eves_Miller_Seeds_GC_noCAAT_Rep1 to Rep3, Eves_Miller_Seeds_FLT_noCAAT_Rep1 to Rep3) and the nine rows whose Sample Name contains '_CAAT_' (Eves_Miller_Seeds_CTRL_CAAT_Rep1 to Rep3, Eves_Miller_Seeds_GC_CAAT_Rep1 to Rep3, Eves_Miller_Seeds_FLT_CAAT_Rep1 to Rep3).

## What NASA's record says

On the nine '_noCAAT_' rows, whose Source Names read 'Eruca sativa dry seeds Earth-WS replicate 1' and so on, Factor Value[Treatment] is 'CAAT'. On the nine '_CAAT_' rows, whose Source Names read 'Eruca sativa CAAT 15d seeds Earth-WS replicate 1' and so on, it is 'Dry'. The raw-file names follow the Sample Names, for example GLDS-301_rna-seq_Eves_Miller_Seeds_CTRL_noCAAT_Rep1_SRR12079450_R1_raw.fastq.gz.

## What the independent source says

ENA and SRA records of the 18 runs (BioProject PRJNA606141), read on 19 December 2026 (UTC), matched to NASA's rows by the run accession in Comment[Original Submitted Sample Name]: the nine runs on NASA's '_noCAAT_' rows have experiment titles 'Illumina HiSeq 2500 sequencing: Eruca sativa dry seeds' followed by the batch and replicate (for example SRR12079450, 'Eruca sativa dry seeds Earth-WS replicate 1', library 'Earth-WS_ds_rep1') and belong to BioSample SAMN14086239 ('Eruca_sativa_dry_seed', age '3d'). The nine runs on NASA's '_CAAT_' rows have titles 'Illumina HiSeq 2500 sequencing: Eruca sativa CAAT 15d seeds' followed by the batch and replicate (for example SRR12079433, library 'Earth-WS_15d_rep1') and belong to BioSample SAMN14086240 ('Eruca_sativa_CAAT_15d_seed', age '3+15d CAAT'). The paper (Chandler et al. 2020, Life 10:49, PMID 32344775, PMC7235897) describes the design: 'the transcriptomes of the three seed batches (Space, Earth, Earth-WS), ‘dry seed’ without or with 15 days CAAT, were comparatively analyzed (six treatments, each with three replicates)'.

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

## How we know

The contradiction is inside each NASA row: the Source Name and Sample Name in the same row name the opposite treatment to the factor value. All depositor fields (run titles, library names, BioSamples) agree with NASA's names, so the factor column alone is wrong.

## What is built on it

No NASA processed table uses this value. NASA holds only the raw read files and the metadata for this study. Anyone who selects samples by Treatment, in the sample table or through NASA's metadata query service, receives the nine dry-seed samples as 'CAAT' and the nine aged samples as 'Dry'.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed: in 18 of 18 rows the Treatment value is the opposite of the treatment named in the row's Source Name, Sample Name and raw-file names, and in the run's archive title and BioSample. |
| Second, independent check | Confirmed: six naming fields from NASA and the archive agree with each other on 18 of 18 runs, and NASA's Treatment value disagrees with them on 18 of 18, in the sample table and in NASA's metadata query service alike. The Spaceflight factor, checked the same way, agrees on 18 of 18, which shows that the rows were matched correctly. |
| Defence review | Stands: 18 of 18 rows contradict NASA's own Source Name and Sample Name in the same row, so no matching of records can be blamed. The defence review's remaining objection is that no processed data use the value. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service and ENA: 18 of 18 rows carry the opposite Treatment from the one their own sample and source names state. Finding reproduced. |

## Limits

We did not test the sequence reads for the treatment, because no Eruca gene annotation was at hand; the direction of the error rests on NASA's own names and on every archive field, which all agree with one another.

## Check it yourself

1. Open s_OSD-301.txt from the OSD-301 metadata archive. The first data row has Source Name 'Eruca sativa dry seeds Earth-WS replicate 1', Sample Name 'Eves_Miller_Seeds_CTRL_noCAAT_Rep1' and Factor Value[Treatment] 'CAAT'.
2. In the same file, the row with Sample Name 'Eves_Miller_Seeds_CTRL_CAAT_Rep1' has Source Name 'Eruca sativa CAAT 15d seeds Earth-WS replicate 1' and Factor Value[Treatment] 'Dry'.
3. In ENA (www.ebi.ac.uk/ena), open run SRR12079450: experiment title 'Illumina HiSeq 2500 sequencing: Eruca sativa dry seeds Earth-WS replicate 1', library name 'Earth-WS_ds_rep1', sample SAMN14086239.

## Correction requested

In s_OSD-301.txt, column 'Factor Value[Treatment]': change 'CAAT' to 'Dry' on the nine rows whose Sample Name contains '_noCAAT_', and 'Dry' to 'CAAT' on the nine rows whose Sample Name contains '_CAAT_'. No other column changes. No processed table exists to regenerate.

## Open for the depositing laboratory

Nothing.

## Script and evidence

Script on the live record: [OSD-301_treatment_dry_and_CAAT_exchanged.py](../../verification-kit/OSD-301_treatment_dry_and_CAAT_exchanged.py). Evidence sheets: [LP01.md](../evidence/label-reading/verification_P/claims/LP01.md), [G1.md](../evidence/label-second-check-x10/claims/G1.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
