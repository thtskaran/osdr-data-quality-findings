# Builds label-reading/consolidated.csv: one row per claim (LA, LB, LP) plus items raised by the second checkers (LX).
# Base fields come from the checks' own tables; every FINAL verdict, tier, row list and attribution below is my reading
# of the checks' sheets (and, where marked in l2_reconcile.out, of NASA's local copy of 17 Dec 2026).
import csv, os
V = 'label-reading/'
def rd(p): return list(csv.DictReader(open(V + p, newline='', encoding='utf-8')))
va = {r['id']: r for r in rd('verification_A/verdicts.csv')}; ra = {r['id']: r for r in rd('verification_A/register.csv')}
vb = {r['id']: r for r in rd('verification_B/verdicts.csv')}; rb = {r['id']: r for r in rd('verification_B/register.csv')}
vp = {r['id']: r for r in rd('verification_P/verdicts.csv')}; rp = {r['id']: r for r in rd('verification_P/register.csv')}
SEC = {'LB01': ('F1', 'CONFIRMED'), 'LB02': ('F2', 'CONFIRMED (3 rows tier 1; 2 free-text rows tier 3)'), 'LB07': ('F3', 'CONFIRMED'),
       'LB10': ('F4', 'CONFIRMED'), 'LB05': ('F5', 'CONFIRMED'), 'LA02': ('F6', 'CONFIRMED'), 'LA01': ('F7', 'CONFIRMED (the second check rated tier 1)'),
       'LA05': ('F8', 'CONFIRMED'), 'LP01': ('G1', 'CONFIRMED'), 'LP02': ('G2', 'CONFIRMED'), 'LP17': ('G3', 'CONFIRMED')}
def norm(v):
    v = v.upper()
    if v.startswith('KNOWN') or v.startswith('ALREADY KNOWN'): return 'KNOWN (re-found, not counted)'
    for k in ('NOT CONFIRMED', 'CANNOT DETERMINE', 'CONFIRMED IN PART', 'CONFIRMED'):
        if v.startswith(k): return k
    return v
D = {}
def C(i, final, tier, rows, correct, who, proc, inst, reason='', conf='', note='', stmt=None):
    D[i] = dict(final=final, tier=str(tier), rows=rows, correct=correct, who=who, proc=proc, inst=inst, reason=reason, conf=conf, note=note, stmt=stmt)
NO = 'no (no NASA processed table exists)'
# ---------------- verification A (readers R1, R2) ----------------
C('LA01', 'CONFIRMED', 2, '41 of 52 exome runs (16 of the 41 carry the other sex); control row 184 dose text 1 of 52 (tier 3)',
  'each sample with the run whose ENA sample alias and library name carry its own animal number (52-row table: ../label-second-check-x9/checks/F7_rows.csv)',
  "NASA's assay table (runs attached by position inside each group: 48 of 52 rows reproduce a rank pairing; ENA is self-consistent)", NO + ' (raw whole-exome reads only)',
  'class of A09 (OSD-391, within-group run swap, tier 2) and A05 to A07; not an instance', conf='high on the mismatch; medium on direction (reads could not decide sex)',
  note='Tier 2 on the reading of this consolidation (section vii item 3): genotype, radiation type and dose are the same for both animals in all 41 pairs, Sex is a characteristic and not a factor of this study, no processed table. First check 2, second check 1.',
  stmt='41 of 52 sequencing runs belong, per ENA, to another animal of the same genotype, radiation and dose group; for 16 the other animal is of the other sex. Whole-exome study (not RNA-seq).')
C('LA02', 'CONFIRMED', 1, '5 of 8 arrays: GSM424829-31 (RWV-H) and GSM424832-33 (RWV-V)',
  'GSM424829-31 = 1G by RWV (horizontal, normal gravity); GSM424832-33 = uG by RWV (vertical, LSMMG), as the depositors write in four fields and as NASA already has for GSM424832-33 in OSD-15',
  "NASA's factor assignment in OSD-14 (contradicts the deposit and NASA's own OSD-15)", 'yes: SampleTable groups and the contrasts (1G by RWV against uG by RWV, and each against RPM) follow the labels',
  'no (class: label exchanged against deposit, as N04 OSD-289)', conf='high that the labels contradict the depositors and OSD-15; medium that the depositors are right about the hardware (paper full text not read)',
  stmt='NASA labels the horizontal rotating-wall-vessel arrays uG and the vertical ones 1G; the depositors say the opposite, and NASA labels the same two vertical arrays uG in OSD-15.')
C('LA03', 'CONFIRMED', 1, '2 of 15: SP7 and SP8', 'SP7 = lab aft air vent; SP8 = STBD crew quarters air vent', "NASA's sample table (BioSample and ENA agree with each other and with the paper's site order; the laboratory's own sheet is not public)",
  NO + ' (16S counts only)', 'no (class: label exchanged between two samples)', conf='medium', note='Tier 1 on the reading of this consolidation (section vii item 3): Location is the only factor of the study and two samples sit in each other\'s level (precedent OSD-532). First check 2 (no processed comparison). Single check.')
C('LA04', 'CONFIRMED', 1, '2 of 72: GSM502123 and GSM502332', 'GSM502123 (24h-1g-A): 24 hour; GSM502332 (4h-mmg-A): 4 hour', "NASA's sample table", NO + ' (only the depositor\'s series matrix)',
  'no (class: label exchanged between two samples)', conf='high', note='Tier 1 on the reading of this consolidation (section vii item 3): Time is a design factor and each of the two samples sits in the other\'s level. First check 2. Single check.')
C('LA05', 'CONFIRMED', 2, '16 of 16 sample accessions', 'GSM3832693 to GSM3832708 (NASA lists GSM3932693 to GSM3932708: each is 100,000 too high); the SRR runs, sample names and flight/ground labels are right',
  "NASA's sample and assay tables; the wrong accession is the name of every column of the processed tables", 'identifiers only: processed tables carry the wrong accession in their column names; groups are right',
  'no (not T18, which concerns eye dissection in the same study)', conf='high', note='GEO records for the wrong numbers are Macaca fascicularis single-cell samples (checked in tables/OSD-255.csv: geo_organism, 16 of 16); the first check\'s sheet calls them "mouse stem-cell"; see section vii item 8.')
C('LA06', 'CONFIRMED IN PART', 3, '4 of 8 species names (3 more are genus-level generalisations)', 'the depositing laboratory\'s later names (2021 paper): IMV 01167 Aspergillus aff. floccosus; IMV 00882 Scedosporium sp.; IMV 00293 Fusarium oxysporum; IMV 00236 and 00045 unsettled',
  'nobody erred: NASA follows the 2017 publication, which the same laboratory later revised', NO, 'no', conf='medium', note='Tier 3 on the reading of this consolidation (first check 2): the names were right when published; handled like OSD-306 and OSD-497 (taxonomy revised).')
C('LA07', 'CONFIRMED', 2, 'organism 1 of 30 (SRR11948398); duplicate Source Name 1 of 30 (tier 3)', "Organism 'Bacillus amyloliquefaciens' (NASA: 'Thermus amyloliquefaciens', a name that exists in NCBI Taxonomy (taxid 1449080) but is the wrong organism for this isolate); Source Name of SRR11948398 'IIF7SG-B4'", "NASA's sample table (two typing errors)", NO, 'no', conf='high')
C('LA08', 'CONFIRMED', 2, '12 of 24 rows (channel-2 reference-RNA rows)', "Spaceflight 'Not Applicable' and no radiation dose on the 12 reference-channel rows", "NASA's sample table (the sample's factor was copied to the reference channel)", NO + ' (no group table)', 'no (class: OSD-396 handles this correctly)', conf='high')
for i, (s, by) in {'LA09': ('OSD-20', 'two colour channels of one array'), 'LA10': ('OSD-28', ''), 'LA11': ('OSD-31', ''), 'LA12': ('OSD-396', '')}.items():
    C(i, 'NOT CONFIRMED', '', va[i]['rows'], 'none', 'nobody (by design)', 'no', 'no', reason='by design: two-colour arrays, one GEO accession on both channel rows', conf='high')
C('LA13', 'NOT CONFIRMED', '', '8 (4+4); age 23', 'none: titles and sources agree with NASA; 65 d at launch + 12 d = 77 d', 'the archive: two GEO description lines crossed', 'no', 'no', reason='archive record wrong (crossed description text)', conf='high')
C('LA14', 'CANNOT DETERMINE', 'n/a (1 if NASA were wrong)', '6 of 6 (GEO description of Ground_001-003 says space flight and the reverse)', 'unknown', 'unknown; evidence favours NASA (title and sample description agree with NASA 6 of 6)', 'no', 'no', conf='low',
  note='Would settle it: the depositors\' sample sheet or a validated flight signature from another ICE-First dataset.')
C('LA15', 'CONFIRMED IN PART', 2, "(a) 6 of 24 samples (GSM341670-75) medium; (c) 24 channel-2 reference rows labelled flight/ground; (b) none", "(a) growth medium M9 minimal medium for GSM341670-75; (c) reference rows without flight/ground label; (b) NASA 'Ground Control' is right (GEO characteristic is a copy error)",
  "(a), (c) NASA's sample table; (b) the archive", NO, 'no (c: same class as OSD-54, LA08)', conf='high')
C('LA16', 'CANNOT DETERMINE', 'n/a', '8 libraries', 'unknown: one BioSample says pooled male and female; per-library sex comes from the ENA library names', 'unknown', 'no', 'no', conf='low', note='Would settle it: the paper\'s methods or the authors, whether male and female pups were pooled within each library.')
C('LA17', 'NOT CONFIRMED', '', '12', 'none', 'the archive description is template text (proton, 4 h, 0.1 Gy); titles agree with NASA', 'no', 'no', reason='archive record wrong (copied template text)', conf='high')
C('LA18', 'KNOWN (re-found, not counted)', 'as earlier', '18 of 18 arrays', 'see third_batch T01', "NASA's assay table", 'yes (T01)', 'third_batch T01 / fourth_batch A01', conf='n/a')
C('LA19', 'KNOWN (re-found, not counted)', 'as earlier', '6 of 18', 'see second_batch N04', 'NASA labels (MHU-2 flight groups exchanged)', 'no', 'second_batch N04, fourth_batch R05', conf='n/a', note='One of the three errors planted unmarked in the runs\' batches (section i).')
C('LA20', 'CONFIRMED IN PART', 2, 'strain: 5 of 17 ground controls (the MG6 item, 1 of 17, is N01)', 'strain C57BL/6J for the five ground-control mice (NASA: C57BL/6NCrl; archive and paper: C57BL/6J)', "NASA's sample table", 'no (no strain factor)', 'strain part new; MG6 part is N01 (second_batch, OSD-532)', conf='medium', note='MG6 item is the second of the three planted known errors (section i).')
C('LA21', 'KNOWN (re-found, not counted)', 'as earlier', '11 of 40', 'see fourth_batch A06', "NASA's run sheet and assay table", 'yes (A06)', 'fourth_batch A06', conf='n/a')
C('LA22', 'KNOWN (re-found, not counted)', 'as earlier', '13 of 23 (6 cross the microglia factor)', 'see fourth_batch A07', "NASA's run sheet and assay table", 'yes (A07)', 'fourth_batch A07', conf='n/a')
C('LA23', 'CONFIRMED IN PART', 3, 'strain 3 of 9 ground-control spleens', 'C57BL/6J for the three ground controls (same mission as OSD-532)', "NASA's sample table (probably from the '6CR' name)", 'no', 'pattern of the extract-name reversal is A08; the strain item is new', conf='low to medium')
C('LA24', 'CONFIRMED IN PART', 3, '3 of 6', "factor wording 'medium conditioned by Fe-56-irradiated cells' for the treated samples (NASA: Fe-56 ion radiation); the 2.5 Gy belongs to the donor cells", "NASA's factor wording (the study description is right)", 'no', 'no', conf='high')
C('LA25', 'CANNOT DETERMINE', 'n/a (3 if in part)', '7 of 50', 'unknown: 80 h in seven GEO titles is absent from NASA factors', 'unknown', 'no', 'no', conf='low', note='Would settle it: the depositors\' sample sheet.')
C('LA26', 'NOT CONFIRMED', '', '8', 'none: CRV1/2 are the depositors\' library names of the vehicles named CRV5/6 in BioSample (a note would help)', 'nobody', 'no', 'no', reason='convention: two naming schemes map one to one', conf='high')
C('LA27', 'NOT CONFIRMED', '', '3', 'none', 'the archive (older taxon name: genomosp. 3 is the older name of A. tomkonis)', 'no', 'no', reason='archive record out of date (taxonomy revised)', conf='high')
C('LA28', 'CONFIRMED IN PART', 2, '(b) 5 of 41 rows (GSM2684094-98, control DNA mixtures); (a) 18 irradiated labels', "(b) the 5 standard-curve rows are not zebrafish embryos and do not belong in the non-irradiated group; (a) the irradiated label belongs to the parental generation (F0)", "(b) the archive record, copied by NASA; (a) NASA's wording", NO, 'no', conf='high')
C('LA29', 'NOT CONFIRMED', '', '18 (1)', 'none', 'the archive (title letter typo; library numbers show NASA right)', 'no', 'no', reason='archive record wrong (typo)', conf='high')
C('LA30', 'CONFIRMED IN PART', 3, '16 (8 + 6)', 'High and Low 5mC is the depositors\' grouping of flight animals by a measured outcome; NASA does not record it; ground-control library names agree 6 of 6', 'omission, not a wrong value', 'no', 'no', conf='medium')
C('LA31', 'NOT CONFIRMED', '', '8 (2)', 'none: GSM424832/33 are legitimately in GSE22684 ("Two RWV samples also examined"); the real conflict is LA02', 'nobody', 'no', 'no', reason='by design', conf='high')
C('LA32', 'CONFIRMED IN PART', 3, '5 (2)', 'comment text of the clinorotation row GSM889561: Clino Rotation; hypergravity level (3G in NASA, 10G in a GEO field) cannot be determined', "(1) the archive contradicts itself; (2) NASA's comment cell", 'no', 'no', conf='medium')
C('LA33', 'NOT CONFIRMED', '', '23 (10)', 'none', 'the archive source text is generic; sample tags agree with NASA 23 of 23', 'no', 'no', reason='archive record wrong (generic copied text)', conf='high')
C('LA34', 'NOT CONFIRMED', '', '8', 'none: NASA\'s 9 weeks is the paper\'s age', 'the archive (6-8 weeks)', 'no', 'no', reason='archive record wrong', conf='high')
C('LA35', 'CONFIRMED', 2, 'A584_post GSM4716101 (1 row, tier 2); C600 GSM4716215 stage cell (1 of 230, tier 3)', 'GSM4716101: Age 40-60 year, Middle Adult (same subject as A584); GSM4716215: developmental stage Young Adult (its Factor says 18-39)', "C600: NASA's characteristic cell; A584_post: the depositor's new series, copied by NASA", NO, 'no', conf='medium')
C('LA36', 'NOT CONFIRMED', '', '6', 'none', 'the archive description is template text', 'no', 'no', reason='archive record wrong (copied template text)', conf='high')
C('LA37', 'NOT CONFIRMED', '', '13 (3)', 'none', 'the archive source text copied from the osteogenic group', 'no', 'no', reason='archive record wrong (typo or copied text)', conf='high')
C('LA39', 'CONFIRMED IN PART', 2, '3 of 12 flagged (6 by the same logic)', "the factor describes where the injected bacteria were grown, not the flies: a value such as 'bacteria grown in space'", "NASA's use of the standard Spaceflight factor for a design where only the pathogen flew", NO, 'no', conf='medium')
C('LA40', 'CANNOT DETERMINE', 'n/a', '6', 'unknown: 10 weeks (NASA) against 11 weeks (GEO); possibly different reference points', 'unknown', 'no', 'no', conf='low', note='Would settle it: the depositors\' methods; no paper is linked.')
C('LA41', 'NOT CONFIRMED', '', '44 (22)', 'none: day 64 of a 70-day bed rest is the biopsy day', 'nobody', 'no', 'no', reason='convention: biopsy day against rest length', conf='high')
C('LA42', 'CONFIRMED IN PART', 3, '3 of 96', "baseline hatchlings (GSM7892959-61): Treatment 'None / baseline', Symbiosis aposymbiotic or not applicable", "NASA's ISA (a time-zero convention applied to the baseline)", NO, 'no', conf='medium')
C('LA43', 'CANNOT DETERMINE', 'n/a (1 if the animal is a sham)', '1 of 76 (GSM9055395, F16)', 'unknown: sham animal, or gamma animal with a mistyped dose (GEO: gamma, 0 cGy)', 'unknown', 'yes if F16 is a sham (gamma against sham contrast in this stratum)', 'no', conf='low', note='Would settle it: the depositors\' animal records.')
C('LA44', 'CANNOT DETERMINE', 'n/a', '8 of 20', 'unknown: NASA 1 / 4 / 15 minute against file names instant / 1 min / 15 min', 'unknown', 'no', 'no', conf='low', note='Would settle it: the depositors (no paper in the record). The order of times is the same either way.')
C('LA45', 'CONFIRMED', 2, '2 of 23 (GSM8954641, GSM8954642)', "Altered Gravity '1G by centrifugation' (the in-flight 1 g reference), not '1G by random positioning machine'", "NASA's sample table", NO, 'no', conf='medium', note='The gravity level (1 g) is right; the device named is wrong, so tier 2.')
C('LA46', 'CONFIRMED', 2, '20 of 50 (10 DBP + 10 BN, both cell lines)', 'dose 1 gray for direct irradiated groups, 0 gray for bystander and controls (NASA has the doses assigned by micronucleus class)', "NASA's parameter columns", 'no (the group table is built on the correct factor columns)', 'no', conf='medium to high')
# ---------------- verification B (readers R3, R4) ----------------
C('LB01', 'CONFIRMED', 1, '4 of 8 runs (2 of 4 samples: controlMe and microgHm)', 'controlMe: SRR1781975, SRR1781976; microgHm: SRR1781973, SRR1781974 (NASA lists them the other way round; ENA, GEO and BioSample agree)', "NASA's assay table (run to sample)", NO + ' (16 raw FASTQ files only)', 'class of T01, A05 to A07 (runs attached to the wrong sample); new study', conf='high (three archive records agree; reads not read)')
C('LB02', 'CONFIRMED', 1, '3 of 91 (Time factor): SRR8985925, SRR8985945, SRR8985898 (subjects 5, 6, 7); free-text rows are LX01', "Factor Value[Time] 'during flight' for the three (NASA: pre-flight; their own Source Name is R-14 and their own timepoint text '14 days before return'; archive: collected on the ISS)", "NASA's Time factor", NO + ' (counts and taxonomy tables only)', 'no (class: N01, a factor value in the wrong level)', conf='high', note='Tier 1 by the OSD-532 precedent; a stricter reading would give 2 because no NASA contrast depends on it (first check said so).')
C('LB05', 'CONFIRMED', 1, '1 of 72: GSM526647', "Factor Value[Radiation Distance] 'bystander (inner dish)' (NASA: directly irradiated (outer dish))", "NASA's sample table", 'yes: SampleTable puts it in the direct 4 h group (5 against 4) and bystander 4 h has 3 (checked: 66 of 306 contrasts involve those two groups)', 'no', conf='high on the label (three GEO fields and the series numbering); the p53 tests lean the same way',
  note='First check: confidence medium (its two tests: one favours bystander, one borderline). Second check: high (15-gene p53 score, 0 of 12 errors at 4 h). See section vii item 4.')
C('LB06', 'CONFIRMED', 3, '21 of 72 (the run counted 20)', 'the comment text on rows whose time is 1 to 24 h: replace by the row\'s own time (NASA: "0.5 hr")', "NASA's copied comment text", 'no', 'no', conf='high')
C('LB07', 'CONFIRMED', 1, '27 of 30 (15 of them carry a genome of another species)', 'for each strain the BioSample, run and assembly whose archive strain equals the name (30-row table: verification_B/checks/lb_350_correction_table.csv; 3 unchanged: F3-1F3-F, IF2SW-F5, IIF7SW-F2)', "NASA's sample-name-to-accession assignment (attached by position after sorting, probably)", NO + ' (genome sequencing, no processed table)', 'class of A09 (OSD-391, isolates) and T11; new study', conf='high',
  note='Organisms are fungi (Aspergillus, Penicillium), not bacteria. Paper Table 1 agrees with the archive for 30 of 30. ENA lists 32 runs, NASA 30: LX06.')
C('LB08', 'CANNOT DETERMINE', '1 if the titles are right', '6 of 6 (GSM8596801-806)', 'unknown: GEO titles say 801-803 Space and 804-806 Ground; GEO characteristics (and NASA) say the opposite', 'the archive contradicts itself; NASA follows the characteristics', 'yes if the titles are right (GLDS-730 SampleTable and every contrast reversed)', 'no', conf='low',
  note='Depositor counts table columns, run order and the paper\'s Fgf21 sentence follow the titles (one laboratory chain); would settle it: the laboratory\'s or JAXA\'s tube manifest, or the paper\'s Table S1.')
C('LB09', 'NOT CONFIRMED', '', '6 of 6', 'none: the transgene line was bred into a DBA/2 background; both labels are true', 'nobody', 'no', 'no', reason='by design (both descriptions true)', conf='high')
C('LB10', 'CONFIRMED', 1, '1 of 16: s-microg_1h_laminin', "Factor Value[Coating] 'Laminin coated' (NASA: Non-coated)", "NASA's sample table", 'yes: the 1 h RPM non-coated group pools it; 8 of 20 ground contrasts use that group (checked); no 1 h laminin group exists', 'no', conf='high')
C('LB11', 'CONFIRMED', 2, '17 of 65', "Spaceflight 'Ground Control' or 'Not Applicable' for the Kourou clean-room samples and the laboratory negative controls (NASA: Space Flight; the study has only that level)", "NASA's single-level factor", NO, 'no', conf='medium to high')
C('LB12', 'CONFIRMED', 2, '1 of 25: GSM8897234', "Euthanasia Location 'On Earth' (NASA: On ISS) for the vivarium control", "NASA's value", NO, 'no (cf. N53 where NASA groups were built on the factor; not so here)', conf='high',
  note='Tier 2 because the study\'s comparison factor (Spaceflight) is right for this sample and NASA built no group on Euthanasia Location.')
C('LB13', 'CONFIRMED', 2, '86 of 96 (NASA); 18 of 96 (archive)', 'the date given per sample in Table 1 of the paper (verification_B/checks/lb_794_dates.csv, column paper_table1_date)', "NASA (one date, 06-Feb-2017, for all 96); the archive is also wrong for 18", NO, 'no (class: N35, N38 dates, tier 2)', conf='high')
for i, rs in {'LB14': 'archive record wrong (typo: 20 Gy for 2 Gy)', 'LB15': 'archive record wrong (descriptions do not follow the groups)', 'LB16': 'archive record wrong (copied template text)', 'LB03': 'archive record wrong (copied template text: strain)', 'LB04': 'archive record wrong (value copied from the flight group)'}.items():
    C(i, 'NOT CONFIRMED', '', vb[i]['rows_affected'], 'none', vb[i]['who_is_wrong'] or 'the archive; NASA is right', 'no', 'no', reason=rs, conf='high')
C('LB17', 'CANNOT DETERMINE', '1 if NASA is wrong', '1 of 40 (GSM1848867)', 'unknown: rapamycin or placebo (archive title says rapamycin; source name and protocol field say placebo)', 'unknown', 'no processed table checked', 'no', conf='low', note='A weak signature test (59% leave-one-out) leans placebo. Would settle it: the depositors\' sample sheet or the supplement of the Oncotarget 2015 paper.')
C('LB18', 'NOT CONFIRMED', '', '24 of 134 irradiated rows', 'none: the paper says gamma rays', 'the archive (loose label)', 'no', 'no', reason='archive record wrong (loose label)', conf='high')
C('LB19', 'NOT CONFIRMED', '', '14 of 24', 'none for the factor (paper: Cs-137 gamma); side item LX08', 'the deposit (series title and dose field)', 'no', 'no', reason='archive record wrong', conf='high')
C('LB20', 'KNOWN (re-found, not counted)', 'as earlier', '3 of 8', 'see fourth_batch A03', "NASA's assay table", 'yes (A03)', 'fourth_batch A03', conf='n/a')
C('LB21', 'KNOWN (re-found, not counted)', 'as earlier', '2 of 248', 'see fourth_batch A04', "NASA's run sheet and assay table", 'yes (A04)', 'fourth_batch A04', conf='n/a')
C('LB22', 'CONFIRMED', 2, '2 of 248: GSM3537826, GSM3537827', "Ionizing Radiation 'sham-irradiated' (NASA: Cesium-137 gamma radiation, 0 gray) like the other eight day-7 controls", "NASA's factor value", 'yes: a 2-sample group appears in NASA\'s SampleTable and in 20+ contrasts, and the day-7 control has 8 samples instead of 10', 'no (distinct from A04, same study)', conf='high',
  note='Tier 2: the same biology is split into two groups; no sample is in a different condition.')
C('LB23', 'NOT CONFIRMED', '', '2 of 8', 'none (study has the known finding A03)', 'the archive characteristics field', 'no', 'no', reason='archive record wrong (characteristics field)', conf='high')
C('LB24', 'CONFIRMED IN PART', 2, '6 of 12 certain (IIF5SW-P1 to P5, IIFCSG-B1); 2 of 12 undetermined (IF2SW-F3, FJII-L5-SW-P2)', '2015-05-15 for the six (NASA: 15-Mar-15), after confirming with the submitters', 'NASA for the six (certain); undetermined for the other two', NO, 'no (class: N38 dates)', conf='medium')
C('LB25', 'CONFIRMED', 2, '3 of 19: IIF5SW-B1, B2, B5', '2015-05-15 (NASA: 15-Mar-2015; the archive says 2015-03-04, also wrong)', 'both NASA and the archive (3 rows each)', NO, 'no (class: N38 dates)', conf='medium')
C('LB26', 'CONFIRMED', 2, '36 of 36', 'Strain C57BL/6J (NIA rodent colony at Charles River) (NASA: C57BL/6NCrl)', "NASA's value, probably inferred from 'Charles River'", NO, 'no', conf='medium to high')
C('LB27', 'CONFIRMED', 1, '4 of 12 (the four "statocyst1 to 4 control 2015" samples)', "Starvation group: Food Deprivation Yes, Water Deprivation Yes, Animal Housing crowded; Spaceflight level not 'Naive' (NASA: Naive, no deprivation)", "NASA's factor values for four samples", NO + ' (raw RNA-seq only)', 'no', conf='medium to high (ENA alias, BioSample title and the paper agree)',
  note='Tier 1 on the reading of this consolidation (section vii item 3): four of 12 samples in the wrong level of the study\'s main design factor, and NASA\'s own protocol text defines the groups. First check 2. Single check.')
C('LB28', 'CONFIRMED', 3, '2 of 12', 'exchange the two flight-snail sample names (or the two runs)', 'NASA probably; which side is undetermined', 'no', 'no', conf='medium')
C('LB29', 'CONFIRMED', 3, '1 of 30', 'Source Name K18 (NASA: K28)', "NASA's source name (typo)", 'no', 'no', conf='high')
C('LB30', 'CONFIRMED', 3, '1 of 18: GSM4066601', 'comment tag [FB6] (NASA: [FB3])', "NASA's copied comment (typo)", 'no', 'no', conf='high')
C('LB31', 'CONFIRMED IN PART', 3, '1 of 170: GSM370267 channel 2', "Soleus pool (probably; NASA: Vastus Lateralis)", "NASA's tissue factor of the reference channel (probably)", 'no', 'no', conf='low')
C('LB32', 'CONFIRMED IN PART', 3, '3 of 6 rows\' trimmed/filtered file names (OSD-26)', 'each row\'s own SRR file names', "NASA's assay table (copy-down)", 'no', 'class of report C13 in this study; the reader\'s reading (an ISS bag run in a hardware sample) is not confirmed', conf='medium')
for i, rs in {'LB33': 'archive record wrong (source-name text)', 'LB34': 'archive record wrong (typo in characteristics)', 'LB35': 'archive record wrong (description text)', 'LB38': 'archive record wrong (attribute)', 'LB39': 'archive record wrong (source-name counting)'}.items():
    C(i, 'NOT CONFIRMED', '', vb[i]['rows_affected'], 'none', vb[i]['who_is_wrong'] or 'the archive; NASA is right', 'no', 'no', reason=rs, conf='high')
C('LB36', 'NOT CONFIRMED', '', '2 of 10', 'none', 'nobody (archive wording)', 'no', 'no', reason='by design (hardware location wording)', conf='high')
C('LB37', 'CANNOT DETERMINE', 3, '6 of 48', 'unknown: cell line 01582 (NASA, title) or 10582 (archive characteristics)', 'the archive contradicts itself; NASA follows the title', 'no', 'no', conf='low', note='Would settle it: the cell-bank record.')
C('LB40', 'NOT CONFIRMED', '', '1 of 88', 'none', 'the deposit (BioSample SAMN10360407)', 'no', 'no', reason='archive record wrong (one record with a plant as organism)', conf='high')
C('LB41', 'NOT CONFIRMED', '', '5 of 51', 'none', 'nobody (outdated name at NASA, taxonomy revised)', 'no', 'no', reason='archive record out of date or revised (taxonomy)', conf='medium')
# ---------------- verification P (reader RP, plants) ----------------
C('LP01', 'CONFIRMED', 1, '18 of 18 rows', "Factor Value[Treatment] 'Dry' on the 9 _noCAAT_ rows and 'CAAT' on the 9 _CAAT_ rows (exchange the two values on every row); organism is Eruca sativa (NASA field: Eruca vesicaria)", "NASA's metadata (factor column only); NASA's own sample, source and file names and the archive agree", NO + ' (36 raw read files only)', 'no (class: N01, factor value in the wrong level)', conf='high')
C('LP02', 'CONFIRMED', 1, '4 of 8 rows (all channel-2 samples)', 'GSM1410577 channel 2 and GSM1410579 channel 2: Upper flanks; GSM1410578 channel 2 and GSM1410580 channel 2: Lower flanks (Tissue segment and Source Name)', "NASA's metadata (channel-2 rows copied from channel 1)", NO + ' (raw two-colour files only)', 'no (class: N01)', conf='high')
C('LP03', 'KNOWN (re-found, not counted)', 'as reported', '4 of 48', 'report C7: organism part Plant Roots for GSM3330770-773', "NASA's metadata", NO, 'report C7', conf='n/a', note='Third of the three planted known errors (section i).')
C('LP04', 'CONFIRMED IN PART', 3, '4 of 44 (GSM4486051, 055, 069, 072)', 'optional comment that the depositor did not use these four; they are ordinary replicates', 'nobody strictly (the depositor\'s note was not carried)', 'yes (4 groups hold 5 not 4; no different from any replicate)', 'no (cf. TP02, where the unused plants are a different case)', conf='high')
C('LP05', 'CONFIRMED', 3, '4 of 44: GSM4486057-060', 'growth environment ISS-US Laboratory, radiation source outer space (NASA: ground value)', "NASA's metadata", 'no', 'no', conf='high')
C('LP06', 'CONFIRMED', 3, '2 of 44: GSM4486043, GSM4486044', 'exchange the aligned-data and RSEM file-name cells between the two rows', "NASA's assay table (same group)", 'no', 'no', conf='high')
C('LP07', 'CONFIRMED', 2, '1 of 90 image rows (..._GSM2493794_Day13)', 'its own image2.jpg, as NASA\'s curation sheet has it', "NASA's image assay table", 'no (image table not used by RNA-seq processing)', 'no', conf='high')
C('LP08', 'NOT CONFIRMED', '', '72 of 90', 'none', 'nobody (imaging days of one plate share its GSM)', 'no', 'no', reason='by design (one plate photographed over time, RNA taken at the end)', conf='high')
C('LP09', 'NOT CONFIRMED', '', '36 of 90', 'none: 13 days agrees with the camera dates', 'nobody shown (the paper counts 11)', 'no', 'no', reason='convention: how age is counted (13 against 11 days)', conf='medium')
C('LP10', 'KNOWN (re-found, not counted)', 'as reported', '12 of 12', 'report C8', "NASA's metadata", 'no', 'report C8', conf='n/a')
C('LP11', 'CONFIRMED', 3, '47 of 48', "Parameter Value[Raw Counts Data]: each row's own genes.results and isoforms.results", "NASA's assay table (file names filled down)", 'no (count columns are distinct)', 'no', conf='high')
C('LP12', 'KNOWN (re-found, not counted)', 'as earlier', '8 of 9', 'see fourth_batch A18', "NASA's assay table", 'no', 'fourth_batch A18', conf='n/a')
C('LP13', 'CONFIRMED', 3, '8 of 32: GSM2516743-746 and 751-754', 'growth environment ISSES (NASA: ISS-Columbus)', "NASA's metadata", 'no', 'no', conf='high')
C('LP14', 'CONFIRMED', 3, '2 of 16: SRS13753918-919', 'growth environment ISSES', "NASA's metadata", NO, 'no', conf='high')
C('LP15', 'CONFIRMED', 2, '1 of 16: SRS13753913', "Factor Value[Genotype] 'Wild Type' (NASA: Col-0, which splits the group)", "NASA's metadata", NO, 'no', conf='high')
C('LP16', 'CONFIRMED', 2, '2 of 5: GSM3426326, 327', 'genotype text: Mutant #4 / #5, from the M1 generation of BNL plants (NASA describes balloon (ANT, M0) plants)', "NASA's genotype text", NO, 'no', conf='high')
C('LP17', 'CONFIRMED IN PART', 1, '15 samples in one group of NASA\'s SampleTable (12 of them are not the time course\'s own); 4 root contrasts', "give GSM6604865-76 (KFT A-D) their own factor level and regenerate the root contrasts with Treatment 1 = GSM6604838-840 only", "NASA's metadata design (no factor separates the two sets), carried into NASA's processing", 'yes: root group Treatment 1 and its contrasts against Treatments 2 to 5 (DE gene counts 991, 1988, 2823, 729 at adjusted p below 0.05, reproduced)', 'class of TP01 (OSD-38: control group that pools a separate test)', conf='medium-high (first check); high on membership, medium on cause (second check)',
  note='In part, per the first check: no factor value is wrong in meaning ("Treatment 1" describes either set). The second check confirmed the pooling and its effect. Both agree on every fact (section vii item 7).')
C('LP18', 'NOT CONFIRMED', '', '1 of 45', 'none for the factor (see LX02 for the comment cell)', 'the archive (GEO source name says Q3; NASA\'s factor, title, description and time say Q4)', 'no', 'no', reason='archive record wrong (typo)', conf='high')
C('LP19', 'KNOWN (re-found, not counted)', 'as earlier', '6 / 8 / 10 of 18', 'see third_batch TP11', "NASA's metadata", 'no', 'third_batch TP11', conf='n/a')
C('LP20', 'CONFIRMED', 3, '9 of 18', 'Parameter Value[Environment]: a ground value on the 9 Ground Control rows (NASA: ISS)', "NASA's metadata", 'no', 'no (not part of TP11)', conf='high')
C('LP21', 'KNOWN (re-found, not counted)', 'as earlier', '6 of 16', 'see third_batch TP10', "NASA's metadata", 'no', 'third_batch TP10', conf='n/a')
C('LP22', 'KNOWN (re-found, not counted)', 'as reported', '12 of 24', 'report A1', 'the original deposit, copied by NASA', 'as reported', 'report A1; third_batch TP09', conf='n/a')
C('LP23', 'KNOWN (re-found, not counted)', 'as earlier', '4 of 20', 'see third_batch TP02', "NASA's processing / deposit note not carried", 'yes (TP02)', 'third_batch TP02', conf='n/a')
C('LP24', 'CONFIRMED', 2, '16 of 20', "Age at sample harvest 20 day (NASA: 21 day on 16 rows; the paper says harvest on day 20)", 'the original deposit (GEO characteristic) copied by NASA', 'no (age is not a factor)', 'no (new item in a study with TP02)', conf='high')
C('LP25', 'KNOWN (re-found, not counted)', 'as earlier', '24 of 48', 'see third_batch TP03', "NASA's metadata", 'yes (TP03)', 'third_batch TP03', conf='n/a')
C('LP26', 'CONFIRMED', 3, '1 of 48: GSM3072338', 'irradiation source and energy Not Applicable', "NASA's metadata", 'no', 'earlier lead X7-NEW-2 (unverified, now confirmed)', conf='high')
C('LP27', 'KNOWN (re-found, not counted)', 'as reported', '3 of 21', 'report C10', "NASA's metadata", 'no', 'report C10', conf='n/a')
C('LP28', 'NOT CONFIRMED', '', '24 of 24', 'none', 'nobody (biological replicate pairing kept in NASA\'s comment columns)', 'no', 'no', reason='by design (dye-swap pairing recorded in comments)', conf='high')
C('LP29', 'NOT CONFIRMED', '', '1 of 33', 'none: depositors\' file names (A, B, C) support NASA\'s replicate number', 'the GEO description', 'no', 'no', reason='archive record wrong (description text)', conf='high')
C('LP30', 'NOT CONFIRMED', '', '1 of 9', 'none', 'the GEO description', 'no', 'no', reason='archive record wrong (description text)', conf='high')
C('LP31', 'NOT CONFIRMED', '', '3 of 18', 'none: replicate numbering conflict inside the archive; group unaffected', 'the archive contradicts itself', 'no', 'no', reason='convention: replicate numbering', conf='medium')
C('LP32', 'NOT CONFIRMED', '', '18 of 18', 'none', 'nobody (one BioSample per treatment is the depositors\' design)', 'no', 'no', reason='by design', conf='high')
C('LP33', 'NOT CONFIRMED', '', '8 of 44', 'none: NASA\'s Age factor already separates the controls', 'nobody (missing descriptive value)', 'no', 'no', reason='convention: missing clock times', conf='high')
C('LP34', 'NOT CONFIRMED', '', '4 of 36', 'none', 'nobody', 'no', 'no', reason='convention: blank time for t0 mocks', conf='high')
C('LP35', 'NOT CONFIRMED', '', '88 rows (OSD-8, 45, 144)', 'none', 'nobody (two-colour arrays)', 'no', 'known: fourth_batch R11 for OSD-8', reason='by design: two-colour arrays', conf='high')
C('LP36', 'CONFIRMED', 3, '88 of 89 image rows', "Date Photo Taken from each photograph's camera date (NASA has a rising series 2014-05-07 to 2014-08-04)", "NASA's image assay table", 'no', 'no (new, not a run flag)', conf='high', note='Camera dates read directly for 2 of 206 photographs; the rest rest on NASA\'s curation sheet.')
# ---------------- items raised by the second checks (single check; facts re-read in NASA's copy where stated) ----------------
X = [
 ('LX01', 'OSD-280', 'Two samples (SRR8985910, SRR8985976, source R+18) carry the free-text timepoint "180 days after return"', 'F2', 'CONFIRMED (single check)', 3, '2 of 91', "Parameter Value[Sample Collection Timepoint] '18 days after return'", "NASA's text cell", 'no', 'no', 'high', 'Re-read in NASA\'s copy: l2_reconcile.out (Source Name R+18, Time post-flight, text 180 days after return).'),
 ('LX02', 'OSD-565', 'Comment[Other Sample Source Name] of GSM6604853 reads "Leaves, Q3" while its Source Name, title, description and factor say Q4', 'G3', 'CONFIRMED (single check)', 3, '1 of 45', "Comment 'Leaves, Q4'", "the archive's source-name typo, copied by NASA", 'no', 'no', 'high', 'Re-read in NASA\'s copy: l2_reconcile.out. The first check (LP18) saw the same GEO typo and rejected only the claim that NASA\'s factor was wrong.'),
 ('LX03', 'OSD-565', 'NASA protocol text says all libraries ran on one NovaSeq S4 lane; the first reads of the root runs come from three flow cells', 'G3', 'UNVERIFIED (single check, first read of each file only)', 3, 'root runs (30 files examined)', 'protocol wording to match the sequencing record', 'the paper\'s protocol text copied by NASA', 'no', 'no', 'medium', 'Not re-read by me (needs ENA read headers).'),
 ('LX04', 'OSD-280', 'BioSample SAMN11515342 (in-flight FD90) has Houston coordinates, not the ISS', 'F2', 'NOT AN ERROR OF NASA (archive contradicts itself)', '', '1 of 91', 'none for NASA (NASA says during flight, as the archive\'s collection point and flight_time_ref)', 'the archive', 'no', 'no', 'medium', ''),
 ('LX05', 'OSD-936', 'Sample 1g_2 is in the run sheet but not in the normalised counts or DE tables (rRNA contamination 81.7%)', 'F4', 'UNVERIFIED (not examined further)', '', '1 of 16', 'unknown (a quality-control exclusion is the likely innocent reading)', 'unknown', 'unknown', 'no', 'low', 'Would settle it: NASA\'s processing log for the study.'),
 ('LX06', 'OSD-350', 'ENA lists 32 runs for the two projects, NASA 30 (SRR12825363 and SRR12825367 are not in NASA\'s table); the paper says 30 strains', 'F3', 'UNVERIFIED (not resolved)', '', '2 runs', 'unknown', 'unknown', 'no', 'no', 'low', 'Confirmed from NASA\'s side: neither SRR is in the 30 (l2_reconcile.out). Not resolved from the archive side.'),
 ('LX07', 'OSD-301', 'Archive-only remarks: SRA library names of three Earth dry-seed runs are numbered rep2-rep4 against titles replicate 1-3; the paper says single-end, the runs are paired-end; the paper excluded "Space - dry seed replicate 2" as an outlier (SRR12079435)', 'G1', 'NOT AN ERROR OF NASA (archive remarks, no NASA action)', '', 'archive', 'none', 'the archive', 'no', 'no', 'medium', 'A user of the raw data may want to know of the outlier exclusion.'),
 ('LX08', 'OSD-304', "NASA's study title says 'X rays'; the factor, NASA's publication title and the paper say gamma rays (Cs-137)", 'LB19 first check side finding', 'CONFIRMED (single check)', 3, 'study title', "'Global gene expression in response to gamma rays in mice deficient in Parp1'", 'the deposit (series title), copied by NASA', 'no', 'no', 'high', 'Title re-read in tables/OSD-304.txt: "Global gene expression in response to X rays in mice deficient in Parp1".'),
]
for x in X:
    D[x[0]] = dict(final=x[4], tier=str(x[5]), rows=x[6], correct=x[7], who=x[8], proc=x[9], inst=x[10], reason='', conf=x[11], note=x[12], stmt=x[2], study=x[1], second=x[3])

HEAD = ['id', 'studies', 'statement', 'reader', 'first_verdict', 'first_verifier_tier', 'second_id', 'second_verdict', 'final_verdict', 'tier', 'n_samples_or_rows', 'correct_value', 'who_is_wrong',
        'nasa_processed_result_built_on_it', 'instance_of_earlier_finding', 'reason_if_not_confirmed', 'confidence', 'note', 'evidence_files']
out = []
def ev(i):
    base = {'A': 'verification_A/claims/', 'B': 'verification_B/claims/', 'P': 'verification_P/claims/'}[i[1]] + i + '.md'
    s = SEC.get(i)
    if s: base += '; ../label_second_x%s/claims/%s.md' % ('10' if s[0].startswith('G') else '9', s[0])
    return base
for src, reg, ver in (('A', ra, va), ('B', rb, vb), ('P', rp, vp)):
    for i, v in ver.items():
        d = D[i]
        reg_stmt = reg[i].get('flag_as_given') or reg[i].get('flag_as_the_reader_gave_it') or reg[i].get('claim_as_given') or ''
        stmt = d['stmt'] or (v.get('one_line') if src == 'B' else reg_stmt)
        if src == 'A' and not d['stmt']: stmt = reg_stmt
        if src == 'P' and not d['stmt']: stmt = reg_stmt
        reader = reg[i].get('reader', 'RP')
        sid, sv = SEC.get(i, ('', ''))
        first_tier = v['tier']
        out.append([i, v['study'], stmt[:420], reader, norm(v['verdict']), first_tier, sid, sv, d['final'], d['tier'], d['rows'], d['correct'], d['who'], d['proc'], d['inst'], d['reason'], d['conf'], d['note'], ev(i)])
for x in X:
    d = D[x[0]]
    out.append([x[0], x[1], x[2], 'second check', 'not raised by the first check' if x[0] != 'LX08' else 'noted as side finding (LB19)', '', x[3], 'raised by the second check', d['final'], d['tier'], d['rows'], d['correct'], d['who'], d['proc'], d['inst'], '', d['conf'], d['note'],
                '../label-second-check-x10/claims/G3.md' if x[3] == 'G3' else ('../label-second-check-x9/claims/%s.md' % x[3] if x[3].startswith('F') else '../label-second-check-x10/claims/G1.md' if x[3] == 'G1' else 'verification_B/claims/LB19.md')])
with open(V + 'consolidated.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(HEAD); w.writerows(out)
print('rows written', len(out))
missing = [i for src in (va, vb, vp) for i in src if i not in D]
print('missing D entries:', missing)
