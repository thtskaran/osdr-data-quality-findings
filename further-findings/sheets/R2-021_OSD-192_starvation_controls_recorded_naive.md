# R2-021, 8 of 12 samples have group labels that conflict with the archive

*Finding R2-021 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands with a caveat**.*

| | |
|---|---|
| Public id | R2-021 |
| Working id (needed only to find the evidence files) | LB27 |
| Studies | [OSD-192](https://osdr.nasa.gov/bio/repo/data/studies/OSD-192) |
| Seriousness | 1 |
| Where the error is | Side not determined |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-192_starvation_controls_recorded_naive.py](../../verification-kit/OSD-192_starvation_controls_recorded_naive.py) |
| Evidence sheets | [LB27.md](../evidence/label-reading/verification_B/claims/LB27.md) |

## What is wrong

NASA's OSD-192 sample table records the four samples 'statocyst1 control 2015' to 'statocyst4 control 2015' as the Naive group (group 'NV', which NASA's protocol text defines as the Naive group; food and water deprivation 'No', housing 'Standard'), and the four samples 'st k14.2 control space', 'st k8 control space', 'st k3.2 control space' and 'st k7 control space' as group 'ST' (the Starvation group in NASA's protocol text). The sequence archive records the runs of the first four as 'ST group', 'starvation control group of snails', and of the second four as 'PF group (control in space)'. NASA's own study protocol text defines the Naive group as animals with food and water ad libitum, and the paper says that statocysts of two groups, PF-e and ST (n = 4 + 4), were frozen for sequencing, whereas NASA and the archive each hold three sets of four runs. A second, smaller discrepancy in the same assay table affects no group label: within the PF group NASA lists 'st experiment 5.1 space' as SRR5991570 and 'st experiment 4.2 space' as SRR5991571, and ENA's experiment titles give the reverse.

## Where

Study OSD-192, sample table s_OSD-192.txt, 8 of 12 rows: Sample Name 'statocyst1 control 2015', 'statocyst2 control 2015', 'statocyst3 control 2015', 'statocyst4 control 2015', 'st k14.2 control space', 'st k8 control space', 'st k3.2 control space' and 'st k7 control space'; columns 'Factor Value[Spaceflight]', 'Factor Value[Food Deprivation]', 'Factor Value[Water Deprivation]', 'Factor Value[Animal Housing]' and 'Parameter Value[Group]'. The other four rows, 'st experiment 4.1 space', 'st experiment 4.2 space', 'st experiment 5.1 space' and 'st experiment 5.2 space', are group 'PF' (the postflight group in NASA's protocol text) in NASA's table and in the archive. In the assay table a_OSD-192_transcription-profiling_rna-sequencing-(rna-seq)_Ion Proton.txt, column 'Raw Data File', 2 further rows, 'st experiment 5.1 space' and 'st experiment 4.2 space', are listed with the runs SRR5991570 and SRR5991571 (see the smaller discrepancy above). The same table links the first four to the raw files GLDS-192_transcriptomics_SRR5991567.fastq.gz, SRR5991568, SRR5991565 and SRR5991566 respectively.

## What NASA's record says

In s_OSD-192.txt each of the four rows has 'Factor Value[Spaceflight]' 'Naive', 'Factor Value[Food Deprivation]' 'No', 'Factor Value[Water Deprivation]' 'No', 'Factor Value[Animal Housing]' 'Standard' and 'Parameter Value[Group]' 'NV'. The four rows 'st k14.2 control space', 'st k8 control space', 'st k3.2 control space' and 'st k7 control space' have 'Ground Control', 'Yes', 'Yes', 'crowded' and 'ST'. The protocol text in i_Investigation.txt says: 'A Naïve group (NV, n = 15) of snails survived for 30 days under normal conditions (Light:Dark cycle was 12:12 and water and food were available ad libitum)' and 'A Starvation group (ST, n = 17) survived for 30 days at the Institute of Biomedical Problems (IMBP, Moscow) facilities as asynchronous control subjects under conditions more closely similar to the PF group, such as a congested habitat, no food or water except a bottom layer of wet paper, a fixed temperature, but a normal light/dark cycle.'.

## What the independent source says

ENA project PRJNA400816 lists the runs SRR5991567, SRR5991568, SRR5991565 and SRR5991566 with the experiment titles 'Ion Torrent Proton sequencing: statocyst1 control 2015', 'Ion Torrent Proton sequencing: statocyst2 control 2015', 'Ion Torrent Proton sequencing: statocyst3 control 2015' and 'Ion Torrent Proton sequencing: statocyst4 control 2015'; all four belong to BioSample SAMN07574201, whose name and sample alias are 'ST group', whose title is 'starvation control group of snails' and whose treatment is 'control'. The runs of the four 'control space' samples ('st k14.2 control space', 'st k8 control space', 'st k3.2 control space', 'st k7 control space') (SRR5991563, SRR5991564, SRR5991573, SRR5991574) belong to SAMN07574202, 'PF group (control in space)', treatment 'control in space'. ENA's experiment titles for SRR5991570 and SRR5991571 are 'Ion Torrent Proton sequencing: st experiment 4.2 space' and 'Ion Torrent Proton sequencing: st experiment 5.1 space'. The paper (Aseyev et al., Frontiers in Cellular Neuroscience 2017, PMID 29163058, PMC5672023) says: 'Statocysts of two groups, PF-e and ST (n = 4 + 4), were frozen' for sequencing, and 'we computed FPKM values for ST group ("control" samples) and PF-e group ("experiment" samples)'. Archive records read on 20 December 2026 (UTC).

## Where the error is, in our judgement

**Side not determined.**

Basis: NASA's record against the depositors' record alone.

## How we know

The assignment of the four 'statocyst control 2015' samples to the starvation group rests on the archive's annotation alone; the archive is taken as the reference here, and it could itself be the side in error, because its annotation of the four 'control space' samples ('PF group (control in space)') also differs from NASA's ('ST'). What is shown is that a sequenced Naive group does not fit the paper's statement that statocysts of two groups, PF-e and ST (n = 4 + 4), were frozen for sequencing; the paper does not say which four samples are ST, and the depositors' own record of which runs belong to which group would decide it.

## What is built on it

No NASA processed table uses this value. The live file list of OSD-192 holds the metadata archive and raw read files only.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed. The four rows carry the Naive values listed above, and the archive annotates the same four runs as the starvation group. |
| Blind check | Confirmed in part. A separate run of the tool that was asked to compare the group, feeding and housing fields of each sample with the archive experiment titles and the paper, and was not told what we had found, reported that 8 of 12 samples have a group assignment that conflicts with the archive's annotation: the four 'statocyst control 2015' samples and the four 'control space' samples. That run said that this cannot be settled from public records, because the paper does not say which set of four is ST. The scoring of the blind check rated the answer as agreeing in part and added that a sequenced Naive group contradicts the paper's two sequenced groups. |
| Defence review | Stands. The defence review, a separate run of the tool arguing NASA's side, found the ENA alias 'ST group' and the title 'starvation control group of snails' on exactly the four 'statocyst control 2015' runs, the paper's PF-e and ST (4 + 4) sequencing statement, and NASA's protocol definition of Naive as ad libitum; it found nothing that would change the finding. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service and ENA: 4 of 12 samples are recorded Naive with no deprivation, and the archive has a starvation (ST) group of 4 runs, the same four. |

## Limits

The paper's design is four PF-e and four ST samples, while NASA's table and the archive each hold three sets of four runs, so neither side's labels can be carried over to all twelve rows without leaving four runs that the paper does not describe. The paper does not say which set of four is ST, and the public records cannot settle it; the archive is the only reference for the assignment and could itself be in error.

## Check it yourself

1. Open s_OSD-192.txt in study OSD-192 and read the row 'statocyst1 control 2015': 'Factor Value[Spaceflight]' 'Naive', 'Factor Value[Food Deprivation]' 'No', 'Parameter Value[Group]' 'NV'.
2. Open ENA run SRR5991567 (project PRJNA400816): the experiment title is 'Ion Torrent Proton sequencing: statocyst1 control 2015', the sample alias is 'ST group' and the sample title is 'starvation control group of snails'.
3. Open i_Investigation.txt in OSD-192 and read the Study Protocol Description: the Naive group had food and water ad libitum.
4. On ENA open runs SRR5991570 and SRR5991571 (project PRJNA400816): the experiment titles are 'Ion Torrent Proton sequencing: st experiment 4.2 space' and '... st experiment 5.1 space' respectively, whereas in the assay table of OSD-192 'st experiment 5.1 space' has SRR5991570 and 'st experiment 4.2 space' has SRR5991571.

## Correction requested

No value can be requested yet; the correction is requested after the depositors have answered. Applying the archive's labels to the four 'statocyst control 2015' rows alone would give eight rows labelled 'ST', where the paper has four ST samples; applying them to all twelve rows would give the four 'control space' rows the group 'PF group (control in space)', which the paper does not describe. The twelve rows as they stand: 'statocyst1 control 2015' to 'statocyst4 control 2015' are 'NV' in NASA's table and 'ST group' in the archive; 'st k14.2 control space', 'st k8 control space', 'st k3.2 control space' and 'st k7 control space' are 'ST' in NASA's table and 'PF group (control in space)' in the archive; 'st experiment 4.1 space', 'st experiment 4.2 space', 'st experiment 5.1 space' and 'st experiment 5.2 space' are 'PF' in both. We ask NASA to obtain from the depositors which set of four runs is the ST group of the paper and what the other set of four is, and then to set 'Factor Value[Spaceflight]', 'Factor Value[Food Deprivation]', 'Factor Value[Water Deprivation]', 'Factor Value[Animal Housing]' and 'Parameter Value[Group]' of s_OSD-192.txt for the eight rows accordingly. Separately, for the smaller discrepancy, to be confirmed by the depositors: in the assay table, column 'Raw Data File', row 'st experiment 5.1 space', present 'GLDS-192_transcriptomics_SRR5991570.fastq.gz', requested 'GLDS-192_transcriptomics_SRR5991571.fastq.gz'; row 'st experiment 4.2 space', present 'GLDS-192_transcriptomics_SRR5991571.fastq.gz', requested 'GLDS-192_transcriptomics_SRR5991570.fastq.gz'. When a value is set, the cells that follow it change with it where they exist. After 'Factor Value[Spaceflight]' the 'Term Source REF' and 'Term Accession Number' are empty for 'Ground Control' and 'Naive' and are 'MESH' and 'http://purl.bioontology.org/ontology/MESH/D013026' for 'Space Flight'. After 'Factor Value[Animal Housing]' they are 'NCIT' and 'http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl#C44275' for 'Standard' and 'ENVO' and 'http://purl.obolibrary.org/obo/PATO_0000619' for 'crowded'. After 'Factor Value[Food Deprivation]', 'Factor Value[Water Deprivation]' and 'Parameter Value[Group]' they are empty. NASA's Open Science Data Repository (OSDR) lists no processed table for OSD-192, so none needs regeneration.

## Open for the depositing laboratory

Which set of four runs is the ST group of the paper, what the third set of four runs is, which group each of the 'statocyst1 control 2015' to 'statocyst4 control 2015' and 'st k14.2 control space', 'st k8 control space', 'st k3.2 control space', 'st k7 control space' samples belongs to, and why the paper counts eight sequenced samples where the archive holds twelve runs. Whether the archive's group labels for the twelve runs are correct.

## Script and evidence

Script on the live record: [OSD-192_starvation_controls_recorded_naive.py](../../verification-kit/OSD-192_starvation_controls_recorded_naive.py). Evidence sheets: [LB27.md](../evidence/label-reading/verification_B/claims/LB27.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
