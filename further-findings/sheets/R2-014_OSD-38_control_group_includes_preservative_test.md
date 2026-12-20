# R2-014, Ground-control group of six includes three samples of a separate RNAlater preservation test

*Finding R2-014 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-014 |
| Working id (needed only to find the evidence files) | TP01 |
| Studies | [OSD-38](https://osdr.nasa.gov/bio/repo/data/studies/OSD-38) |
| Seriousness | 1 |
| Where the error is | NASA's record |
| What is built on it | a NASA processed result |
| Script on the live record | [OSD-38_control_group_includes_preservative_test.py](../../verification-kit/OSD-38_control_group_includes_preservative_test.py) |
| Evidence sheets | [TP01.md](../evidence/third-batch/plants/claims/TP01.md), [D1.md](../evidence/third-batch/x7/claims/D1.md) |

## What is wrong

NASA's processed group 'Ground Control & RNALater' holds six samples: the three ground controls of the BRIC-20 spaceflight experiment (BRIC: Biological Research in Canisters) and the three RNAlater samples of a separate laboratory test of preservatives, published in 2017. The two experiments share the factor values 'Ground Control' and 'RNALater' in NASA's sample table, and no field separates them, so NASA's flight-against-ground comparison uses six controls where the flight paper used three. No single value in NASA's record is wrong; the fault is the grouping, which puts three samples of the preservation test with the flight experiment's ground controls.

## Where

Study OSD-38: sample table s_OSD-38.txt, columns 'Factor Value[Spaceflight]' and 'Factor Value[Sample Preservation Method]'; SampleTable file GLDS-38_rna_seq_SampleTable_GLbulkRNAseq.csv, column 'condition'. Rows: 3 of the 6 samples in group 'Ground.Control...RNALater' (the study has 12 RNA-seq samples in all): Atha_WT-Col-0_sl_RNAlat_Rep1_rl1, Atha_WT-Col-0_sl_RNAlat_Rep2_rl2, Atha_WT-Col-0_sl_RNAlat_Rep3_rl3. The other three members are the flight experiment's ground controls Atha_WT-Col-0_sl_GC_Rep1_G2S1, Atha_WT-Col-0_sl_GC_Rep2_G2S2 and Atha_WT-Col-0_sl_GC_Rep3_G2S3.

## What NASA's record says

In s_OSD-38.txt the rows Atha_WT-Col-0_sl_RNAlat_Rep1_rl1 to Rep3_rl3 (Source Names 'rl-1', 'rl-2', 'rl-3') have Factor Value[Spaceflight] 'Ground Control' and Factor Value[Sample Preservation Method] 'RNALater', the same values as Atha_WT-Col-0_sl_GC_Rep1_G2S1 to Rep3_G2S3 (Source Names 'Group-2.Subject-1' to 'Group-2.Subject-3'). GLDS-38_rna_seq_SampleTable_GLbulkRNAseq.csv gives all six the condition 'Ground.Control...RNALater'. NASA's own file GLDS-38_rna-seq_SampleIndex_controls.pdf lists rl-1 to rl-3 together with n2-1 to n2-3 (the liquid-nitrogen samples) as one six-sample index pool, with 17,034,806 to 30,462,128 aligned read pairs, at least 27,723 genes detected, at least 15,007 genes at 5 counts per million or more, and a ribosomal fraction of at most 0.0191.

## What the independent source says

The preservation test is Kruse et al. 2017, PLoS One 12:e0175943 (PMID 28423006, PMC5397022), whose data statement reads 'All datasets are available on NASA's GeneLab data repository under accession GLDS-38'. Its methods: seedlings on 60 mm Petri plates; 'After 72 hours, half of the samples were fixed in RNAlater for 12 hours prior to freezing at -80°C, while the remaining seedlings were snap-frozen in liquid nitrogen.' Its results give the numbers in NASA's index file: 'Between 17 and 30 million read pairs for each biological replicate were aligned to the TAIR10 assembly using STAR.', 'For each replicate, at least 27,000 unique genes were detected using HTSeq, with at least 15,000 per replicate at greater than 5 counts per million.' and 'The ribosomal fraction was below 2% in all replicates.' The flight paper, Kruse et al. 2020, BMC Plant Biol 20:237 (PMID 32460700, PMC7251690), keeps the test as a separate control: 'In addition to the Kennedy Ground control, two additional controls were set up to check if the spaceflight hardware or the preservative RNAlater were causing any significant changes in the transcriptome and proteome of Arabidopsis seedlings.' It uses them only in a decision rule on which genes to retain (section 'Exclusions based on control experiments'). Both papers were read on 19 December 2026 (UTC).

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

**Basis note.** The fault is a missing factor, not a wrong value. NASA's index file GLDS-38_rna-seq_SampleIndex_controls.pdf lists rl-1 to rl-3 with n2-1 to n2-3 as one six-sample sequencing pool that holds none of the flight experiment's samples, while NASA's SampleTable file GLDS-38_rna_seq_SampleTable_GLbulkRNAseq.csv groups rl1 to rl3 with the flight experiment's ground controls; the depositors' own record of the two experiments is the 2017 paper (Kruse et al., PLoS One 12:e0175943), which places its data in GLDS-38.

## How we know

The depositors' sample names (rl-1 to rl-3, n2-1 to n2-3), both papers and NASA's own index file distinguish the preservation test from the flight experiment; NASA's sample table gives the two experiments the same factor values, and NASA's processing builds groups from factor values. The rl samples were grown on the ground and fixed in RNAlater, so what is missing is not a corrected value but a factor that separates the experiments. NASA's record lists the 2017 paper first among the study's publications and holds the index file, so the information that separates the experiments is in NASA's record.

## What is built on it

A NASA processed result is built on it: the differential-expression tables GLDS-38_rna_seq_differential_expression_GLbulkRNAseq.csv and GLDS-38_rna_seq_differential_expression_rRNArm_GLbulkRNAseq.csv compute four of their six contrasts against the six-sample group: '(Space Flight & RNALater)v(Ground Control & RNALater)', '(Ground Control & Liquid Nitrogen)v(Ground Control & RNALater)' and their two reverses; in both tables 'Group.Mean_(Ground Control & RNALater)' equals the mean of all six samples. NASA's flight-against-ground fold changes therefore follow the extra samples: in the defence review's recomputation from NASA's counts (one method for every choice: a moderated t-test on TMM-normalized log2 counts per million), the fold changes with NASA's six-sample group correlate 0.887 with those against the flight paper's three ground controls, and 0.934 to 0.975 with those against each of the other 19 choices of three of the six samples. We state no change in the number of significant genes, because the number obtained with the paper's three controls lies within the range obtained with the other choices of three.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. Within NASA's six-sample group, the three rl samples against the three ground controls differ in 2,185 genes at adjusted p below 0.05 (a port of DESeq2 on NASA's counts), while the other nine three-against-three divisions of the same six samples give 0 to 108. |
| Second, independent check | Confirmed. On a distance measure across the expressed genes, the division of the rl samples from the ground controls ranks first of the 10 possible divisions (pseudo-F 2.50 against 1.18 for the next), and still first after the ground-control libraries were thinned to the rl samples' sequencing depth (20 of 20 repeats). |
| Defence review | Stands with a caveat. By a third method, the rl-against-ground-control division is again the strongest of the 10 (104 genes; next 1). The defence review's objection: both factor values are true of the rl samples, NASA's processing groups samples by factor values, and the deposit supplied no factor for the experiment. The defence review concluded that no change in gene count can be stated. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service: group 'Ground.Control...RNALater' has 6 samples, 3 of them named RNAlat, while every other group has 3. Finding reproduced (group membership only; the recomputed fold changes are not scripted). |

## Limits

That rl-1 to rl-3 are the 2017 preservation test rests on their names, on NASA's index file and on the match with the numbers the 2017 paper reports; the depositing laboratory has not confirmed it. With three samples per set, a division test can at best show that this division is the strongest of the ten possible.

## Check it yourself

1. Open GLDS-38_rna_seq_SampleTable_GLbulkRNAseq.csv in study OSD-38: six rows have condition 'Ground.Control...RNALater'; three are Atha_WT-Col-0_sl_GC_Rep1_G2S1 to Rep3_G2S3 and three are Atha_WT-Col-0_sl_RNAlat_Rep1_rl1 to Rep3_rl3.
2. Open GLDS-38_rna-seq_SampleIndex_controls.pdf in the same study: rl-1 to rl-3 and n2-1 to n2-3 form one six-sample index pool, with 17,034,806 to 30,462,128 aligned read pairs.
3. Open Kruse et al. 2017 (PLoS One 12:e0175943, PMC5397022), Methods and Results: Petri plates, 72 hours, RNAlater against liquid nitrogen, 'Between 17 and 30 million read pairs for each biological replicate were aligned', data in GLDS-38.
4. Open Kruse et al. 2020 (BMC Plant Biol 20:237, PMC7251690), section 'Exclusions based on control experiments': the preservative study is a separate control used to decide which genes to keep.

## Correction requested

In s_OSD-38.txt add a factor that separates the two experiments, declared under Study Factor Name in i_Investigation.txt, and add the same column to the run sheet GLDS-38_rna_seq_bulkRNASeq_v2_runsheet.csv; for example Factor Value[Experiment] (present: neither file has such a column). Requested values: 'BRIC-20 spaceflight experiment' on the six rows Atha_WT-Col-0_sl_FLT_Rep1_G1S1, Atha_WT-Col-0_sl_FLT_Rep2_G1S2, Atha_WT-Col-0_sl_FLT_Rep3_G1S3, Atha_WT-Col-0_sl_GC_Rep1_G2S1, Atha_WT-Col-0_sl_GC_Rep2_G2S2 and Atha_WT-Col-0_sl_GC_Rep3_G2S3; 'RNAlater preservation test' on the six rows Atha_WT-Col-0_sl_RNAlat_Rep1_rl1, Atha_WT-Col-0_sl_RNAlat_Rep2_rl2, Atha_WT-Col-0_sl_RNAlat_Rep3_rl3, Atha_WT-Col-0_sl_LN2_Rep1_n2-1, Atha_WT-Col-0_sl_LN2_Rep2_n2-2 and Atha_WT-Col-0_sl_LN2_Rep3_n2-3. The 24 protein-assay rows of s_OSD-38.txt (the same twelve Sample Names followed by '_membrane' or '_soluble') carry the same factor values and should receive the value of the sample they are named for. Then regenerate GLDS-38_rna_seq_SampleTable_GLbulkRNAseq.csv, GLDS-38_rna_seq_contrasts_GLbulkRNAseq.csv, GLDS-38_rna_seq_differential_expression_GLbulkRNAseq.csv and GLDS-38_rna_seq_differential_expression_rRNArm_GLbulkRNAseq.csv, so that the flight-against-ground contrast uses Atha_WT-Col-0_sl_GC_Rep1_G2S1 to Rep3_G2S3 only as ground controls, and the RNAlater-against-liquid-nitrogen contrast uses rl1 to rl3 against n2-1 to n2-3.

## Open for the depositing laboratory

Whether rl-1 to rl-3 and n2-1 to n2-3 are the 2017 preservation test, and what their true growth time, hardware and dates are. NASA's rows give them the flight rows' values ('BRIC-PDFU', initiation '10-Jan-15', completion '13-Jan-15', growth time 76 with Unit 'hour'); the 2017 paper gives 72 hours of growth on Petri plates and names no hardware or dates.

## Script and evidence

Script on the live record: [OSD-38_control_group_includes_preservative_test.py](../../verification-kit/OSD-38_control_group_includes_preservative_test.py). Evidence sheets: [TP01.md](../evidence/third-batch/plants/claims/TP01.md), [D1.md](../evidence/third-batch/x7/claims/D1.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
