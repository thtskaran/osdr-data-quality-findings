# Claim texts, part A (sure flags)
CL = {}
def add(id, study, title, verdict, tier, status, rows, readers, text):
    CL[id] = dict(id=id, study=study, title=title, verdict=verdict, tier=tier, status=status, rows=rows, readers=readers, text=text)

CK = "label-reading/verification_B/checks/"
TB = "label-reading/tables/"
EX = "downloads/"

add("LB01","OSD-86","Two groups exchanged: sequencing runs of 'controlMe' and 'microgHm' are each other's","CONFIRMED","1","new","4 of 8 runs (2 of 4 samples)","R3",f"""
## What NASA's record says
`data/OSD-86/OSD-86_metadata_OSD-86-ISA/a_OSD-86_dna-methylation-profiling_dip-seq_illumina.txt` (Raw Data File column) gives:
controlHm = SRR1781971, SRR1781972; controlMe = SRR1781973, SRR1781974; microgHm = SRR1781975, SRR1781976; microgMe = SRR1781977, SRR1781978.
`s_OSD-86.txt`: controlMe = Factor Value[Microgravity Simulation] "1G by HARV", Antibody "5-mC monoclonal antibody"; microgHm = "uG by HARV", "5-hmC monoclonal antibody".
The live service (metadata JSON and live ISA zip, fetched 19 Dec 2026 15:46 UTC; ISA zip `date_updated` 2024-09-06) is identical to the local copy of 17 Dec (`{CK}live_isa_diff.out`).

## What the archive says
ENA run table for PRJNA274134 (fetched live, `{EX}ena/PRJNA274134.tsv`, and the saved `downloads/run_SRR14904075_50.tsv`):
SRR1781971, 972 = GSM1598200 "controlHm" (SAMN03322758); SRR1781973, 974 = GSM1598201 "microgHm" (SAMN03322756); SRR1781975, 976 = GSM1598202 "controlMe" (SAMN03322759); SRR1781977, 978 = GSM1598203 "microgMe" (SAMN03322757).
GEO GSM1598201 (`{EX}geo/GSM1598201.txt`): title microgHm, "antibody: 5-hmC monoclonal antibody", SRA relation SRX861044, supplementary files `GSM1598201_microgHm_A_rpm.wig.gz` and `..._B_...` (the A and B runs). GSM1598202: title controlMe, "antibody: 5-mC", SRX861045, `GSM1598202_controlMe_A/B_rpm.wig.gz`.
Three archive records (GEO, BioSample, ENA) agree with each other.

## What it should say
controlHm: SRR1781971, 972 (unchanged). microgHm: SRR1781973, 974. controlMe: SRR1781975, 976. microgMe: SRR1781977, 978 (unchanged).
NASA listed the runs in the order of its own sample table (controlHm, controlMe, microgHm, microgMe); the archive's runs run in the order controlHm, microgHm, controlMe, microgMe.

## How we know
`{CK}`: no code is needed beyond reading the tables; the exact comparison is the two lists above (NASA assay table lines 2 to 5; ENA columns run_accession, sample_title). Run's table `{TB}OSD-86.csv` rows controlMe and microgHm show the archive titles exchanged.
Independent evidence that the archive side is right: the depositor's own per-sample wig files for GSM1598201/202 carry the sample name in the file name and the two replicate runs (A, B); the SRA experiment for each GSM lists exactly those two runs. I did not read the sequence reads, so the residual possibility that the depositor's SRA mapping is itself wrong is not excluded; nothing in the records suggests it. A read-level 5-mC against 5-hmC test was not attempted (the enrichment difference is too weak to separate two libraries without the matching reference).

## How many rows
2 of 4 samples (4 of 8 runs). The other two samples (controlHm, microgMe) are right.

## Who is wrong
NASA's assay table (the run-to-sample assignment). The archive records are consistent.

## What it does to an analysis
Every file NASA offers for this study is a raw FASTQ (16 files; no processed table). A user who takes NASA's "controlMe" (1 g, 5-mC) files gets the microgravity 5-hmC reads, and the reverse. The 1 g against microgravity comparison within each antibody is wrong for both antibodies: the 5-mC pair is (microgMe, microgHm-reads) and the 5-hmC pair is (controlHm, controlMe-reads). The group and the antibody are both wrong for these two samples. Tier 1.
Side observation (tier 3, NASA internal): the live file list names the files `GLDS-86_DIP-seq_SRR17819xx_{{1,2}}.fastq.gz` while the ISA assay table lists `GLDS-86_epigenomics_SRR17819xx_...` (live file list `{EX}live_files_86.json`).

## Five-minute check
1. Open `https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJNA274134&result=read_run&fields=run_accession,sample_title,sample_alias` and read the rows for SRR1781973 to SRR1781976: 973 and 974 are "microgHm", 975 and 976 are "controlMe".
2. Open the assay table of OSD-86 in a spreadsheet: SRR1781973 and 974 are listed on the row "controlMe", 975 and 976 on "microgHm".

## Correction to request
In `a_OSD-86_...dip-seq_illumina.txt` swap the Raw Data File entries of the rows controlMe and microgHm (and any copy of that assignment in file records that name the sample). Nothing else changes.

## Verdict
CONFIRMED, tier 1, NEW. Confidence high for "NASA's run assignment differs from three archive records"; medium-high for "the archive is right" (not tested on reads).
""")

add("LB02","OSD-280","Three astronaut samples 'pre-flight' at NASA, collected in flight per the archive","CONFIRMED","1","new","3 of 91","R3",f"""
## What NASA's record says
`data/OSD-280/OSD-280_metadata_OSD-280-ISA/s_OSD-280.txt`: Factor Value[Time] = "pre-flight" for SRR8985925 (SAMN11515304), SRR8985945 (SAMN11515313), SRR8985898 (SAMN11515323); the fourth sample with the same time tag, SRR8985928 (SAMN11515262), is "during flight". Live ISA (fetched 19 Dec 2026, `date_updated` 2026-07-09) identical.

## What the archive says
BioSample records: flight_time_ref "R-14", collection_point "in", geo_loc_name "USA: International Space Station" for all four (subjects 5, 6, 7 and 1). Every other pre-flight sample is flight_time_ref L-60 to L-240, collection_point "pre", geo_loc_name "USA".
Counts over all 91 (`{CK}lb_280_counts.out`): pre-flight 28 as NASA labels them, of which 25 are L- tags with collection_point "pre" and 3 are R-14 with collection_point "in".

## What it should say
"during flight" for the three samples (time tag R-14 is "return minus 14 days", that is 14 days before landing, collected on board). NASA's own table already labels the fourth R-14 sample, and the two R-1 samples, "during flight".

## How we know
Independent of both records: the paper (Urbaniak et al., Microbiome 2020, PMC7171750), Methods, "Saliva sample collection": samples were collected "(i) two times pre-flight, at 180 days (L-180) and 90 (L-90) days before launch, (ii) three times during flight, at early (1-2 months on ISS) and mid (2-4 months on ISS), and late (10 days before landing) time points and (iii) four times post-flight ...". A sample 14 days before landing cannot be pre-flight under any reading of that scheme. The naming rule (L- = before launch, R- = relative to return) is the archive's own, and NASA uses it correctly for the other 88 samples (`{CK}lb_280_counts.out`).
Possible innocent explanations: the R-14 tag is a typo for L-14 (no pre-flight time points other than L-60 to L-240 exist; the BioSample location is the ISS and collection_point is "in"); a late-flight sample reassigned by the authors to a baseline (nothing in the paper says so). Neither is supported.

## How many rows
3 of 91 in NASA's Time factor (pre-flight 28 becomes 25; during flight 22 becomes 25).

## Who is wrong
NASA's Factor Value[Time] for these three rows (curation of the tag R-14); the archive is right.

## What it does to an analysis
NASA's study page and any user grouping by Time puts three in-flight samples (subjects 5, 6, 7) into the pre-flight baseline. The study has no processed group comparison files (amplicon counts and taxonomy tables only), so the error is in the factor group a user will use, not in a NASA contrast. Tier 1 by the factor (as OSD-532 in the earlier batch); a stricter reading would call it tier 2 because no NASA-generated contrast depends on it.

## Five-minute check
Open `https://www.ncbi.nlm.nih.gov/biosample/SAMN11515304` (and 11515313, 11515323): attributes flight_time_ref R-14, collection_point in, ISS. Then find SRR8985925 in the OSD-280 sample table: Time = pre-flight.

## Correction to request
Set Factor Value[Time] to "during flight" for SRR8985925, SRR8985945, SRR8985898.

## Verdict
CONFIRMED, tier 1, NEW. Confidence high.
""")

add("LB03","OSD-72","Four mice BALB/c at NASA, C57BL/6 in the archive","NOT CONFIRMED","3","archive wrong","4 of 50","R3",f"""
## What NASA's record says
`s_OSD-72.txt`: Factor Value[Strain] "BalbC/ByJ" (Jackson Laboratory, 18 weeks, female) for SAMN03652392 to SAMN03652395 (GSM1680235 to 238; GEO titles CC.RE, LUN.RE, SHAM.CC, SHAM.LUN; Brookhaven experiment).

## What the archive says
GEO characteristics "strain: C57BL/6" on those four records, and on all 46 other records including the rats ("strain: Sprague-Dawley" for the rats only) and the shuttle mice (C57BL/6, which is right for them).

## How we know (independent of both)
The paper (Alauzet et al., PLoS One 2015, PMC4470690; PubMed 26083373) abstract: "2) high LET 38 Si particle exposure (0.050 Gy), 1/6 G partial weight bearing (PWB), and a combination ... in female BalbC/ByJ mice; and 3) 13 d spaceflight in female C57BL/6 mice." NASA agrees with the paper. The archive's C57BL/6 for the four Brookhaven mice is a template carried down from the shuttle-mouse records.
The study is a gut microbiota (16S) study, so host strain cannot be tested from the data; no label-free test was possible or needed.

## How many rows
4 of 50: the archive is wrong in 4; NASA is wrong in 0.

## Verdict
NOT CONFIRMED as an error in NASA's record. The deposit (GSE68738, characteristics field) is wrong for 4 samples; tier 3 for the depositor. Already-known: no. New: no finding for NASA.
Five-minute check for the deposit error: open GSM1680235 and compare "strain: C57BL/6" with the paper's abstract.
""")

add("LB04","OSD-72","Seven ground controls 'non-irradiated' at NASA, 'Mixed space radiation' in the archive","NOT CONFIRMED","3","archive wrong","7 of 50","R3",f"""
## What NASA's record says
`s_OSD-72.txt`: GSM1680228 to GSM1680234 (STS135.G16 to G40): Spaceflight "Ground Control", Ionizing Radiation "non-irradiated".

## What the archive says
GEO characteristics "radiation: Mixed space radiation" for these seven, identical to the flight mice STS135.F52 to F74.

## How we know
The paper (PMC4470690, Results, Experiment 3): "STS-135 radiation dosimetry revealed that the animals were exposed to a maximum measured dose of 5.46 +/- 0.07 mGy ...", an on-board measurement of the flight animals; the ground group was housed in ground animal enclosures ("Lights in both the ground and flight AEM were on a 12/12 h light/dark cycle", Methods). There was no space radiation on the ground. NASA's "non-irradiated" is the correct reading (it is a statement about the experimental exposure, not about natural background). The archive's value is a template copy of the flight record.

## How many rows
7 of 50: archive wrong in 7; NASA right.

## Verdict
NOT CONFIRMED (NASA right; deposit field wrong, tier 3 for the depositor). Not new for NASA.
""")

add("LB05","OSD-178","One sample 'directly irradiated' at NASA, 'bystander' in the archive","CONFIRMED","1","new","1 of 72 (and 20 comment cells, see LB06)","R3",f"""
## What NASA's record says
`s_OSD-178.txt` (E-GEOD-21059-ISA): GSM526647: Factor Value[Radiation Distance] "directly irradiated (outer dish)", time 4 hour. NASA's processed `GLDS-178_array_SampleTable_GLmicroarray.csv` puts it in the group "(He-4 ion radiation & directly irradiated (outer dish) & 4 hour)" with GSM526642 to 645; the 4 h bystander group is then GSM526646, 648, 649 only. Live ISA (fetched 19 Dec 2026, `date_updated` 2025-01-31) identical to the local copy.

## What the archive says
GEO GSM526647 (`{EX}geo/GSM526647.txt`, fetched 19 Dec 2026): title "IMR90 4 h bystander rep2", source "Lung fibroblast, bystander, 4.0 hr, rep2", "treatment: bystander". The series numbering runs GSM526642 to 645 = "4 h alpha rep1 to rep4", GSM526646 to 649 = "4 h bystander rep1 to rep4", 650 to 653 = "4 h control". At every other time point NASA has 4 direct and 4 bystander samples; at 4 h it has 5 and 3.

## How we know
Archive: three fields of one record and the series numbering agree. Label-free tests on NASA's current-generation normalized table (`GLDS-178_array_normalized_expression_GLmicroarray.csv`), scripts and outputs `{CK}lb_178_p53.py/.out` and `{CK}lb_178_sig.py/.out`. Tests and thresholds were stated in the script headers before running.
- Test 1: mean log2 change versus same-time controls of 11 p53-response genes (CDKN1A, GADD45A, MDM2, BTG2, PLK2, BAX, TNFRSF10B, SESN1, DDB2, FDXR, TP53I3). At 4 h, NASA's four undisputed direct samples score 0.65 to 1.15; the three bystanders score -0.38 to 0.51; GSM526647 scores -0.09, below all four direct samples and inside the bystander range. Validation: leave-one-out call accuracy of this score on the other samples at 2, 4 and 6 h is 87.5%, 86%, 75%. A rank test with n=4 against 1 cannot give p below 0.2.
- Test 2: a signature of the 150 genes best separating direct from non-direct samples at 2/4/6 h, built without the scored sample. Leave-one-out accuracy 80% (28 of 35). GSM526647 scores 0.439, against means 0.655 (direct) and 0.124 (non-direct), midpoint 0.39: called direct, but only just, and the undisputed bystander GSM526646 scores 0.46 on the same scale. This test therefore does not separate the two.
- An all-gene correlation test failed its own validation (10% accuracy on the known samples) and is not used.
Conclusion on the data: not decisive; test 1 favours bystander, test 2 is borderline.

## Innocent explanations
NASA relabelled on purpose (no sign of it: every NASA field except the factor follows the GEO title); the archive record is wrong (the depositor's own title, source name and treatment field would all be wrong, and the sample falls exactly in the numbering of the bystander block).

## How many rows
1 of 72.

## Who is wrong
NASA's Radiation Distance factor for GSM526647 (probable); confidence medium because the label-free tests do not decide.

## What it does to an analysis
It moves one array from the bystander group to the directly irradiated group at 4 h in NASA's processed groups and in every contrast that involves those two groups (the processed contrasts file lists the 4 h groups). Direct group n = 5 instead of 4; bystander n = 3 instead of 4. Tier 1.

## Five-minute check
Open GSM526647 on GEO: title "IMR90 4 h bystander rep2". Open the OSD-178 sample table: GSM526647 is "directly irradiated (outer dish)".

## Correction to request
Set Factor Value[Radiation Distance] of GSM526647 to "bystander (inner dish)" (and regenerate the SampleTable, runsheet and contrasts for the 4 h groups).

## Verdict
CONFIRMED, tier 1, NEW; confidence medium.
""")

add("LB06","OSD-178","NASA comment text says '0.5 hr' on 21 samples whose time is 1 to 24 h","CONFIRMED","3","new","21 of 72","R3",f"""
## What NASA's record says
In `s_OSD-178.txt` every row carries the protocol text "Gene expression after 0.5 hr in 0.5 Gy alpha-particles irradiated lung fibroblast". Factor Value[Time of Sample Collection After Treatment] is 0.5, 1, 2, 4, 6 or 24 hour.
`{CK}lb_misc_counts.out`: the "0.5 hr" text disagrees with the time factor in 21 of 72 rows (4 h: 5, 1 h: 4, 2 h: 4, 6 h: 4, 24 h: 4). GEO's time characteristic agrees with NASA's factor, not with the comment.

## Who is wrong / effect / verdict
NASA's copied comment text. No group is affected (the factor is right): tier 3. CONFIRMED, tier 3, NEW. The run counted 20; the count including GSM526647 is 21.
Five-minute check: open the sample table, compare the text column with the time factor.
Correction: remove or replace the per-row text with the row's own time.
""")

add("LB07","OSD-350","27 of 30 strain names permuted against the BioSample records NASA lists","CONFIRMED","1","new","27 of 30","R4",f"""
## What NASA's record says
`s_OSD-350.txt`: 30 samples named by strain (for example IF2SW-F1), each with Organism and Factor Value[Strain] equal to the sample name, and a BioSample accession (SAMN) in the sample table. The assay table (`a_OSD-350_genome-sequencing...txt`) gives for each sample the raw files (SRR), assembly (NCBI Assembly Accession, derived FASTA file name) and a Genus.

## What the archive says
Each listed BioSample record carries its own strain name. Only 3 of 30 equal NASA's sample name (F3-1F3-F, IF2SW-F5, IIF7SW-F2). The 30 names are the same set on both sides, so the labels are permuted (`{CK}lb_350_perm.out`). NCBI's assembly records (datasets API, `{EX}ncbi_assembly_350.json`, fetched 19 Dec 2026): the assembly NASA lists for each row has the NCBI strain equal to NASA's sample name in only 3 of 30 rows, and the assembly's BioSample equals NASA's SAMN in 30 of 30 (`{CK}lb_350_assembly.out`). So NASA's SAMN, SRR and assembly agree with each other and with the archive; what is permuted is the sample name and strain label attached to that block.

## How we know which side is right
The ENA experiment title of each run names the species sequenced. Prediction if NASA's name-to-accession link is right: the species of the run attached to a name equals NASA's Organism for that name. Result: 15 of 30. Prediction if the archive's strain names are right: the species equals NASA's Organism of the sample whose NASA name equals the BioSample strain. Result: 30 of 30 (`{CK}lb_350_perm.csv`). NASA's Organism per name is therefore consistent with the archive's strain-to-genome assignment and not with NASA's own accession assignment. In 15 rows the attached genome belongs to a different species than NASA states (for example NASA "IF2SW-F1, Penicillium camemberti" is attached to SAMN15915645 / SRR12825349, an assembly of Penicillium dipodomyicola). NASA's own assay table agrees on the species of the accession: the Genus column matches the genus of the listed assembly in 29 of 30 rows but contradicts the sample table's Organism for row 1 (F3-1F3-F: Aspergillus niger in the sample table, Genus "Penicillium" in the assay table; its derived-file name points to a neighbour's assembly).
Chance expectation for the 15 of 30: with NASA's species counts (15, 4, 3, 3, 3, 1, 1) a random permutation would match about 9 of 30; 15 is above that because most swaps stay within a species block. The decisive figure is 30 of 30 on the other side.
Residual: a read-level species call (ITS) was not run.

## How many rows
27 of 30 sample names carry another strain's accessions; of these, 15 carry a genome of another species.

## Who is wrong
NASA's sample-name-to-accession assignment. A probable cause (not proven) is that the list of sample names and the list of accessions were combined in different orders: NASA's sample table lists the SAMN accessions in descending order within each submission batch (for example SAMN15915645 down to SAMN15915636), while the archive's strain names do not follow that order.

## What it does to an analysis
Every per-strain analysis (assembly statistics, taxonomy, gene content) is attached to the wrong strain name for 27 of 30 samples; in 15 it is the wrong species. Tier 1 (data attached to the wrong sample name).

## Five-minute check
Open BioSample SAMN15915645 (NASA's IF2SW-F1): strain "IF7SW-F3", organism Penicillium dipodomyicola. NASA's sample table row IF2SW-F1 says Penicillium camemberti.

## Correction to request
Table in `{CK}lb_350_correction_table.csv`: for each NASA sample name, the SAMN and SRR whose archive strain equals the name (3 rows unchanged, 27 change; 15 involve a change of species). Re-link the sample name, SAMN, SRR, assembly accession, assembly-derived columns and Genus together.
The run's three rows with a 2015-11-20 collection date (rows 4, 5, 12) are part of the same permutation (the date belongs to the archive record that was attached).

## Verdict
CONFIRMED, tier 1, NEW. Confidence high.
""")

add("LB08","OSD-901","Archive titles Space/Ground exchanged against its own characteristics; NASA follows the characteristics","CANNOT DETERMINE","1 if the titles are right","new","6 of 6","R4",f"""
## What NASA's record says
`s_OSD-901.txt` and `GLDS-730_rna_seq_SampleTable_GLbulkRNAseq.csv`: GSM8596801 to 803 = Ground Control (parameter "cryopreserved for 6 months on earth"); GSM8596804 to 806 = Space Flight ("cryopreserved for 6 months in ISS"). Live ISA (fetched 19 Dec 2026, `date_updated` 2026-04-22) identical.

## What the archive says
GEO titles: 801 to 803 "GS cells, Space-1 to Space-3"; 804 to 806 "GS cells, Ground-1 to Ground-3". GEO characteristics of the same records: 801 to 803 "treatment: ground"; 804 to 806 "treatment: space". NASA follows the characteristics.

## What the depositor's other files say (`{CK}lb_901_counts.py/.out`)
The depositor's own supplementary table `GSE280403_RawCounts.txt.gz` has columns Ground-1 to 3 and Space-1 to 3. Matching its columns to NASA's STAR counts for GSM8596801 to 806 by correlation of log counts over 32,091 genes, each column has one clear partner (r = 0.995 against 0.985 to 0.989 for the others): Space-1 = GSM8596801, Space-2 = 802, Space-3 = 803, Ground-1 = 804, Ground-2 = 805, Ground-3 = 806. So the depositor's counts table and titles agree with each other and disagree with the characteristics field. The ENA run numbers run in the same reversed order (SRR31131601 = GSM8596806 ... SRR31131606 = GSM8596801).
The paper (Kanatsu-Shinohara et al., Stem Cell Reports 2025, PMC12447337) says "Fgf21 was downregulated in Space GS cells, while Gm15562 was expressed only in Ground GS cells according to RNA-seq data". Fgf21 counts (`{CK}lb_901_genes.out`): GSM801 to 803: 5, 2, 0; GSM804 to 806: 4, 2, 11. If 801 to 803 are Space (titles), Fgf21 is lower in Space, as stated; if they are Ground (characteristics), the statement fails. The counts are 0 to 11, so this is a hint only; Gm15562 is zero in every column of the depositor's table. Cross-checks on well-known stress genes (Cdkn1a, Mdm2, Trp53, Rad51, Pten) show no group difference (the paper reports none), so no expression test of "which tubes flew" exists: six months at minus 95 degrees C leaves no transcriptional trace the paper itself could find.

## Assessment
Three depositor-made items (titles, counts-table columns, the paper's Fgf21 sentence) point to the titles; one (treatment field) to NASA's reading. All come from one lab's analysis chain, so they are not independent of each other, and none can show which physical tubes flew. NASA's own cryopreservation parameter was derived from the characteristics.

## What would settle it
The laboratory's (or JAXA's) tube-to-sample manifest, or the paper's Table S1 / Figure 3C heat map labels matched to GSM numbers.

## What it does to an analysis
If the titles are right, NASA's Ground Control and Space Flight groups are exchanged for all six samples and the sign of every contrast is reversed (tier 1). The paper reports no significant difference, so the practical damage is limited. If NASA's reading is right, only the archive titles are wrong.

## Five-minute check
Open GSM8596801 on GEO: title "GS cells, Space-1", characteristics "treatment: ground".

## Verdict
CANNOT DETERMINE (archive self-contradiction confirmed, 6 of 6). Tier 1 if the titles are right; NEW.
""")

add("LB09","OSD-901","Genotype C57BL6/Tg14 at NASA, DBA/Tg14 in the archive","NOT CONFIRMED","3","not an error","6 of 6","R4",f"""
NASA's own study protocol (`i_Investigation.txt`, Study Protocol Description) says "These cells were derived from C57BL6/Tg14(act-EGFPOsbY01) mice that was bred into DBA/2 background" and the GEO series overall design says the same ("transgenic mouse line C57BL6/Tg14(act-EGFP-OsbY01) that was bred into DBA/2 background"). NASA's genotype records the transgene's origin line; the GEO sample field gives the resulting background. Both statements are true together. NOT CONFIRMED. No analysis effect. Not new.
""")

add("LB10","OSD-936","Coating: 'laminin' sample recorded as Non-coated","CONFIRMED","1","new","1 of 16","R4",f"""
## What NASA's record says
`s_OSD-936.txt`: sample "s-microg_1h_laminin": Factor Value[Coating] "Non-coated". The 24 h laminin sample ("s-microg_24h_laminin") and the two 1 g laminin samples are "Laminin coated". Live ISA (fetched 19 Dec 2026, `date_updated` 2026-03-11) identical.
## What the archive says
GEO title "RNA_s-microg_1h_laminin", characteristics "treatment: simulated microgravity with laminin-coating | time: 1 h" (`{TB}OSD-936.csv`, row 13). NASA's own sample name also says laminin.
## What it should say
Factor Value[Coating] = "Laminin coated".
## How we know
Three fields independent of NASA's factor column (NASA sample name, GEO title, GEO treatment) agree; the same condition at 24 h is coded Laminin coated.
## Effect
NASA's processed group table `GLDS-764_rna_seq_SampleTable_Ground_GLbulkRNAseq.csv` places it in "Not.Applicable...uG.by.random.positioning.machine...1.hour...Non.coated" together with s-microg_1h, and no "1 hour, Laminin coated" group exists. The one-hour non-coated group therefore holds one non-coated and one laminin-coated sample, and the one-hour laminin group is missing from every contrast built on `GLDS-764_rna_seq_contrasts_Ground_GLbulkRNAseq.csv`. Tier 1. Rows 1 of 16 (1 of the 7 ground-group samples).
## Who is wrong
NASA's factor value (sample table). New.
## Five-minute check
Open the sample table: sample name contains "laminin", Coating says Non-coated.
## Correction
Set Coating to "Laminin coated" for s-microg_1h_laminin; regenerate SampleTable, runsheet, contrasts.
## Verdict
CONFIRMED, tier 1, NEW. Confidence high.
""")

add("LB11","OSD-279","17 non-station samples labelled Space Flight","CONFIRMED","2","new","17 of 65","R3",f"""
## What NASA's record says
`s_OSD-279.txt`: Factor Value[Spaceflight] = "Space Flight" for all 65 samples. 17 of them are not ISS samples: ERR3294840 to 842 (Korou clean room floor, REPA platform, TAM platform), ERR3294873 (Kourou negative control PCR), ERR3294866 to 872 (7 universal-primer negative controls) and ERR3294900 to 905 (6 archaeal-primer negative controls). Live ISA (19 Dec 2026, 2025-04-04) identical (differences of line endings only).
## What the archive says
BioSample attributes for the Kourou samples: geographic location French Guiana, environment (biome) clean room, collection date 2014-03-19; titles "Kourou clean room floor ...". Negative controls: titles "Negative Control ... Extraction_Wipe / PCR_Session / Amicon". ISS samples: space station biome, Austria listed as geo location (an archive quirk), collection 2017.
## How we know (independent)
The paper (Mora et al., Nat Commun 2019, PMC6728350): "For comparative purposes, an ISS-relevant clean room and a therein housed cargo-spacecraft were sampled, namely clean room S5C at the Centre Spatial Guayanais near Kourou in French Guiana". The Kourou samples are ground comparators; the negative controls are laboratory blanks.
## Who is wrong
NASA's single-level factor, which sets every row to Space Flight. The study has no ground level at all (`s_` factor levels list: Space Flight only).
## Effect
A user selecting Space Flight gets the Kourou clean-room and blank samples as ISS samples in alpha or beta diversity of "the ISS". The study has no processed group comparisons, so no NASA contrast is affected. Tier 2.
## Five-minute check
Open the sample table, filter Sample Location on "Korou" and "Negative Control": all have Space Flight.
## Correction
Kourou samples: Spaceflight = "Ground Control" (or "Not Applicable"); negative controls: "Not Applicable" or a control category; or exclude them from the factor.
## Verdict
CONFIRMED, tier 2, NEW. Confidence high.
""")

add("LB12","OSD-916","A vivarium control 'On ISS'","CONFIRMED","2","new","1 of 25","R3",f"""
## What NASA's record says
`s_OSD-916.txt`: GSM8897234 (GEO title "Brain, VGC, TERM, Mouse 18"): Factor Value[Spaceflight] "Vivarium Control" and Factor Value[Euthanasia Location] "On ISS". Live ISA (fetched 19 Dec 2026, 2026-02-19) identical to the local copy (differences of line endings only).
## What the archive says
"experiment group: VGC-TERM" (vivarium ground control, terminal group). The other three VGC-TERM samples (mice 7, 8, 9) and all 9 HGC samples carry "On Earth" in NASA's table (`{CK}lb_916_counts.out`); the only other "On ISS" values are the four FL-TERM flight samples.
## How we know
NASA's own Spaceflight value for the same sample ("Vivarium Control") already contradicts "On ISS": a vivarium control is by definition housed on the ground. No independent source is needed; the archive group name agrees.
## Who is wrong
NASA's Euthanasia Location for one sample. The mouse's age (8 month) and dissection condition (carcass) are the TERM-group values and are not in doubt.
## Effect
One ground sample is in the "On ISS" euthanasia-location group of NASA's factors. The local copy of the study holds no processed comparison tables, so no NASA contrast is affected: tier 2.
## Five-minute check
Filter the sample table on Euthanasia Location = On ISS: five rows, four Space Flight (FL-TERM) and one Vivarium Control.
## Correction
Euthanasia Location = "On Earth" for GSM8897234.
## Verdict
CONFIRMED, tier 2, NEW. Confidence high.
""")

add("LB13","OSD-794","One collection date for 96 samples against 13 dates in the archive","CONFIRMED","2","new","86 of 96 (NASA); 18 of 96 (archive)","R3",f"""
## What NASA's record says
`s_OSD-794.txt`: Comment[Collection Date] = "06-Feb-2017" for all 96 samples. Live ISA identical (2024-12-28).
## What the archive says
BioSample collection_date takes 13 values from 2016-12-14 to 2017-06-26, grouped by "SETs" SET-1 to SET-7; only the 10 SET-3 samples carry 2017-02-06.
## How we know (independent of both)
The paper (Front. Microbiol. 2021, PMC8358432), Table 1, lists every sample ID with set and sampling date ("Over a period of 7 months between December 2016 and June 2017, ... samples were collected during eight sampling time periods"). Parsed in `{CK}lb_794_dates.py` (output `lb_794_dates.out/.csv`): the paper's dates exist for 96 of 96 samples. NASA's date equals the paper's for 10 of 96 (the SET-3 samples). BioSample equals the paper's for 78 of 96.
The archive is itself wrong for 18: SET-1 (7 samples) 2016-12-16 against 12/28/2016; SET-2 (5) 2016-12-16 against 12/14/2016; SET-5 (4) 2017-03-16 against 5/16 or 5/30/2017; SET-7 (1) 2017-05-16 against 6/26/2017; JC-035 (SET-4) 2016-03-15 against 3/15/2017. So the correct value is the paper's, not simply the archive's.
## Who is wrong
NASA: 86 of 96 rows. Archive: 18 of 96 rows (the run found one of these, JC-035).
## Effect
Collection date is a comment, not a factor. A user ordering samples in time, or looking for set effects, gets a single date for a 6-month campaign. Tier 2.
## Five-minute check
Compare the paper's Table 1 with the sample table's Collection Date comment for JC-018 (12/28/2016 in the paper; 06-Feb-2017 at NASA).
## Correction
Use the date per sample given in Table 1 of the paper (file `{CK}lb_794_dates.csv`, column paper_table1_date).
## Verdict
CONFIRMED, tier 2, NEW. Confidence high.
""")
