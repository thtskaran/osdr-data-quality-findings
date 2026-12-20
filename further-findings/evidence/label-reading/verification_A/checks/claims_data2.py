# Claim sheets part 2: known items, probable, guess
from claims_data1 import C, add

def known(id, study, reader, conf, rows, flag, ref, note, extra=None):
    add(id=id, study=study, reader=reader, conf=conf, rows=rows, flag=flag,
        record='See the earlier verification sheet: '+ref, archive='As the run recorded (label-reading/answers/%s.csv, rows for %s).' % (reader, study),
        should='See '+ref, how='Marked as re-found, not re-verified. '+note,
        who='See '+ref, effect='See '+ref, five='See '+ref, verdict='KNOWN (re-found)', tier='as earlier sheet', status='known', conf_note='-')

known('LA18','OSD-3','R2','sure','18 of 18','Archive accession on the assay table is the mirror (opposite group) of the sample-table accession for every sample',
 'third_batch T01 / fourth_batch A01 (OSD-3)', 'The run found it by reading the GEO descriptions beside the tables; this is independent re-discovery.')
known('LA19','OSD-289','R1','sure','6 of 18','MHU-2 flight thymus: 1G by centrifugation and uG exchanged against the DDBJ titles (MHU2_thymus_mg1-3 / ag1-3)',
 'second_batch N04 and fourth_batch R05 (OSD-289)', 'run rows SAMD00185347-52 are exactly the 6 exchanged flight rows.')
known('LA21','OSD-825','R2','sure','11 of 40','Animal (run) attached to the wrong sample; GEO titles M9 and M10, M15, F10 and F11 against the ENA sample reached through the assay-table accession',
 'fourth_batch A06 (OSD-825), second check E5', 'run pattern (11 of 40) equals the confirmed count.')
known('LA22','OSD-871','R1','sure','13 of 23 (6 cross the microglia factor, 7 swaps inside one condition)','ENA sample reached through each GSM is another sample\'s in 13 of 23 rows',
 'fourth_batch A07 (OSD-871), second check E4', 'run rows: 6 crossing the Co-culture factor and 7 same-condition swaps; they match the 13 of 23.')

add(id='LA20', study='OSD-532', reader='R2', conf='sure + probable', rows='17 (1 known; 5 new)',
 flag='GSM6594654 Altered Gravity "1G on Earth" in the microgravity group (KNOWN); GSM6594655-59 strain C57BL/6NCrl v C57BL/6J (NEW)',
 record="s_OSD-532.txt: Characteristics[Strain] 'C57BL/6NCrl' for the five ground-control mice; 'C57BL/6J' for the 12 flight mice.",
 archive="GEO: strain C57BL/6J for all 17 (tables/OSD-532.csv).",
 should="Strain C57BL/6J for the five ground-control mice.",
 how="Known part (MG6, 1G on Earth) re-found: second_batch N01. Strain: the paper (PMID 38862469, PMC11166646) says of the MHU-1 mouse plasma 'Ground control (GC) samples had been derived from the same genetic background' as the flight mice. NASA's 6NCrl label appears to come from the 'C57-6CR' naming convention of NASA's sample names. A Nnt exon-deletion test could not be run (plasma cell-free RNA study; no tissue expression table in NASA's folder).",
 who="NASA ISA sample table (strain), against the deposit and the paper.",
 effect="A false strain difference between ground and flight (5 of 17 rows; tier 2: wrong value a careful user would trip over; not a group assignment).",
 five="s_OSD-532.txt: Strain of GSM6594655 'C57BL/6NCrl'; GEO GSM6594655: 'strain: C57BL/6J'.",
 verdict='CONFIRMED IN PART', tier='2 (strain); MG6 item known', status='strain new, MG6 known', conf_note='medium')

add(id='LA23', study='OSD-288', reader='R2', conf='sure + probable', rows='9 (3 strain)',
 flag='Accession mirror order (KNOWN: extract name runs in reverse); GSM ground-control strain C57BL/6NCrl v C57BL/6J (NEW)',
 record="s_OSD-288.txt: Characteristics[Strain] C57BL/6NCrl for the three ground-control spleens (sample names '6CR').",
 archive="DDBJ BioSample (EBI BioSamples): strain C57BL/6J for all 9.",
 should="C57BL/6J for the three ground controls (same mission as OSD-532, whose paper says the controls share the genetic background).",
 how="Pattern part: fourth_batch A08 (known). Strain: BioSample says 6J for 9 of 9; the MHU-1 design statement in the OSD-532 paper applies to the same mission. Label-free Nnt test (checks/la_288_nnt.py/.out, stated before running: 6J-like if Nnt < 50% of 6N-like): Nnt normalised counts of the 3 ground controls 227-251, of the 6 flight samples 157-268, no group difference; the test cannot discriminate in spleen at gene level (it needs exon-level reads) and gives no support to a 6N label, but also cannot prove 6J.",
 who="NASA ISA sample table (probably the '6CR' name convention).",
 effect="False strain difference on 3 of 9 rows (tier 2/3; the strain is not a factor).",
 five="s_OSD-288.txt strain column for the GC rows against BioSample SAMD001595xx.",
 verdict='CONFIRMED IN PART', tier='3', status='pattern known; strain new', conf_note='low-medium')

# ---------------- probable
add(id='LA24', study='OSD-9', reader='R1', conf='probable', rows='3 of 6',
 flag='NASA factor "Fe-56 ion radiation" for cells that, in the archive, were exposed to activated medium',
 record="s_OSD-9.txt: Factor Value[Ionizing Radiation] 'Fe-56 ion radiation' with parameters 2.5 gray, 1 GeV/n, LET 148 keV/um on the 3 treated samples (GSM415016, 018, 020).",
 archive="GEO titles 'Activated medium Experiment n'; source 'TK6 exposed to activated medium 3 hours'. NASA's own study description: 'cells resuspended in medium activated by exposure to 2.5 Gy HZE ... mock irradiated vs. cells exposed to activated medium'; NASA's title 'Response of human lymphoblastoid cells to activated medium'.",
 should="Factor value for the treated samples: 'medium conditioned by Fe-56-irradiated cells' (the cells measured were not themselves irradiated); the 2.5 Gy belongs to the donor cells.",
 how="Read from the NASA s_ file and the investigation file (both inside NASA's record agree on what happened); no external test needed.",
 who="NASA's factor/parameter wording (simplification).",
 effect="A user selecting 'irradiated' cells gets cells that were never irradiated (3 of 6). The NASA study description is correct. Tier 3 (misleading label, correct text elsewhere in the record).",
 five="s_OSD-9.txt row GSM415016: Fe-56 ion radiation; i_Investigation.txt study description: 'cells exposed to activated medium'.",
 verdict='CONFIRMED IN PART', tier='3', status='new', conf_note='high')

add(id='LA25', study='OSD-34', reader='R1', conf='probable', rows='7 of 50',
 flag='Exposure duration "80h" in GEO titles of 7 samples is absent from NASA\'s factors',
 record="s_OSD-34.txt: no duration factor; GSM836093-94 (uG, Magnetic Levitator, 5 day female) are in the run sheet as Rep4-5 of the same group as GSM836079-81; likewise GSM836095-96 with 082-084 (1G) and GSM836097-99 with 088-092 (outside magnet).",
 archive="GEO titles of those 7 samples contain '80h'; the 12 samples of the same conditions have no duration in the title. The series text does not state the duration of the other samples.",
 should="Unknown.",
 how="The Drosophila paper for this series (PMID 22296880, PMC3305489) describes exposures of 26 h and up to 22 days and does not describe an 80-h adult exposure in the sections read (keyword search for '80 h' found only distances). The GEO series text does not give the duration of the samples whose titles have none. Whether 80 h is a separate condition or an additional batch of the same condition cannot be determined from public text; it would be settled by the depositors (the paper's authors) or the supplementary sample sheet.",
 who="Undetermined: NASA drops a distinction the archive makes in the titles.",
 effect="If the 80-h samples are a different exposure time, 7 of 50 samples sit in groups of different duration (tier 2); otherwise nothing.",
 five="GEO GSM836093 title '... 80h (0g*) ...' v NASA run sheet group name.",
 verdict='CANNOT DETERMINE', tier='n/a (3 if confirmed in part)', status='n/a', conf_note='low')

add(id='LA26', study='OSD-286', reader='R1', conf='probable', rows='8',
 flag='NASA capsule CRV2/CRV1 against BioSample CRV6/CRV5',
 record="s_OSD-286.txt: Factor Sample Location CRV2 (4 rows) / CRV1 (4 rows); experiment-style names follow the ENA experiment titles 'CRV2-L2 PMA treated'.",
 archive="BioSample names 'CRV6-L2', 'CRV5-L4', collection dates 2015-03-18 (CRV6) and 2014-11-20 (CRV5); ENA experiment titles use CRV2/CRV1.",
 should="Consistent: the same four libraries carry both names in a one-to-one way (CRV2 = CRV6, CRV1 = CRV5; location numbers agree: L1 = Location 1 Outside, L2 = Location 7 Inside, L4 = Location 4 Inside, L2 = Location 2 Outside for the other flight).",
 how="8 of 8 rows map consistently between the archive's two naming schemes (flight numbering v cargo-vehicle numbering); no row is contradictory.",
 who="Nobody; two naming schemes in the archive.",
 effect="None; a note that CRV1/2 are the depositors' library names for the vehicles named CRV5/6 in BioSample would help.",
 five="BioSample SAMN14439380 'CRV6-L2' v ENA experiment 'CRV2-L2 PMA treated'.",
 verdict='NOT CONFIRMED', tier='n/a', status='naming', conf_note='medium')

add(id='LA27', study='OSD-306', reader='R1', conf='probable', rows='3',
 flag='NASA organism "Agrobacterium genomosp. 3" against ENA sample title "Agrobacterium tumefaciens" (1 of 3)',
 record="s_OSD-306.txt: Agrobacterium genomosp. 3 (3 of 3).",
 archive="BioSample: Agrobacterium tomkonis (3 of 3); ENA sample title of IIF1SW-B1 says 'Agrobacterium tumefaciens' (a template title; the other two say tomkonis).",
 should="No change: genomospecies 3 is the older name of the taxon now named tomkonis in the BioSample; the ENA title for one sample is the archive's own inconsistency.",
 how="BioSample organism (3 of 3) is the submitter's own; ENA title text for one of the three disagrees with the BioSample of the same sample.",
 who="Archive (ENA title of one sample); NASA is consistent with the BioSample as a synonym.",
 effect="None for NASA.",
 five="ENA sample for IIF1SW-B1 title v BioSample organism.",
 verdict='NOT CONFIRMED', tier='n/a', status='archive internal', conf_note='medium')

add(id='LA28', study='OSD-524', reader='R1', conf='probable', rows='41 (18 irradiated labels; 5 standards)',
 flag='Offspring labelled irradiated where the parents were treated; standard-curve records in the study',
 record="s_OSD-524.txt: Factor Ionizing Radiation 'Cobalt-60 gamma radiation' for 18 F1-F3 embryo samples with parameters exposure 27 day, dose 5.2 Gy, rate 8.7 mGy/h; 5 samples GSM2684094-98 (BisPCR2_ControlDNA_0-100%) as 'non-irradiated', Generation 'Not Applicable', Material 'whole embryos', Age 6 dpf.",
 archive="GEO: 'parental treatment: 8.7 mGy/h' (or control) for the 36 embryo samples; the five standards are 'treatment: ControlDNA' with files 'Results_Standard_Curve.xlsx' (methylation standard dilutions 0, 25, 50, 75, 100%), not animals.",
 should="(a) The irradiated label belongs to the parental generation (F0); the embryos are unexposed offspring (factor value like 'parental irradiation'). (b) The 5 standard-curve rows are control DNA mixtures, not zebrafish embryos: Material Type and the 'non-irradiated whole embryo' description are wrong for them.",
 how="Archive text and NASA's own parameters (exposure duration 27 day: embryos at 5.5 hpf were not exposed 27 days). (a) follows the archive's wording ('parental treatment') so NASA's factor is a loose labelling of lineage, found in all 18 rows. (b) The GEO record is itself 'tissue: whole embryos' for the standards, so NASA copied the archive's text, but the calibration records are not samples.",
 who="(a) NASA's factor wording (the archive says parental); (b) GEO record, copied by NASA.",
 effect="(a) tier 3 (a careful user reads the parameter and the description). (b) 5 of 41 rows are not biological samples and sit in the 'non-irradiated' group (tier 2 for anyone counting controls). NASA has no processed table for this study (raw md5 list only).",
 five="s_OSD-524.txt rows GSM2684094-98: Material 'whole embryos'; GEO GSM2684094: 'treatment: ControlDNA', file Results_Standard_Curve.xlsx.",
 verdict='CONFIRMED IN PART', tier='2 (standards) / 3 (parental wording)', status='new', conf_note='high')

add(id='LA29', study='OSD-539', reader='R1', conf='probable', rows='18 (1)',
 flag='GSM6238910 title letter c (lab control) but NASA Parabolic Flight',
 record="NASA: GSM6238910 = Treatment 'Parabolic Flight', donor 6.",
 archive="GEO title 'ScADR6c_S42' (the other 'c' sample of donor 6 is GSM6238911 'ScADR6c_S43'), characteristic 'mechanical condition: ParabolicFlight'.",
 should="Parabolic Flight (NASA correct): the library numbers run S36-S38 for donor 4 (a, b, c), S39-S41 for donor 5, so S42 is donor 6's 'b' (flight) and S43 its 'c'; the title letter of S42 is a typo.",
 how="Index sequence of the 18 libraries (tables/OSD-539.csv) plus the explicit condition field; no other donor has two 'c' samples.",
 who="GEO title typo; NASA right.",
 effect="None.",
 five="GEO GSM6238910 characteristics 'mechanical condition: ParabolicFlight'.",
 verdict='NOT CONFIRMED', tier='n/a', status='archive typo', conf_note='high')

add(id='LA30', study='OSD-793', reader='R1', conf='probable + guess', rows='16 (8 + 6)',
 flag='Archive splits flight animals into High 5mC and Low 5mC groups, NASA does not; ground-control library names (HCLAR v HGCISS) against NASA 23/40 day',
 record="s_OSD-793.txt: Factors Spaceflight, Euthanasia Location, Dissection Condition, Duration; no high/low methylation factor.",
 archive="GEO/BioSample treatment: 'Flight group High 5mC' (6 samples SAMN41611948-43) and 'Flight group Low 5mC' (4 samples); ground rows 'Ground Control' with library names HCLAR01/13/17 (carcass, 23 d) and HGCISS01-03 (40 d, upon euthanasia).",
 should="High/Low 5mC is a depositor grouping of flight animals by a measured 5mC level (an outcome); NASA does not record it. The ground-control library names are consistent with NASA's two ground blocks (HCLAR = 23 d carcass; HGCISS = 40 d upon euthanasia): 6 of 6.",
 how="Cross-read 16 rows (tables/OSD-793.csv); no contradiction in the ground block. The High/Low grouping is information missing in NASA's table.",
 who="Omission in NASA's factors (not a wrong value).",
 effect="Tier 3 (omitted classification of flight animals; an analysis comparing flight v ground is unaffected).",
 five="GEO GSM8298438 title 'Flight group High 5mC' v s_OSD-793.txt factors.",
 verdict='CONFIRMED IN PART', tier='3', status='new', conf_note='medium')

add(id='LA31', study='OSD-15', reader='R2', conf='probable', rows='8 (2)',
 flag='OSD-15 lists GSM424832/33, which OSD-14 lists as its own vertical RWV samples (foreign samples?)',
 record="s_OSD-15.txt: Paer_PA01_cells_RWV-V_Rep1/2 = GSM424832/33, Spaceflight 'Not Applicable', Altered Gravity 'uG by rotating wall vessel'.",
 archive="GEO GSE22684 (OSD-15's series) lists GSM424832 and GSM424833 among its samples; its overall design reads 'Two RWV samples also examined (did not re-analyze them, only compared the outputs)'. Live fetch 19 Dec 2026.",
 should="Included legitimately by the depositors.",
 how="GEO series sample list and overall design (checks/la_14_test.out context). The only real issue is the opposite gravity label of the same two arrays in OSD-14 (see LA02).",
 who="Nobody for the inclusion.",
 effect="None for OSD-15; the contradiction with OSD-14 is LA02.",
 five="GEO GSE22684: Series_sample_id GSM424832, GSM424833.",
 verdict='NOT CONFIRMED', tier='n/a', status='by design', conf_note='high')

add(id='LA32', study='OSD-35', reader='R2', conf='probable + guess', rows='5 (2)',
 flag='GSM889562 hypergravity "3G" (NASA) against GEO description "10G"; GSM889561 NASA comment names "Space Flight" for the clinorotation sample',
 record="NASA: Altered Gravity '3G with centrifugation' for Cele_N2_wo_HG; the comment of Cele_N2_wo_suG (clinorotation) reads 'Sample description: Sample name: Space Flight'.",
 archive="GEO GSM889562: characteristic 'stress: 3G', description 'worms grown under hyper gravity condition (10G)'; GEO GSM889561: title 'Clino Rotation'.",
 should="Hypergravity level: cannot be determined (GEO says 3G and 10G in two fields; neither paper PMC3390002 nor the ICE-First review gives it in the text read). Comment of the clinorotation row: 'Clino Rotation'.",
 how="First: archive contradicts itself; NASA follows the characteristic; no independent evidence found. Second: NASA's comment for GSM889561 is a copy of the row above (tables/OSD-35.csv, nasa_comments).",
 who="(1) GEO (internal); (2) NASA comment cell.",
 effect="(1) hypergravity magnitude unsettled (tier 2 if 3G is wrong). (2) cosmetic text in a Comment column (tier 3), the factor values are right.",
 five="s_OSD-35.txt comment of Cele_N2_wo_suG; GEO GSM889562 description '(10G)'.",
 verdict='CONFIRMED IN PART', tier='3 (comment); level CANNOT DETERMINE', status='new', conf_note='medium')

add(id='LA33', study='OSD-318', reader='R2', conf='probable', rows='23 (10)',
 flag='NASA sham-irradiated for GSM3688552-61 against archive "BALB/c-Irradiated host" on every row',
 record="NASA: 5 CAPE + sham and 5 sucrose + sham hosts (10), 9 CAPE + gamma and 4 gamma only (13); NASA's study description: tumours grown in irradiated v sham-irradiated hosts.",
 archive="GEO source text is the same on all 23 samples ('p53null mammary tumor, BALB/c-Irradiated host'), a generic group-level phrase; the sample titles carry CAPEg/GAMMA (irradiated) or CAPE/SHAM (sham) tags.",
 should="No change.",
 how="Sample-title tags agree with NASA's factor 23 of 23 (CAPEg1-9 and GAMMA10-13 gamma; CAPE14-18 and SHAM19-23 sham).",
 who="Nobody (archive text is generic).",
 effect="None.",
 five="GEO GSM3688557 title 'A1402_1CR - SHAM19'.",
 verdict='NOT CONFIRMED', tier='n/a', status='archive generic', conf_note='high')

add(id='LA34', study='OSD-326', reader='R2', conf='probable', rows='8',
 flag='NASA age at launch 9 week against GEO age 6-8 weeks',
 record="s_OSD-326.txt: Age at Launch 9 week (8 of 8).",
 archive="BioSample: age 6-8 weeks.",
 should="NASA's value is right.",
 how="Paper (PMID 32511780, PMC7689867): 'Briefly, 9-week-old, male C57BL/6j mice were used for this study ... euthanized 24 to 28 days post-launch when the mice were ~13 weeks of age.'",
 who="The archive's age (a range that excludes the paper's 9 weeks).",
 effect="None for NASA.",
 five="Methods of the paper: '9-week-old, male'.",
 verdict='NOT CONFIRMED', tier='n/a', status='archive wrong', conf_note='high')

add(id='LA35', study='OSD-354', reader='R2', conf='probable + guess', rows='230 (1 + 2)',
 flag='GSM4716215 developmental stage Middle Adult v young adult; A584 post (young adult) against A584 pre (middle aged)',
 record="s_OSD-354.txt: GSM4716215 (C600): Characteristics[developmental stage] 'Middle Adult' but Factor Age '18-39 year'; GSM4716101 (A584_post): Young Adult, 18-39 year; GSM4716231 (A584): Middle Adult, 40-60 year.",
 archive="GEO GSM4716215: 'age group: young adult'; GSM4716101: young adult; GSM4716231 'middle aged adult'. Original deposits (live fetch): GSM2793622 (C600) 'developmental stage: young adult'; GSM2793249 (A584, the pre-training sample re-analysed as GSM4716231) 'middle aged adult'.",
 should="C600: Young Adult (NASA's stage cell is wrong for 1 row; its Factor already says 18-39). A584_post (GSM4716101): the same subject as A584 (middle aged adult), so its age group should be 40-60, middle aged; the deposit's 'young adult' for the post sample is inconsistent with the subject's own pre sample.",
 how="Counted over 230 rows (checks): stage v factor v archive agree in 229 rows; the only internal NASA mismatch is GSM4716215. For A584 the original series gives the subject as middle aged; two samples of one person cannot differ in age group.",
 who="C600: NASA's characteristic cell. A584_post: the depositor's new series (copied by NASA).",
 effect="C600: 1 of 230 (tier 3, internal inconsistency). A584_post: one sample's Age factor (tier 2) puts a middle-aged subject's post-training sample in the young group; NASA has no processed table here.",
 five="s_OSD-354.txt row GSM4716215: stage 'Middle Adult' v Factor 18-39 year. GEO GSM2793249 (A584) 'middle aged adult' v GSM4716101 (A584_post) 'young adult'.",
 verdict='CONFIRMED', tier='3 (C600) / 2 (A584_post)', status='new', conf_note='medium')

add(id='LA36', study='OSD-369', reader='R2', conf='probable', rows='6',
 flag='NASA He-4 / 0.5 Gy against archive description "0.1 Gy-proton irradiated"',
 record="s_OSD-369.txt: He-4 ion radiation (3), sham (3).",
 archive="GEO title 'Epi_200_0.5Gy rep1', treatment '0.5Gy'; description 'Gene expression in 0.1 Gy-proton irradiated tissue model, 4h postirradiation'.",
 should="No change (NASA's study title says 0.5 Gy alpha-particles).",
 how="Title and treatment fields (6 of 6) agree with NASA; the description is a template (same as LA17).",
 who="GEO description.",
 effect="None.",
 five="GEO GSM589495: treatment 0.5Gy v description 0.1 Gy-proton.",
 verdict='NOT CONFIRMED', tier='n/a', status='archive internal', conf_note='high')

add(id='LA37', study='OSD-546', reader='R2', conf='probable', rows='13 (3)',
 flag='GSM2696768-70 NASA "standard" medium; GEO source text "cultured in osteogenic medium"',
 record="NASA: Treatment 'standard' (ground control, 3 rows).",
 archive="GEO titles 'Total RNA from ground cells, Standard medium', characteristic 'medium: standard'; source text 'hBMSCs on ground cultured in osteogenic medium' (copied from the osteogenic ground samples GSM2696765-67).",
 should="Standard (NASA right).",
 how="3 of 4 GEO fields (title, characteristic, group) say standard; the source text of 3 rows is a copy of the neighbouring group.",
 who="GEO source text.",
 effect="None.",
 five="GEO GSM2696768: 'medium: standard'.",
 verdict='NOT CONFIRMED', tier='n/a', status='archive typo', conf_note='high')

# ---------------- guess
add(id='LA39', study='OSD-278', reader='R1', conf='guess', rows='3 of 12 (flagged), 6 by the same logic',
 flag='Spaceflight = Space Flight for host flies injected with bacteria that were flown',
 record="s_OSD-278.txt: Spaceflight 'Space Flight' / 'Ground Control' for the fly RNA-seq samples.",
 archive="GEO 'Space bacteria injected' / 'Ground bacteria injected'. Paper (PMID 32047838, PMC7000411): host flies were reared on the ground; Serratia marcescens was grown on the ISS or on the ground and injected into the flies.",
 should="The factor describes the origin of the injected bacteria, not the flies. A value like 'bacteria grown in space' would be accurate.",
 how="Paper abstract: S. marcescens 'was significantly more lethal to Drosophila after growth on the International Space Station than ground-based controls'; 'infected ground-reared host'.",
 who="NASA's choice of the standard Spaceflight factor for a design where only the pathogen flew.",
 effect="3 flight-labelled + 3 ground-labelled infected groups: tier 2 for a user selecting 'flown flies'.",
 five="Paper methods: 'ground-reared host' and 'spaceflight samples of S. marcescens'.",
 verdict='CONFIRMED IN PART', tier='2', status='new', conf_note='medium')

add(id='LA40', study='OSD-548', reader='R1', conf='guess', rows='6',
 flag='Age 10 week (NASA) against 11 weeks (GEO)',
 record="NASA: age 10 week (6 of 6); NASA study description 'after 28 days of tail suspension ... in 10-week-old male C57BL/6 mice'.",
 archive="GEO: 'age: 11 weeks'.",
 should="Undetermined: 10 weeks at the start of tail suspension (NASA's text) and 11 weeks at the age the depositor reports are not necessarily in conflict (the animals would be 14 weeks at sacrifice).",
 how="No linked paper (no PMID in the record). Settles with the depositor's methods.",
 who="Undetermined.",
 effect="1 week on 6 rows: tier 3 at most.",
 five="GEO sample characteristic 'age: 11 weeks'.",
 verdict='CANNOT DETERMINE', tier='n/a', status='n/a', conf_note='low')

add(id='LA41', study='OSD-946', reader='R1', conf='guess', rows='44 (22)',
 flag='NASA time "plus 64 day" against archive "after 70d Bed Rest"',
 record="NASA Time 'plus 64 day' on the 22 post-bed-rest samples.",
 archive="GEO titles 'after 70d Bedrest'.",
 should="No change.",
 how="Paper (PMID 38650118) abstract: 'the genomic response of the participants' vastus lateralis on day 64 of bed rest' in a 70-day study: 64 is the biopsy day, 70 the bed-rest length.",
 who="Nobody.",
 effect="None.",
 five="Abstract of PMID 38650118.",
 verdict='NOT CONFIRMED', tier='n/a', status='convention', conf_note='high')

add(id='LA42', study='OSD-722', reader='R2', conf='guess', rows='96 (3)',
 flag='Hatchling baseline samples labelled "Inoculated with V. fischeri / Symbiotic" at 0 hour',
 record="s_OSD-722.txt: GSM7892959-61: Symbiosis 'Symbiotic', Treatment 'Inoculated with V. fischeri.', Time 0 hour, Microgravity 'Not Applicable'.",
 archive="GEO: 'treatment: Hatchling', developmental stage juvenile, no inoculation; the other 93 rows are 2-24 h samples labelled Gravity/Microgravity x apo/sym.",
 should="Baseline hatchlings (before inoculation; aposymbiotic by nature) - Treatment 'None / baseline', Symbiosis 'Aposymbiotic' or not applicable.",
 how="Counts of design cells (checks): apo 48 rows non-treated, sym 45 rows inoculated at 2-24 h and the 3 hatchlings at 0 h; hatchlings cannot be symbiotic at time zero.",
 who="NASA's ISA (a time-zero convention applied to the baseline).",
 effect="3 of 96 rows: tier 3.",
 five="s_OSD-722.txt GSM7892959 Treatment v GEO title 'Hatchling 1'.",
 verdict='CONFIRMED IN PART', tier='3', status='new', conf_note='medium')

add(id='LA43', study='OSD-881', reader='R2', conf='guess', rows='76 (1)',
 flag='GSM9055395 (F16): NASA cesium-137 gamma group; GEO field Gamma but dose 0 cGy',
 record="NASA: group 'Female cesium-137 gamma Normal Diet 530 day' (n 4) in the SampleTable; parameter dose 0 centigray.",
 archive="GEO: 'field: Gamma | dose: 0 cGy' (the other 3 gamma females: 100 cGy; 39 shams: field Sham, 0 cGy).",
 should="Either a sham animal (group should be sham, n 5 v 3 gamma) or a gamma animal with a mistyped dose.",
 how="Label-free (checks/la_881_test.py/.out): among the 8 female normal-diet 530-day animals, F16 is slightly nearer the sham centroid (RMS 0.462) than the gamma centroid of the 3 other gamma animals (0.521); correlation with the 4 shams +0.03/+0.03/-0.05/-0.37, with the other 3 gamma animals -0.30/-0.30/+0.01. Only 3 gamma animals exist, they correlate poorly with each other (0.53 for one pair), so the test leans to 'sham-like' without deciding it.",
 who="Undetermined (depositor record is internally inconsistent).",
 effect="If F16 is a sham, the gamma v sham contrast in this stratum uses a wrong member in 1 of 4 gamma samples (tier 1); if the dose is a typo nothing changes.",
 five="GEO GSM9055395 characteristics 'field: Gamma | dose: 0 cGy'.",
 verdict='CANNOT DETERMINE', tier='n/a (1 if sham)', status='n/a', conf_note='low; settle with depositor animal records')

add(id='LA44', study='OSD-998', reader='R2', conf='guess', rows='20 (8)',
 flag='NASA 1 / 4 / 15 minute; archive file names in description read instant / 1 min / 15 min',
 record="NASA Time of Sample Collection After Treatment: 1 minute (GSM6886646-49), 4 minute (GSM6886650-53), 15 minute (GSM6886654-57).",
 archive="GEO titles '..A-1min-53' / '4min-57' / '15min-61' (agree with NASA); BAM file names in the description '...A-instant-53', '...A-1min-57', '...A-15min-61'.",
 should="Undetermined.",
 how="Title (3 of 4 time groups) agrees with NASA; the BAM names, produced by the depositor's alignment, use a different scheme for the first two groups. The ordering of times is the same either way, so a trend test is not affected; only the labelled minutes. No paper/PMID in the record.",
 who="Undetermined.",
 effect="Time value for 8 of 20 rows (tier 2 if the file names are right).",
 five="GEO GSM6886650 title '4min' v description file 'A-1min-57'.",
 verdict='CANNOT DETERMINE', tier='n/a', status='n/a', conf_note='low')

add(id='LA45', study='OSD-1005', reader='R2', conf='guess', rows='23 (2)',
 flag='GSM8954641/42: NASA "1G by random positioning machine" for the in-flight simulated-Earth-gravity samples',
 record="NASA: Altered Gravity '1G by random positioning machine' for -NC,SEG,CR rep1 and NC,SEG,CR rep1 (Space Flight).",
 archive="GEO: 'with simulated Earth gravity (SEG), with cosmic radiation'. Paper (PMID 42112470, PMC13154917): the flight units went into the ESA Kubik incubator on the ISS ('EUs positioning inside the Kubik incubator/centrifuge'); class 's1 g = simulated Earth gravity'; the random positioning machine was the ground simulation (class 'simulated microgravity').",
 should="'1G by centrifugation' (the in-flight 1 g reference), not a random positioning machine; a RPM was not on the ISS.",
 how="Paper text on Kubik/centrifuge and the symbol list; NASA's own other rows give 'uG by random positioning machine' for the ground simulated-microgravity group, so two different 1 g/RPM devices are conflated.",
 who="NASA ISA sample table.",
 effect="2 of 23 rows (tier 2: wrong device in an Altered Gravity factor).",
 five="s_OSD-1005.txt GSM8954641 Altered Gravity v paper figure legend 's1g = simulated Earth gravity' (Kubik).",
 verdict='CONFIRMED', tier='2', status='new', conf_note='medium')

add(id='LA46', study='OSD-183', reader='R2', conf='guess', rows='50 (20)',
 flag='Dose 0 gray on "direct irradiated bystander positive", 1 gray on "bystander negative" groups',
 record="NASA parameter 'absorbed radiation dose': control 0 gray; direct irradiated bystander negative 1 gray; direct irradiated bystander positive 0 gray; irradiated (bystander) negative 1 gray; irradiated bystander positive 0 gray (10 samples per group, both cell lines).",
 archive="GEO has no dose. Paper (PMID 25234738, PMC4261775): groups are unirradiated, bystander positive (BP; micronuclei > 20 %), directly irradiated corresponding to BP (DBP; > 50 %), bystander negative (BN; < 3 %), and directly irradiated corresponding to BN (DBN; > 50 %); 1 Gy alpha-particles to the directly irradiated cells only; bystander cells receive no radiation.",
 should="Dose 1 gray for DBP and DBN; 0 gray for BP and BN and controls. NASA has 0 gray for DBP and 1 gray for BN: 20 of 50 rows (10 DBP + 10 BN, both cell lines) carry the wrong dose; NASA's own Radiation Distance factor says 'bystander (34 micron Mylar)' for the BN rows. Also the Micronucleus Index factor of the directly irradiated groups ('> 20 percent' / '< 3 percent') follows the matched bystander group, not the paper's > 50 %.",
 how="Paper's group definitions (sentence in the Methods), compared with the NASA parameter column per group (checks printed in session; tables/OSD-183.csv).",
 who="NASA ISA parameter columns (dose assigned by micronucleus class instead of direct/bystander).",
 effect="Dose is a Parameter, the factor groups (Ionizing Radiation, Radiation Distance, Micronucleus Index) separate the five groups correctly, so NASA's group table is not changed; a user reading dose gets the wrong value for 20 of 50 rows: tier 2.",
 five="s_OSD-183.txt: group 'irradiated bystander negative' has Distance 'bystander' and absorbed dose 1 gray.",
 verdict='CONFIRMED', tier='2', status='new', conf_note='medium-high')
