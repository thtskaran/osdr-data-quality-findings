from claims_a import CL, CK, TB, EX
def add2(id, study, title, verdict, tier, status, rows, readers, record, archive, should, how, wrong, effect, check, corr, verdict_note):
    t=f"""
## What NASA's record says
{record}

## What the archive says
{archive}

## What it should say
{should}

## How we know
{how}

## How many rows
{rows}

## Who is wrong
{wrong}

## What it does to an analysis
{effect}

## Five-minute check
{check}

## Correction to request
{corr}

## Verdict
{verdict}, tier {tier}, {'NEW' if status=='new' else status.upper()}. {verdict_note}
"""
    CL[id]=dict(id=id,study=study,title=title,verdict=verdict,tier=tier,status=status,rows=rows,readers=readers,text=t)

add2("LB14","OSD-129","Archive characteristics say 20 Gy, title and description say 2.0 Gy; NASA follows 2 Gy","NOT CONFIRMED","3","archive wrong","10 of 20","R4",
 "`s_OSD-129.txt`: Factor Value[Absorbed Radiation Dose] 2 gray for the ten irradiated samples (GSM506087, 088, 091, 092, 095, 096, 099, 100, 102, 103). Live ISA (2025-02-22) identical.",
 "GEO: title/source/description say 2.0 Gy; the characteristics field of the same records says \"irradiated with gamma-rays (20 Gy)\".",
 "2 gray (NASA as is).",
 "The paper (Girardi et al., PLoS One 2012, PMC3276573): \"PBL from six donors (named D, E, F, I, L, M) were irradiated with 0.2Gy whereas PBL from other six donors (named A, B, C, G, H, P) were irradiated with 2Gy\" with a 137Cs source. The ten irradiated samples in this table are donors A, C, G, H, P (2 Gy). 20 Gy is a typo in the archive's characteristics field.",
 "Archive characteristics field (10 records). NASA is right.","None for NASA's record.",
 "Open GSM506087: title says 2.0 Gy, characteristics say 20 Gy; the paper's Methods say 2 Gy.","None for NASA; the depositor could correct the GEO field.",
 "NOT CONFIRMED as a NASA error (NASA follows the right side). Not new for NASA. The same study is in the 18 Dec report only for another reason (shared samples).")

add2("LB15","OSD-114","Archive dose text inside the descriptions does not follow the group names in 9 of 15 records","NOT CONFIRMED","3","archive wrong","9 of 15","R3",
 "`s_OSD-114.txt`: Treatment = Non-treated (7) or Bleomycin (8); dose parameter 0 or 1 microgram per milliliter; sample IDs fHA/gHA (untreated) and fHB/gHB (treated). Live ISA (2024-10-22) identical.",
 "GEO titles and source names: BLM_0 or BLM_1.0 microgram. GEO descriptions give 0.1, 10.0 or 1.0 micrg/ml in an order that does not follow the groups: untreated GSM2464157/158 \"0.1\", GSM2464162/164/165 \"10.0\", GSM2464163 \"1.0\"; treated GSM2464161/167/168 \"10.0\".",
 "Two levels, 0 and 1 microgram per milliliter (NASA as is).",
 "The paper (Zhang et al., PLoS One 2017, PMC5332164): flight experiment: \"the BioCell cell culture chamber was injected with bleomycin at a final concentration of 1 μg/ml or placebo\"; 0.1, 1 and 10 μg/ml were used only in a separate ground dose-response experiment. So the descriptions' 0.1 and 10.0 are not flight-experiment doses.",
 "Archive description text (9 of 15 records). NASA is right.","None for NASA.",
 "Open GSM2464157 on GEO: source \"BLM_0 microgram\", description \"0.1 micrg/ml bleomycin\"; read the paper's Methods sentence.","None for NASA.",
 "NOT CONFIRMED as a NASA error. Not new.")

add2("LB16","OSD-367","Archive descriptions say proton irradiation 0, 0.1 or 2.5 Gy and 4 h or 16 h; titles and NASA say 0 or 0.5 Gy alpha, 16 h","NOT CONFIRMED","3","archive wrong","10 of 16 (dose text), 9 of 16 (time text)","R3",
 "`s_OSD-367.txt`: He-4 ion radiation (8) or sham-irradiated (8), two distance bands, series title 16 h. Live ISA (2025-01-31) identical.",
 "GEO descriptions of every record read \"Gene expression in 0 / 0.1 / 2.5 Gy-proton irradiated tissue model, 4h / 16h postirradiation\"; titles and treatment fields read 0Gy or 0.5Gy. The 0.1 and 2.5 Gy values appear in no title; 4 h appears in the first 9 records.",
 "NASA as is.",
 "GEO series GSE23899 (`"+EX+"geo/GSE23899_brief.txt`, fetched 19 Dec 2026): title \"Bystander response to 0.5 Gy of alpha-particles ... in 16h\"; design \"... measured in 16 hours after exposure to 0.5 Gy of alpha-particles ... samples collected at different distances from the irradiation line (125-625 and 625-1125 um)\". 16 arrays are exactly 2 doses x 2 distances x 4 replicates at one time. The proton/4 h text matches a sibling experiment and is a template carry-over. Label-free test (`"+CK+"lb_367_dose.out`): DNA-damage panel AUC irradiated against sham 0.42 (not separable: this is a bystander response at 125 to 1125 micrometres); leave-one-out 9 of 16; the two time groups implied by the descriptions give PC1 AUC 0.35, PC2 0.79, not a clean split. The data test is uninformative, and the conclusion rests on the series design.",
 "Archive description field. NASA follows the series design.","None for NASA.",
 "Open GSE23899: the series title says 16 h and 0.5 Gy alpha; open any sample: the description says proton and 4 h.","None for NASA.",
 "NOT CONFIRMED; label-free tests could not discriminate (stated). Not new.")

add2("LB17","OSD-432","Archive title says rapamycin, source name and protocol field say placebo (GSM1848867)","CANNOT DETERMINE","1 if NASA is wrong (treatment factor), 1 of 40","new","1 of 40","R3",
 "`s_OSD-432.txt` and `GLDS-432` ISA: GSM1848867: Treatment = rapamycin, Genotype p53+/-Fbxw7+/+. NASA follows the GEO title. Live ISA (2024-07-10) identical. The local folder has no current-generation processed tables for this study (annotation file only).",
 "GEO GSM1848867: title \"p53+/-Fbxw7+/+ rapamycin [US84903607_252800514821_S01_GE1_1100_Jul11_1_2]\"; source name \"mouse thymic lymphoma after 4Gy X-ray treated with placebo\"; characteristics \"protocol: placebo pellet 0mg/kg/day 10 weeks\". Two fields against one.",
 "Unknown (rapamycin or placebo).",
 "Label-free test on the depositor's normalized series matrix GSE71975 (`"+EX+"geo/GSE71975_series_matrix.txt.gz`; NASA has no processed table), `"+CK+"lb_432_rapa.py/.out`: a treatment signature from the other 39 arrays (200 genes, genotype-stratified). Validation: leave-one-out accuracy only 23 of 39 (59%), so the signature is weak. GSM1848867 scores -0.13; rapamycin-labelled arrays 0.42 (SD 0.25, n 18), placebo-labelled -0.35 (SD 0.27, n 21): nearer placebo (z +0.8) than rapamycin (z -2.2). With a 59% validation accuracy this leans towards placebo and does not decide. No paper supplement listing GSM by treatment was available.",
 "Undetermined. Two of three fields in the archive record agree with the data lean (placebo).",
 "If NASA is wrong, one of 15 Fbxw7+/+ arrays is in the wrong treatment group of NASA's factor (Fbxw7+/+: rapamycin 8 against placebo 8 as labelled; 7 against 9 if corrected). Tier 1 in that case.",
 "Open GSM1848867 on GEO and read title, source name and protocol line.","If the depositor confirms placebo: set Treatment = placebo for GSM1848867. What would settle it: the depositors' sample sheet or the supplement of the Oncotarget 2015 paper (DOI 10.18632/oncotarget.6328) or a re-check of the array file `US84903607_252800514821_S01_GE1_1100_Jul11_1_2`.",
 "CANNOT DETERMINE (archive self-contradiction confirmed, 1 of 40).")

add2("LB18","OSD-73","Gamma at NASA, X-ray in the archive: what does the paper say?","NOT CONFIRMED","3","archive wrong","24 of 134 irradiated rows (30 of 134 including sham and non-irradiated)","R4",
 "`s_OSD-73.txt`: Ionizing Radiation \"Cesium-137 gamma radiation\" (24 rows at 1 or 3 Gy); parameters \"ionizing radiation categorized by source: gamma irradiator\", \"energy 0.662 megaelectronvolt per nucleon\", LET 0.2. NASA's study title: \"... after Exposure to gamma-rays and different HZE particles\". Live ISA identical.",
 "GEO characteristics \"radiation: x-ray\" for the gamma rows and also for their sham and non-irradiated controls (30 of 134 rows carry \"x-ray\"; the others carry Fe or Si).",
 "Gamma (NASA as is).",
 "The paper (Ding et al., BMC Genomics 2013, PMC3680091), title \"... after exposure to gamma-rays and different elemental particles of high Z and energy\" and throughout \"56Fe, 28Si and γ-ray irradiations\". 0.662 MeV is the Cs-137 photon energy. The paper's text, as parsed, does not name the isotope; the Cs-137 detail is therefore NASA's own and consistent with 0.662 MeV.",
 "Archive field (loose label of the low-LET arm). NASA is right.","None for NASA.",
 "Open the paper title and abstract: gamma-rays. Open any GEO record of the gamma arm: \"radiation: x-ray\".","None for NASA.",
 "NOT CONFIRMED. Not new.")

add2("LB19","OSD-304","Gamma at NASA, X-ray in the archive: what does the paper say?","NOT CONFIRMED","3","archive wrong (study title also)","14 of 24","R4",
 "`s_OSD-304.txt`: Cesium-137 gamma radiation for the irradiated rows (6 or 8.8 Gy). NASA's study title (copied from the GEO series): \"Global gene expression in response to X rays in mice deficient in Parp1\"; NASA's publication title: \"Gene Expression in Parp1 Deficient Mice Exposed to a Median Lethal Dose of Gamma Rays\". Live ISA identical.",
 "GEO field \"x-ray dose (gy): 6\" and series title \"X rays\".",
 "Gamma (NASA's factor).",
 "The paper (Radiat Res 2018, PMC6047867, Methods): \"Male mice at 8-10 weeks of age were exposed to approximately LD50/30 137Cs gamma rays, corresponding to 6 Gy for the Parp1-/- animals and 8.8 Gy for the WT mice. The dose rate was approximately 1.67 Gy/min.\" The abstract says gamma rays.",
 "The deposit (series title and dose field). NASA's factor is right; NASA's study title repeats the deposit's wrong word (side finding, tier 3: the study title contradicts the factor and the publication title in the same record).","None for the factor; the study title is cosmetic.",
 "Compare the paper's Methods sentence with the series title on GEO.","Optionally replace \"X rays\" with \"gamma rays\" in NASA's study title.",
 "NOT CONFIRMED for the factor. Side finding (study title) tier 3, not previously known; not separately registered.")

# known
add2("LB20","OSD-29","Assay-table accessions attached to other samples (three-way rotation)","CONFIRMED","1","known: A03 (fourth batch), re-found","3 of 8","R3",
 "As in A03: assay-table accessions GSM424841/843/838 attached to other NASA samples than the sample-table accession.","GEO agrees with NASA's sample table, not with the attached files.","See fourth-batch/CONSOLIDATED.md A03.","Not re-verified: re-found by an independent run.","NASA's assay table (A03).","See A03.","See A03.","See A03.",
 "Re-found; not counted as new. Fourth-batch finding A03, tier 1.")

add2("LB21","OSD-455","Two samples list the preceding sample's archive accession","CONFIRMED","1","known: A04 (fourth batch), re-found","2 of 248","R3",
 "As in A04 (GSM3537693 and GSM3537708 duplicate their neighbours' data).","Archive records of the neighbours.","See A04.","Not re-verified.","NASA's processing (A04).","See A04.","See A04.","See A04.",
 "Re-found; not counted as new. Fourth-batch finding A04, tier 1.")

add2("LB22","OSD-455","Two Day-7 controls carry 'Cesium-137 gamma radiation (0 gray)' while the other eight are 'sham-irradiated'","CONFIRMED","2","new (separate from A04, same study)","2 of 248","R3",
 "`s_OSD-455.txt`: GSM3537826 and GSM3537827 (GEO titles \"Day7 Control rep9\", \"Day7 Control rep10\"): Ionizing Radiation \"Cesium-137 gamma radiation\", Absorbed dose 0 gray, dose rate 0 gray per minute, energy 0 MeV, source \"Not applicable\", device \"Not Applicable\" (the parameters are identical to the sham rows). GSM3537818 to 825 are \"sham-irradiated\". Live ISA identical (checked 19 Dec 2026).",
 "GEO titles \"Day7 Control rep1 to rep10\": all ten are controls of one group.",
 "\"sham-irradiated\" for GSM3537826 and 827.",
 "NASA's own parameters for the two rows say no source, no dose, no rate. `GLDS-455_array_SampleTable_GLmicroarray.csv` puts them in a separate group \"(Cesium-137 gamma radiation & 0 gray & 7 day)\" (2 samples) and `GLDS-455_array_contrasts_GLmicroarray.csv` contains this group as a separate level (for example \"(Cesium-137 gamma radiation & 0 gray & 7 day)v(sham-irradiated & 0 gray & 7 day)\", and each dose against it). Contrasts that should use all ten day-7 controls use eight.",
 "NASA's factor value for two rows.",
 "Ten day-7 controls are split 8 and 2; a spurious 0 Gy gamma group appears in 20+ NASA contrasts and the day-7 control contrasts lose two samples. Tier 2 (a wrong group in processed comparisons, but the controls are biologically equivalent and the main contrasts still run on eight).",
 "Compare the sample table's group labels for GSM3537825 and GSM3537826.","Set Ionizing Radiation to \"sham-irradiated\" for both; regenerate groups and contrasts (together with the A04 fix).",
 "Distinct from A04, which concerns duplicated data columns. Reported as new on a study that has a known finding.")

add2("LB23","OSD-29","Archive says gravity type microgravity for two samples NASA calls 1G centrifuge control","NOT CONFIRMED","3","archive wrong (study has known finding A03)","2 of 8","R3",
 "`s_OSD-29.txt`: GSM424746 and GSM424838 (FLT_1G rows): Altered Gravity \"1G with centrifugation\".",
 "GEO: title and source say 1 g centrifuge; characteristics say \"gravity type: microgravity | sample type: flight control\".",
 "1G with centrifugation (NASA as is).",
 "The record's own title, source name, sample type (\"flight control\") and the study design (a 1 g centrifuge control on board) all agree with NASA; the single characteristic \"microgravity\" is a template error. No independent source needed.",
 "Archive characteristics field.","None for NASA (separate from A03, which concerns the files attached to GSM424838).",
 "Open GSM424838 on GEO and read title and characteristics.","None for NASA.","NOT CONFIRMED. The study's other flag is A03 (known).")

add2("LB24","OSD-311","Collection dates: 15-Mar-15 at NASA, 2015-05-15 in the archive (and 25-Sep-18 against 2015-05-15)","CONFIRMED IN PART","2","new","6 of 12 certain (IIF5SW-P1 to P5, IIFCSG-B1); 2 of 12 undetermined (IF2SW-F3, FJII-L5-SW-P2)","R3",
 "`s_OSD-311.txt` Comment[Collection Date]: IIF5SW-P1 to P5 and IIFCSG-B1: \"15-Mar-15\"; IF2SW-F3: \"15-Mar-15\"; FJII-L5-SW-P2: \"25-Sep-18\". Live ISA (2026 copy identical).",
 "BioSample collection_date: 2015-05-15 for all of these eight; the sibling IF2SW-F2 is 2015-03-04 in both. FJII-L5-SW-P2 also carries air_temp 20.2 and a different humidity from the others.",
 "IIF5SW-P1 to P5, IIFCSG-B1: 2015-05-15 (second flight sampling). IF2SW-F3 and FJII-L5-SW-P2: cannot be determined (see below).",
 f"Sibling studies of the same ISS campaign, `{CK}lb_mt1_dates.py/.out`: in OSD-306 the three second-flight (\"IIF\") isolates are dated 2015-05-15 in NASA's table and in BioSample (3 of 3 agree). So for \"IIF\" samples 2015-05-15 is supported by an independent study, and NASA's \"15-Mar-15\" in OSD-311 and OSD-302 (see LB25) is a month-digit slip (3 for 5). For IF2SW-F3, the prefix IF (first flight, 2015-03-04) agrees with neither value. FJII-L5-SW-P2 is a different isolate series with its own environmental values; NASA's 25-Sep-18 equals the date of the neighbouring F3-6B rows, which suggests a copy down the column, but no outside source fixes the date.",
 "NASA for the six IIF rows (certain); the archive or NASA for the other two (undetermined).",
 "A wrong collection date in 6 of 12 rows (certain; 2 more undetermined); no group is affected. Tier 2 by the earlier precedent for dates (OSD-511).",
 "Compare the Collection Date comment of IIF5SW-P1 in the sample table with BioSample SAMN15344678.","IIF5SW-P1 to P5, IIFCSG-B1: set to 2015-05-15 after confirming with the JPL submitters. IF2SW-F3 and FJII-L5-SW-P2: ask the depositor.",
 "CONFIRMED for 6 of 12; CANNOT DETERMINE for 2 of 12; therefore CONFIRMED IN PART.")

add2("LB25","OSD-302","Collection date 15-Mar-2015 at NASA, 2015-03-04 in the archive (IIF5SW-B1, B2, B5)","CONFIRMED","2","new","3 of 19 (NASA); 3 of 19 (archive)","R4",
 "`s_OSD-302.txt`: IIF5SW-B1, B2, B5: \"15-Mar-2015\"; the other 16 samples \"04-Mar-2015\".",
 "BioSample collection_date 2015-03-04 for all 19 including these three.",
 "2015-05-15 for the three (second-flight sampling) in both NASA and BioSample.",
 f"`{CK}lb_mt1_dates.out`: in OSD-306 the \"IIF\" isolates are 2015-05-15 in both NASA and BioSample (3 of 3); in OSD-311 the six IIF rows are 2015-05-15 in BioSample. The prefix IIF denotes the second flight sampling; so both NASA's \"15-Mar\" and the archive's 2015-03-04 are wrong in OSD-302 for these three; the archive copied the first-flight date, NASA wrote a different, also wrong, date (a one-digit slip of 05-15).",
 "Both (3 rows each).","Wrong collection date for 3 of 19 isolates; no group affected. Tier 2 (as OSD-511).",
 "Compare OSD-302 IIF5SW-B1 (BioSample SAMN15061185, 2015-03-04) with OSD-306 IIF rows (2015-05-15).","Set 2015-05-15 and ask the depositor to correct the BioSample too.",
 "Confidence medium: the date rests on the three sibling records and the naming convention.")

add2("LB26","OSD-295","Strain C57BL/6NCrl at NASA, C57BL/6J in the archive","CONFIRMED","2","new","36 of 36","R3",
 "`s_OSD-295.txt`: Characteristics[Strain] C57BL/6NCrl, animal source Charles River Laboratories, all 36. Live ISA identical.",
 "GEO characteristics: \"strain: c57bl/6j\" for all 36.",
 "C57BL/6J (supplied by the National Institute on Aging rodent colony, which is run at Charles River Laboratories).",
 f"The paper (J Gerontol A Biol Sci Med Sci 2018, DOI 10.1093/gerona/gly051, PMC6132115, Methods): \"Six- and 22- to 24-month-old male C57BL/6J mice were obtained from the National Institute on Aging rodent colony (Charles River Laboratories, Madison, Wisconsin).\" Label-free test: Nnt deletion (C57BL/6J lacks exons 7 to 11; mRNA lower), `{CK}lb_295_nnt.py/.out`: log2 Nnt against 16 mitochondrial genes in NASA's normalized counts, soleus only. Reference studies: OSD-714 holds both C57BL/6NCrl (9 soleus, mean -1.74, SD 0.15) and C57BL/6J (12 soleus, mean -2.26, SD 0.50); five other C57BL/6J soleus studies range from mean -1.61 to -3.43. OSD-295 samples: mean -2.39 (SD 0.35); 31 of 36 fall below the midpoint of the reference means. The test's own sensitivity on the 142 reference 6J soleus samples is 57% and between-study spread exceeds the effect, so it is not a usable discriminator here: I report it as consistent with 6J but not decisive. The decision rests on the paper.",
 "NASA's value, probably inferred from \"Charles River\" in the animal source.",
 "A substrain label differing from the depositor's and the paper's in every row. A user comparing across studies by substrain (6J against 6N, which differ at Nnt and others) is misled. No group affected. Tier 2.",
 "Open the paper's Methods sentence and the sample table.","Set Strain to C57BL/6J for all 36 and animal source to \"National Institute on Aging rodent colony (Charles River)\".",
 "Confidence medium-high (paper plus archive agree; the label-free test is inconclusive).")

add2("LB27","OSD-192","Control group the archive calls the starvation group is recorded as Naive, no food or water deprivation","CONFIRMED","2","new","4 of 12","R3",
 "`s_OSD-192.txt`: \"statocyst1 to 4 control 2015\": Spaceflight \"Naive\", Food Deprivation \"No\", Water Deprivation \"No\", Animal Housing \"Standard\". NASA's own study protocol text in `i_Investigation.txt` defines the Naive group (NV) as normal conditions with food and water ad libitum and the Starvation group (ST) as \"no food or water except a bottom layer of wet paper\" in a \"congested habitat\". Live ISA identical.",
 "BioSample title \"starvation control group of snails\"; ENA sample alias \"ST group\"; the four \"k ... control space\" samples are \"PF group (control in space)\".",
 "These four are the ST group: Food Deprivation Yes, Water Deprivation Yes, Animal Housing crowded; they are not the Naive group.",
 "The paper (Frontiers Cell Neurosci 2017, PMC5672023): \"we computed FPKM values for ST group ('control' samples) and PF-e group ('experiment' samples)\", i.e. the four sequenced ground controls are ST; the NV group was not sequenced for this comparison. Three sources (ENA alias, BioSample title, paper) agree.",
 "NASA's factor values for 4 samples.",
 "The control group of the study's transcriptome comparison appears as a well-fed naive group, the opposite of the experimental conditions. A user reading the factors would believe flight snails were compared with unstressed controls. No processed table in the local copy. Tier 2.",
 "Read the NASA protocol text (ST starved) and the sample table (statocyst controls: no deprivation).","Set the four samples to Starvation (Food Deprivation Yes, Water Deprivation Yes, housing crowded) and rename the Spaceflight level from Naive.",
 "Confidence medium-high; the exact housing/light cycle of ST are as per the protocol text.")

add2("LB28","OSD-192","Sample names of two flight snails exchanged against the archive experiment titles","CONFIRMED","3","new","2 of 12","R3",
 "Assay table / `s_OSD-192.txt`: SRR5991570 = \"st experiment 5.1 space\", SRR5991571 = \"st experiment 4.2 space\".",
 "ENA experiment titles: SRR5991570 = \"st experiment 4.2 space\", SRR5991571 = \"st experiment 5.1 space\" (SRR5991569 = 5.2 and SRR5991572 = 4.1 agree).",
 "Exchange the two names (or the two runs).",
 "ENA run table (saved raw `downloads`), run's table `"+TB+"OSD-192.csv` rows 8 and 9. Which side is right cannot be proved from public data; the ENA titles come from the submission.",
 "NASA (probably) or the archive; undetermined which.","Both snails are Space Flight with identical factors, so no group is affected. Tier 3.",
 "Compare the two ENA experiment titles with NASA's two sample names.","Swap the two sample names.",
 "Individual identity cosmetic; low confidence about the direction.")

add2("LB29","OSD-294","Sample K28 at NASA, K18 in the archive","CONFIRMED","3","new","1 of 30","R3",
 "`s_OSD-294.txt` and the run sheet: SRR10011607 has Source Name \"K28\" (9-month Fe-56 group).",
 "BioSample title and ENA experiment: \"K18\" (GSM4042000); the series runs K16, K17, K18.",
 "K18.",
 "The depositor's expression table that NASA itself holds in the study (`data/OSD-294/GLDS-294_rna-seq_GSE136165_Expression_Data.csv`) has columns K16, K17, K18, K23, K24, K25 and no K28 (checked 19 Dec 2026); K28 would also break the sequence (the 12-month group starts at K23).",
 "NASA's source name (typo).","Cosmetic; condition and time are right. Tier 3.",
 "Search the NASA sample table for K28; search the GEO series for K28.","Rename K28 to K18.","Confidence high.")

add2("LB30","OSD-258","Tag FB3 at NASA (comment), FB6 in the archive","CONFIRMED","3","new","1 of 18","R4",
 "`s_OSD-258.txt` comment of GSM4066601: \"Sample Title: Line 3, Flight rep2 [FB3]\"; GSM4066598 (Line 3, Flight rep1) is also [FB3].",
 "GEO title of GSM4066601: \"Line 3, Flight rep2 [FB6]\".",
 "[FB6].",
 "The tags run FB1 to FB6 across the six flight samples (Line x rep), FC1 to FC6 and GB1 to GB6 for the others; FB3 twice leaves FB6 unused.",
 "NASA's copied comment (typo).","Cosmetic; line, group and replicate are right. Tier 3.",
 "Search the NASA sample table for FB3: two rows.","Change [FB3] to [FB6] in the comment of GSM4066601.","Confidence high.")

add2("LB31","OSD-51","Channel-2 reference pool of GSM370267 is 'Vastus Lateralis' at NASA, the soleus sample's pool in the archive","CONFIRMED IN PART","3","new","1 of 170","R4",
 "`s_OSD-51.txt` row \"GSM370267 2\": Tissue \"Pre-BR Vastus Lateralis cRNA pool\"; its channel-1 sample is soleus.",
 "GEO channel 2: \"pool of equal quantities of cRNA from 18 Pre-BR Soleus or 23 Pre-BR Vastus Lateralis biopsies\" (same sentence for every record).",
 "Probably \"Pre-BR Soleus cRNA pool\" (its sibling GSM370268 is soleus pool).",
 f"`{CK}lb_51_pool.out`: in 169 of 170 two-channel samples the pool tissue equals the channel-1 tissue; GSM370267 is the only exception. The archive sentence names both pools and so cannot say which was used.",
 "NASA's tissue factor of the reference channel (probably); not provable from the archive.","Reference channel only; no sample group affected. Tier 3.",
 "Filter the sample table on GSM370267: channel 1 soleus, channel 2 Vastus Lateralis pool.","Set channel 2 to Soleus pool after checking with the depositor.",
 "CONFIRMED IN PART: the internal inconsistency is real; the archive does not contradict NASA.")

add2("LB32","OSD-26","NASA location group mixes samples the archive assigns to the ISS bag (run's reading)","CONFIRMED IN PART","3","new (NASA-internal)","3 of 6 rows' trimmed/filtered file names","R3",
 "`a_OSD-26_amplicon-sequencing_16s_Roche.txt` and `..._its_Roche.txt`: Raw Data File correct per sample (Group-3: SRR611611; Group-4/Subject-2: SRR627391; Group-5: SRR627692). But the columns Parameter Value[Trimmed Sequence Data] and [Filtered Sequence Data] of Group-3, Group-4/Subject-2 and Group-5 name the SRR of the preceding row (SRR1139729, SRR627381, SRR1144937).",
 "No archive contradiction: ENA/BioSample give the correct run for each group.",
 "File names of the row's own SRR.",
 "NASA's per-sample processed read-count tables (`data/OSD-26/GLDS-26_GAmplicon_*-trimmed-read-counts.tsv`) list the correct SRRs (SRR1139729, SRR611611 for bacterial; SRR627381, SRR627391 archaeal; SRR1144937, SRR627692 fungal). The run's reading (a hardware sample carrying an ISS bag run) comes from these copied file-name cells, which the run's table collects as accessions; it is not an archive or processing error.",
 "NASA assay table file-name cells (copy-down).","Cosmetic; processed data and groups are right. Tier 3.",
 "Open the assay table, compare Raw Data File and Trimmed Sequence Data of Group-3.","Correct the three rows' trimmed and filtered file names.",
 "The run's flag, as stated, is NOT CONFIRMED; the underlying cell error is real.")

add2("LB33","OSD-30","RWV Static replicates labelled 'simulated microgravity' in the archive source name","NOT CONFIRMED","3","archive wrong","2 of 6","R3",
 "`s_OSD-30.txt`: Mmus_2T3cells_1G_RWV_CTRL_3days_Rep2, Rep3: \"1G on Earth\".",
 "GEO titles \"RWV Static 2 / 3\"; source name \"2T3 cells, simulated microgravity, 3 days\" (Rep1: \"2T3 cells\").",
 "1G on Earth (NASA as is).",
 f"Titles, the RWV R1 to R3 naming of the other three, and NASA's processed table: `{CK}lb_30_consistency.out`: correlation of each sample with the mean of its own group (genome-wide 3000 most variable genes): the three static samples correlate with the static group (0.00, 0.00, 0.34) and negatively with the RWV group (-0.49, -0.65, -0.73); the RWV samples are nearer their group in 2 of 3 (the third is ambiguous). With three against three the test is weak but gives no sign of a swap. The study title (\"static vs simulated microgravity\") and the paper (Patel et al., J Cell Biochem 2007) design (three static, three RWV) agree with NASA.",
 "Archive source-name text.","None for NASA.","Read the titles of GSM105148 and 105149.","None for NASA.","NOT CONFIRMED.")

add2("LB34","OSD-40","Characteristics field names a 10-degree sample in two 20-degree records","NOT CONFIRMED","3","archive wrong","2 of 12","R3",
 "`s_OSD-40.txt`: GSM360127, GSM360128: Housing Temperature 20 degree Celsius.",
 "GEO title \"Temperature 20 degrees_2 / _3\" and source \"control (20 degrees)\"; the characteristics field of these two records holds \"C.elegans_Temperature 10 degrees_1\".",
 "20 (NASA as is).",
 "Design: 4 temperatures x 3 replicates = 12; GSM360126 to 128 are the only records unaccounted for if these two are not 20 degrees, and the titles are sequential. The characteristics text is the title of GSM360120, pasted into two records. No processed table exists locally for a label-free test.",
 "Archive characteristics field.","None for NASA.","Read GSM360127 on GEO.","None for NASA.","NOT CONFIRMED.")

add2("LB35","OSD-111","Archive description names Bion M2 / M3 for two EDL samples","NOT CONFIRMED","3","archive wrong","2 of 18","R3",
 "`s_OSD-111.txt`/`i_Investigation.txt`: Comment[Mission Name] \"Bion_M1\", Flight Program \"BION-M1 biosatellite\" (study title: 30 days space flown mice).",
 "GEO descriptions of BF EDL2 and BF EDL3: \"... flown 30 days aboard on Bion M2 / Bion M3\"; all other 16 records say Bion M1.",
 "Bion M1.",
 "The study is a single flight (the title), the ground and vivarium controls in the same series say Bion M1, and the BION-M1 flight is the one NASA names. Typographical error in two descriptions.",
 "Archive description text.","None for NASA.","Read the descriptions of GSM for BF EDL1 to 3.","None for NASA.","NOT CONFIRMED.")

add2("LB36","OSD-342","'Maintained in microgravity at Explora BioLabs' for the 14-day recovery samples","NOT CONFIRMED","3","not an error","2 of 10","R3",
 "`s_OSD-342.txt`: Plasma_flight_recovery_*: Spaceflight \"Space Flight\", Dissection Timeline \"14 days after landing\" (explicit).",
 "GEO description: \"... maintained in microgravity at Explora BioLabs\".",
 "NASA as is.",
 "The recovery group is the flight animals sampled 14 days after return (mice flown on the ISS and kept at Explora BioLabs, a ground facility, after landing). The archive sentence is loose wording; NASA's timeline value states the real situation. The flight group is still the correct group for them.",
 "Nobody (archive wording).","None.","Compare the Dissection Timeline value with the description.","None.","NOT CONFIRMED.")

add2("LB37","OSD-999","Cell line 01582 at NASA (title), 10582 in the archive characteristics","CANNOT DETERMINE","3","new (cosmetic)","6 of 48","R3",
 "`s_OSD-999.txt`: Characteristics[cell line] \"01582\" for GSM9278556 to 561 (female organoids).",
 "GEO title \"derived from 01582 cell lines\"; GEO characteristics \"cell line: 10582\".",
 "Unknown (01582 or 10582).",
 "Sex is not at issue (all six are female; the male line is SC1014). The record gives two spellings of the same line; the digits are transposed in one of them. No public source consulted gives the line's catalogue number; the depositors' methods or the cell-bank record would settle it.",
 "Archive (internally inconsistent); NASA follows the title.","Cosmetic for analysis; a user cannot match the line to a cell bank. Tier 3.",
 "Read title and characteristics of GSM9278556.","None until the depositor says which.","What would settle it: the depositors' cell-line list or paper methods.")

add2("LB38","OSD-133","Collection date for Russian day-6 ground controls","NOT CONFIRMED","3","archive wrong","3 of 14","R4",
 "`s_OSD-133.txt`: DRR076077 to 079 (SAMD00066541, \"Wholebody Ground Control Russia\", 6 day): Completion Date 29-Oct-2012.",
 "BioSample collection date 2012-10-25 (the date of the day-2 Japanese samples).",
 "29 Oct 2012 (NASA as is).",
 "The same BioSample title says day 6; day 2 is 25 Oct and the flight day-6 Russian samples are 29 Oct (BioSample and NASA agree for SAMD00066540). 25 Oct plus 4 days is 29 Oct. The archive date for the ground controls is the day-2 date copied down.",
 "Archive attribute.","None for NASA.","Compare SAMD00066540 and SAMD00066541 collection dates.","None for NASA.","NOT CONFIRMED.")

add2("LB39","OSD-305","Archive source names count ATCC 27593 to 27603; characteristics say ATCC 27592","NOT CONFIRMED","3","archive wrong","11 of 12","R4",
 "`s_OSD-305.txt`: Strain ATCC 27592 in all 12 samples.",
 "GEO source names \"ATCC 27592\", then 27593, 27594, ... 27603 (one more per sample); characteristics \"strain: ATCC 27592\" in all 12.",
 "ATCC 27592 (NASA).",
 "A single-strain study (Serratia liquefaciens; title) cannot have twelve different ATCC numbers; the source names are a spreadsheet auto-increment. NASA's value is also the one in the characteristics.",
 "Archive source-name text.","None for NASA.","Read the source names of GSM3399626 to 636.","None for NASA.","NOT CONFIRMED.")

add2("LB40","OSD-356","BioSample record with a plant as organism for one Vibrio sample","NOT CONFIRMED","3","archive wrong (deposit)","1 of 88","R4",
 "`s_OSD-356.txt`: SRX4966696 (L18_12HM_L4): Vibrio fischeri ES114 hfq mutant, 12 h simulated microgravity.",
 "BioSample SAMN10360407: title \"Plant sample from Guizotia abyssinica\", organism Guizotia abyssinica; its attributes and its ENA experiment title still describe the hfq mutant.",
 "Organism Vibrio fischeri.",
 "The same record's attributes and ENA experiment agree with NASA; the organism and title are a wrong-template entry by the submitter. (Separate from fourth-batch R10, which concerned run ordering and was not confirmed.)",
 "Deposit (BioSample SAMN10360407).","None for NASA's tables.","Open BioSample SAMN10360407.","None for NASA; the submitter could correct the record.","NOT CONFIRMED as a NASA error.")

add2("LB41","OSD-497","Species names differ for 5 strains (and 2 'fungal sp.')","NOT CONFIRMED","3","taxonomic update","5 of 51 (plus 3 spelling and synonym cases, 2 named-versus-unnamed)","R4",
 "`s_OSD-497.txt`: Organism per the sample name, for example \"Phialocephala fluminis FJI-L2-BK-P2\"; strain names agree with the archive.",
 "BioSample organism for the same strain: Knufia fluminis, Pasadenomyces melaninifex, Aaosphaeria pasadenensis, Floridaphiala radiotolerans, Cystobasidium onofrii; 'fungal sp.' strains: Naganishia kalamii and \"Tremellales sp.\"; spelling (costaricaensis/costaricensis, endophytica/endophyticum) and the synonym Acremonium citrinum / Waltergamsia citrina.",
 "The current identification (BioSample/ENA) would be the up-to-date name; NASA's value is the identification at deposit time.",
 "The strain designations are identical and the ENA organism equals the BioSample organism; several are newly described species (names that did not exist at deposit). This is taxonomic revision, not an identity conflict. Which names are valid today needs the species descriptions; not checked.",
 "Nobody (outdated name at NASA).","A user searching by current species name would miss the strains. Tier 3.","Compare the organism cells for FJI-L2-BK-P2.","Optionally refresh Organism from the current BioSample records.","NOT CONFIRMED as an error.")
