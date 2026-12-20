# R2-018, Sequencing runs of two of four OSD-86 samples, controlMe and microgHm, are exchanged

*Finding R2-018 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-018 |
| Working id (needed only to find the evidence files) | LB01 |
| Studies | [OSD-86](https://osdr.nasa.gov/bio/repo/data/studies/OSD-86) |
| Seriousness | 1 |
| Where the error is | NASA's record, on the depositors' record alone; to be confirmed by the depositor |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-86_runs_of_two_groups_exchanged.py](../../verification-kit/OSD-86_runs_of_two_groups_exchanged.py) |
| Evidence sheets | [LB01.md](../evidence/label-reading/verification_B/claims/LB01.md), [F1.md](../evidence/label-second-check-x9/claims/F1.md) |

## What is wrong

NASA's assay table lists for the sample 'controlMe' (1G, 5-mC antibody) the two runs that the Gene Expression Omnibus (GEO), BioSample and the European Nucleotide Archive (ENA) give to the sample 'microgHm' (microgravity, 5-hmC antibody; 5-hmC is 5-hydroxymethylcytosine, 5-mC is 5-methylcytosine), and for 'microgHm' the two runs they give to 'controlMe'. The runs of 'controlHm' and 'microgMe' agree with the archive. 4 of the 8 runs listed are therefore attached to the wrong sample.

## Where

Study OSD-86. Assay table a_OSD-86_dna-methylation-profiling_dip-seq_illumina.txt, columns 'Sample Name' and 'Raw Data File'; sample table s_OSD-86.txt, columns 'Sample Name', 'Factor Value[Microgravity Simulation]' and 'Factor Value[Antibody]'. 2 of 4 samples, 4 of 8 runs: sample 'controlMe' (runs SRR1781973 and SRR1781974) and sample 'microgHm' (runs SRR1781975 and SRR1781976).

## What NASA's record says

Assay table: 'controlHm' has SRR1781971 and SRR1781972; 'controlMe' has SRR1781973 and SRR1781974; 'microgHm' has SRR1781975 and SRR1781976; 'microgMe' has SRR1781977 and SRR1781978 (file names 'GLDS-86_epigenomics_' followed by the run accession and '_1.fastq.gz' or '_2.fastq.gz'). Sample table: 'controlMe' has Factor Value[Microgravity Simulation] '1G by HARV' (HARV is the rotating suspension culture bioreactor named in the study's protocol text) and Factor Value[Antibody] '5-mC monoclonal antibody'; 'microgHm' has 'uG by HARV' and '5-hmC monoclonal antibody'.

## What the independent source says

ENA project PRJNA274134, read on 20 December 2026 (UTC): SRR1781971 and SRR1781972 are sample alias GSM1598200, title 'controlHm'; SRR1781973 and SRR1781974 are GSM1598201, title 'microgHm'; SRR1781975 and SRR1781976 are GSM1598202, title 'controlMe'; SRR1781977 and SRR1781978 are GSM1598203, title 'microgMe'. GEO sample GSM1598201 (title 'microgHm') has 'antibody: 5-hmC monoclonal antibody', BioSample SAMN03322756, SRA experiment SRX861044 and supplementary files 'GSM1598201_microgHm_A_rpm.wig.gz' and 'GSM1598201_microgHm_B_rpm.wig.gz'; GSM1598202 (title 'controlMe') has 'antibody: 5-mC monoclonal antibody', BioSample SAMN03322759 and SRX861045.

## Where the error is, in our judgement

**NASA's record, on the depositors' record alone; to be confirmed by the depositor.**

Basis: NASA's record against the depositors' record alone.

## How we know

GEO, BioSample and ENA give the same assignment of runs to samples, and the depositors' per-sample files carry the sample names; these records belong to one deposit. We take the archive as the reference; it could itself be the side in error, and reads cannot show which sample a run belongs to.

## What is built on it

No NASA processed table uses this value. The files NASA lists for OSD-86 are the raw read files; a user who takes NASA's 'controlMe' files gets reads that the archive attributes to the microgravity 5-hmC sample, and the reverse.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. 4 of 8 runs are listed under the sample that the archive gives to the other group. |
| Second, independent check | Confirmed. A separate run of the tool read GEO, BioSample and ENA again and found that the three archive records (one deposit) give the same sample for each run. |
| Defence review | Stands with a caveat. The objection is that the assay table's file names ('GLDS-86_epigenomics_SRR1781971_1.fastq.gz' and so on) do not match NASA's file list ('GLDS-86_DIP-seq_SRR1781971_1.fastq.gz' and so on), so the table may be stale; the exchange of run numbers between the two samples is in the table as it stands. Reads were not examined in this review. |
| Read-level comparison | The first reads of each NASA read file were compared, read by read in order, with the ENA run of the same accession: 15 of 15 files that could be read match, 7 of 8 runs on both mates and 8 of 8 runs on at least one mate. The second mate of SRR1781978 could not be fetched; NASA's file list does not contain it. Each readable NASA file is therefore the run it is named for. This test cannot show which sample a run belongs to; that rests on the archive's records. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service and the archive: reproduced; 4 of the 8 runs listed in the assay table are listed under a sample other than the one ENA names, 2 of 4 samples affected. |

## Limits

The assay table's file names differ from NASA's file list, so a curator may consider the table stale. Which sample a run belongs to rests on the archive's records, not on the reads. Only the first 350 KB of each read file was compared. NASA's raw files for the runs SRR1781971 to SRR1781976 are 16% to 65% of the size of ENA's files of the same accession (for example SRR1781973_1: 1.48 GB at NASA, 3.77 GB at ENA), while those for SRR1781977 and SRR1781978 are within 1%; we did not examine the cause.

## Check it yourself

1. On GEO open sample GSM1598201: title 'microgHm', 'antibody: 5-hmC monoclonal antibody'. Its SRA experiment SRX861044 lists the runs SRR1781973 and SRR1781974. GSM1598202 (title 'controlMe', 'antibody: 5-mC monoclonal antibody', SRA experiment SRX861045) lists SRR1781975 and SRR1781976.
2. In study OSD-86 open the assay table a_OSD-86_dna-methylation-profiling_dip-seq_illumina.txt: in column 'Raw Data File', SRR1781973 and SRR1781974 are listed on the row 'controlMe', and SRR1781975 and SRR1781976 on the row 'microgHm'.

## Correction requested

In the assay table a_OSD-86_dna-methylation-profiling_dip-seq_illumina.txt, column 'Raw Data File'. Row 'controlMe': present 'GLDS-86_epigenomics_SRR1781973_1.fastq.gz, GLDS-86_epigenomics_SRR1781973_2.fastq.gz, GLDS-86_epigenomics_SRR1781974_1.fastq.gz, GLDS-86_epigenomics_SRR1781974_2.fastq.gz'; requested the same four names with SRR1781975 and SRR1781976 in place of SRR1781973 and SRR1781974. Row 'microgHm': present the names with SRR1781975 and SRR1781976; requested the names with SRR1781973 and SRR1781974. Rows 'controlHm' and 'microgMe' do not change. We ask first for the depositors' confirmation (see the open question for the laboratory), then for this change. Second request, independent of the first: in the same column all names begin 'GLDS-86_epigenomics_', while NASA's file list for OSD-86 names the files 'GLDS-86_DIP-seq_<run>_1.fastq.gz' and '_2'; we ask that the table name the files as they are listed. No processed table exists for this study.

## Open for the depositing laboratory

Confirmation by the depositors that runs SRR1781973 and SRR1781974 are sample 'microgHm' (microgravity, 5-hmC antibody) and that runs SRR1781975 and SRR1781976 are sample 'controlMe' (1G, 5-mC antibody).

## Script and evidence

Script on the live record: [OSD-86_runs_of_two_groups_exchanged.py](../../verification-kit/OSD-86_runs_of_two_groups_exchanged.py). Evidence sheets: [LB01.md](../evidence/label-reading/verification_B/claims/LB01.md), [F1.md](../evidence/label-second-check-x9/claims/F1.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
