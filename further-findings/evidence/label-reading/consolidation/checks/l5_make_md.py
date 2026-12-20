# Writes label-reading/CONSOLIDATED.md from consolidated.csv, the runs' answer files and the text below.
import csv, collections, re
V = 'label-reading/'
rows = list(csv.DictReader(open(V + 'consolidated.csv', newline='', encoding='utf-8')))
R = {r['id']: r for r in rows}
claims = [r for r in rows if r['id'][:2] in ('LA', 'LB', 'LP')]
def cell(s): return str(s if s is not None else '').replace('|', '/').replace('\n', ' ').strip()
def row_md(cols): return '| ' + ' | '.join(cell(c) for c in cols) + ' |'
def stats(path):
    return list(csv.DictReader(open(V + path, newline='', encoding='utf-8')))
rd = {}
for k in ('R1', 'R2', 'R3', 'R4', 'RP'):
    a = stats(f'answers/{k}.csv'); s = stats(f'answers/{k}_studies.csv')
    rd[k] = dict(studies=len(s), rows=sum(int(x['rows_read'] or 0) for x in s), flagged=sum(1 for x in s if x['verdict'] == 'findings'), flags=len(a), conf=collections.Counter(x['confidence'] for x in a))
tot = lambda f: sum(rd[k][f] for k in rd)
def vt(series):
    c = collections.Counter()
    for r in claims:
        if r['id'].startswith(series):
            c[r['final_verdict']] += 1
    return c
tab = collections.Counter((r['final_verdict'], r['tier'] if r['tier'] in ('1', '2', '3') else 'n/a') for r in claims)
def n(v, t): return tab.get((v, t), 0)
L = []
A = L.append
A('# Consolidated verification of the label-reading pass (claims LA01-LA46, LB01-LB41, LP01-LP36, second checks F1-F8 and G1-G3)')
A('')
A("Compiled 19 December 2026 from: the reading pass itself (`README.md`, `answers/` for runs R1 to R4 and RP, `positive_controls_hidden_from_readers.csv`), the three verification folders (`verification_A/` claims LA01-LA46 from runs R1 and R2, `verification_B/` claims LB01-LB41 from R3 and R4, `verification_P/` claims LP01-LP36 from the plant run RP) and two blind second checks (`../label-second-check-x9/`, claims F1-F8, and `../label-second-check-x10/`, claims G1-G3). The second checks did not see the first checks' work. Standard and verdict words: `how-it-was-tested/PROTOCOL.md`. Form follows `../fourth-batch/CONSOLIDATED.md`. Table of every claim: `consolidated.csv` (this folder). Row lists and corrected values quoted below are in `consolidation/row_tables.md`. Paths are relative to `label-reading/` unless they start with `../`. The work was done with Argus (argus.obvix.io), an AI-assisted research tool, under the written protocol. The scripts and outputs of this document are in `consolidation/checks/` (`l1_build_csv.py`, `l2_reconcile.py`, `l2b_contrasts.py`, `l3_totals.py`, `l4_row_tables.py`, `l5_make_md.py`, each with its `.out`); they read NASA's local copy of 17 December and the tables the checks saved; no requests were made to outside services.")
A('')
A("Tier: 1 = a sample is in the wrong group or condition, or a processed result is built on a wrong value; 2 = a wrong value a careful user would trip over; 3 = cosmetic or internal inconsistency. It was applied as in the earlier batches. Where a study has no NASA processed table, a factor value that puts a sample in the wrong level of the study's main design factor is still tier 1 (precedent OSD-532, second-batch N01), and the table says in its own column whether any NASA processed result is built on it. A wrong data file inside one group is tier 2 (A09, A10); a wrong value that only splits a group of biologically identical samples is tier 2; dates, accessions, strain and organism text are tier 2 or 3. Where I changed a check's tier, section (vii) item 10 says so and why. Where a claim has a second check, FINAL is CONFIRMED only if the first check and the second check both confirmed it; where it has none, the table says single check.")
A('')
A('## (i) What was read, how the runs were tested, totals')
A('')
A("**What was read.** Runs compared, row by row, NASA's description of each sample (every factor value, characteristic, parameter and comment) with the archive's own record of the same sample (GEO, BioSample, ENA text) wherever NASA lists an archive accession for the sample. 312 studies and 10,208 samples were read: 266 non-plant studies (8,917 samples) in four batches R1 to R4 and 46 plant studies (1,291 samples) by the plant run RP. One run read each study, every row. The runs were given the instructions described in `further-findings/evidence/README.md` (section: The label reading) and the side-by-side tables, not the list of known findings.")
A('')
A('| Reader | Studies read | Samples read | Studies with at least one flag | Flag rows | of which sure / probable / guess |')
A('|---|---|---|---|---|---|')
for k in rd:
    c = rd[k]['conf']
    A(row_md([k, rd[k]['studies'], f"{rd[k]['rows']:,}", rd[k]['flagged'], rd[k]['flags'], f"{c['sure']} / {c['probable']} / {c['guess']}"]))
cs = sum(rd[k]['conf']['sure'] for k in rd); cp = sum(rd[k]['conf']['probable'] for k in rd); cg = sum(rd[k]['conf']['guess'] for k in rd)
A(row_md(['All', tot('studies'), f"{tot('rows'):,}", tot('flagged'), tot('flags'), f'{cs} / {cp} / {cg}']))
A('')
A("The 229 flag rows became 122 claims: LA01-LA46 (45 sheets, LA38 unused; one sheet per flagged study of R1 and R2), LB01-LB41 (89 run rows of R3 and R4 in 35 studies), LP01-LP35 (41 run rows of RP in 25 studies) and LP36, an item the plant first check found on the way. Every claim was tested by a check from NASA's local copy (17 December), the live service (19 December: the ISA files of every study with a new verdict were identical to the local copy, so no claim is ALREADY CORRECTED), the archive records, the papers and, where useful, label-free tests on NASA's processed values. The serious findings had a blind second check: 8 non-plant claims (F1-F8) and 3 plant claims (G1-G3). Eight further items (LX01 to LX08, in `consolidated.csv`) come from the second checks, except LX08, which is a side finding in a first check's sheet.")
A('')
A("**How the runs were tested.** Three known errors were hidden, unmarked, in the runs' batches (`positive_controls_hidden_from_readers.csv`):")
A('')
A('| Known error | Batch | What a run should see | Found? |')
A('|---|---|---|---|')
A("| OSD-289 (second-batch N04) | R1 | the six MHU-2 flight samples have microgravity and 1g labels exchanged against the BioSample titles | Yes: R1 gave a pattern row and six contradiction rows, all `sure` (SAMD00185347 to 352) |")
A("| OSD-532 (second-batch N01) | R2 | one flown animal (MHU1_MG6, GSM6594654) recorded as 1G on Earth, GEO says microgravity | Yes: R2 flagged it `sure`, 1 of 17 (and added a strain difference for 5 ground controls, LA20) |")
A("| OSD-416 | RP | four ground-control root samples (GSM3330770 to 773) labelled leaf; every other field says roots. This is finding C7 of the 18 December report, so it is a known error and not a new one | Yes: RP flagged all four, `sure`, 4 of 48 |")
A('')
A("A fourth, weaker case (OSD-217, report A1) was also in RP's batch; RP flagged 12 of 24 rows, but its reading of the RNA-seq half pointed the wrong way (the reads decide it; LP22). The runs were not told which studies were known cases.")
A('')
A("**Already-confirmed errors re-found unprompted.** 17 studies with an error confirmed in the 18 December report or the second to fourth batches were re-found, each recognised by its check as known: OSD-3 (T01), 29 (A03), 289 (N04), 455 (A04), 825 (A06), 871 (A07), 532 (N01, the MG6 row), 288 (A08, the extract-name pattern), and from the plant run OSD-416 (C7), 44 (C8), 436 (C10), 434 (A18), 147 (TP11), 205 (TP10), 217 (A1), 476 (TP02), 510 (TP03). Counting only the findings of tier 1 or 2 from the second to fourth batches that sit in a study the reading could reach (a table exists): 15 such findings (OSD-3, 29, 289, 455, 476, 510, 532, 825, 871, 217, 205, 147, 426, 720, 391); the runs re-found 12 and did not flag 3: OSD-426 (one library is not mouse RNA: not a label against an archive text), OSD-720 and OSD-391 (the run attached to a sample is another sample's; the archive text for the accession NASA lists agrees with NASA). One run per study read these 15 studies; the miss rate is 3 of 15, from a small number.")
A('')
A("**Totals, the 122 claims, FINAL verdict by tier** (the eight items LX01 to LX08 are counted separately below).")
A('')
A('| FINAL verdict | Tier 1 | Tier 2 | Tier 3 | No tier | Total |')
A('|---|---|---|---|---|---|')
tot_row = collections.Counter()
for v in ('CONFIRMED', 'CONFIRMED IN PART', 'KNOWN (re-found, not counted)', 'NOT CONFIRMED', 'CANNOT DETERMINE'):
    cells = [n(v, '1'), n(v, '2'), n(v, '3'), n(v, 'n/a')]
    A(row_md([v] + cells + [sum(cells)]))
A(row_md(['All'] + [sum(n(v, t) for v in ('CONFIRMED', 'CONFIRMED IN PART', 'KNOWN (re-found, not counted)', 'NOT CONFIRMED', 'CANNOT DETERMINE')) for t in ('1',)] + [sum(n(v, '2') for v in ('CONFIRMED', 'CONFIRMED IN PART')), sum(n(v, '3') for v in ('CONFIRMED', 'CONFIRMED IN PART', 'CANNOT DETERMINE')), sum(n(v, 'n/a') for v in ('KNOWN (re-found, not counted)', 'NOT CONFIRMED', 'CANNOT DETERMINE')), len(claims)]))
A('')
A("Notes on the counts.")
A("- By sheet series: LA (45): CONFIRMED %d, in part %d, known %d, not confirmed %d, cannot determine %d. LB (41): %d, %d, %d, %d, %d. LP (36): %d, %d, %d, %d, %d." % tuple([vt('LA')[v] for v in ('CONFIRMED', 'CONFIRMED IN PART', 'KNOWN (re-found, not counted)', 'NOT CONFIRMED', 'CANNOT DETERMINE')] + [vt('LB')[v] for v in ('CONFIRMED', 'CONFIRMED IN PART', 'KNOWN (re-found, not counted)', 'NOT CONFIRMED', 'CANNOT DETERMINE')] + [vt('LP')[v] for v in ('CONFIRMED', 'CONFIRMED IN PART', 'KNOWN (re-found, not counted)', 'NOT CONFIRMED', 'CANNOT DETERMINE')]))
A("- CONFIRMED tier 1 (11, all new): OSD-14 (LA02), OSD-276 (LA03), OSD-128 (LA04), OSD-86 (LB01), OSD-280 (LB02), OSD-178 (LB05), OSD-350 (LB07), OSD-936 (LB10), OSD-192 (LB27), OSD-301 (LP01), OSD-531 (LP02). Eight have a second check; OSD-276, 128 and 192 are single checks, and the tier of those three was raised in this consolidation (item 10). OSD-565 (LP17) is tier 1 but CONFIRMED IN PART, so it is not in the 11.")
A("- LB20 (OSD-29) and LB21 (OSD-455) were CONFIRMED by their check but are the fourth-batch findings A03 and A04 re-found, so FINAL is KNOWN and they are not counted again. That is why the checks' own tallies of CONFIRMED (42) are two higher than the 40 here.")
A("- The eight further items: CONFIRMED, single check, tier 3: LX01 (OSD-280 two free-text timepoints), LX02 (OSD-565 one comment cell), LX08 (OSD-304 study title); UNVERIFIED: LX03 (OSD-565 lane statement), LX05 (OSD-936 sample 1g_2), LX06 (OSD-350 two extra runs in ENA); not an error of NASA: LX04 (BioSample coordinates), LX07 (OSD-301 archive remarks).")
A("- **Confirmed new findings of the label reading, strict CONFIRMED only (as the earlier batches counted):** 43 = tier 1: 11, tier 2: 17, tier 3: 15 (the 40 claims plus LX01, LX02, LX08). Confirmed in part: 15 (1 tier 1, 5 tier 2, 9 tier 3).")
A("- New confirmed findings sit in 37 studies; 28 at tier 1 or 2, 11 at tier 1. Four of the 37 studies already had a confirmed finding of another fault (OSD-455 LB22, OSD-476 LP24, OSD-147 LP20, OSD-510 LP26); the others are studies with no earlier finding.")
A('')
A("**The 11 second checks against the first checks.**")
A('')
A('| first | second | study | first verdict (tier) | second verdict (tier) | FINAL (tier) | difference |')
A('|---|---|---|---|---|---|---|')
A(row_md(['LB01', 'F1', 'OSD-86', 'CONFIRMED (1)', 'CONFIRMED (1)', 'CONFIRMED (1)', 'none']))
A(row_md(['LB02', 'F2', 'OSD-280', 'CONFIRMED (1), 3 rows', 'CONFIRMED (1 for 3 rows, 3 for 2 rows)', 'CONFIRMED (1); LX01 (3)', 'the second added two free-text rows (item 3)']))
A(row_md(['LB07', 'F3', 'OSD-350', 'CONFIRMED (1)', 'CONFIRMED (1)', 'CONFIRMED (1)', 'wording of the starting statement: fungi, not bacteria (item 4)']))
A(row_md(['LB10', 'F4', 'OSD-936', 'CONFIRMED (1)', 'CONFIRMED (1)', 'CONFIRMED (1)', 'second counted 8 of 20 contrasts; recomputed: 8 of 20']))
A(row_md(['LB05', 'F5', 'OSD-178', 'CONFIRMED (1), confidence medium', 'CONFIRMED (1), confidence high', 'CONFIRMED (1)', 'confidence only (item 2)']))
A(row_md(['LA02', 'F6', 'OSD-14', 'CONFIRMED (1), direction medium', 'CONFIRMED (1), labels high, hardware medium', 'CONFIRMED (1)', 'what is certain (item 1)']))
A(row_md(['LA01', 'F7', 'OSD-340', 'CONFIRMED (2)', 'CONFIRMED (1)', 'CONFIRMED (2)', 'tier (item 5)']))
A(row_md(['LA05', 'F8', 'OSD-255', 'CONFIRMED (2)', 'CONFIRMED (2)', 'CONFIRMED (2)', 'species of the wrong GEO records (item 8)']))
A(row_md(['LP01', 'G1', 'OSD-301', 'CONFIRMED (1)', 'CONFIRMED (1)', 'CONFIRMED (1)', 'organism named in the second starting statement (item 6)']))
A(row_md(['LP02', 'G2', 'OSD-531', 'CONFIRMED (1)', 'CONFIRMED (1)', 'CONFIRMED (1)', 'none']))
A(row_md(['LP17', 'G3', 'OSD-565', 'CONFIRMED IN PART (1)', 'CONFIRMED (1)', 'CONFIRMED IN PART (1)', 'what the fault is; gene counts (item 7)']))
A('')
A("None of the 11 second checks contradicts a first check on a fact. The differences are in tier (one), in confidence (two), in scope (two) and in wording or counts that come from different methods (three).")
A('')
# ---------------- (ii) ----------------
A('## (ii) Confirmed, tier 1: new findings (11)')
A('')
A("Each block gives what the record says; what it should say; how we know; how many; what it does to an analysis; the five-minute check and the exact correction. Eight have a second check; OSD-276, OSD-128 and OSD-192 are single checks and are marked. The row lists and the long corrections (OSD-350, OSD-340) are in `consolidation/row_tables.md`.")
A('')
def blk(title, rec, should, how, many, eff, five, corr, extra=''):
    A('### ' + title)
    A('')
    A('1. **What the record says.** ' + rec)
    A('2. **What it should say.** ' + should)
    A('3. **How we know.** ' + how)
    A('4. **How many.** ' + many)
    A('5. **What it does to an analysis.** ' + eff)
    A('')
    A('Five-minute check: ' + five)
    A('')
    A('Exact correction: ' + corr)
    if extra: A(''); A(extra)
    A('')
blk('LB01. OSD-86 (human lymphoblastoid cells, simulated microgravity, DIP-seq, GSE65477): the sequencing runs of two groups are exchanged',
    "`a_OSD-86_dna-methylation-profiling_dip-seq_illumina.txt` lists, for sample controlMe (1G by HARV, 5-mC antibody), runs SRR1781973 and SRR1781974, and for microgHm (uG by HARV, 5-hmC antibody) SRR1781975 and SRR1781976. The other two samples (controlHm SRR1781971, 972; microgMe SRR1781977, 978) are listed as the archive has them.",
    "controlMe: SRR1781975, SRR1781976; microgHm: SRR1781973, SRR1781974.",
    "ENA (PRJNA274134), GEO and BioSample agree with each other: SRR1781973 and 974 belong to GSM1598201 (title microgHm, antibody 5-hmC), SRR1781975 and 976 to GSM1598202 (controlMe, 5-mC). NASA lists the runs in the order of its own sample table, the archive's runs run in a different order. The second check found the same four runs. Reads were not read; the archive side rests on three agreeing archive records.",
    "4 of 8 runs; 2 of 4 samples (the other two are right).",
    "The study holds 16 raw FASTQ files and no processed table. Anyone taking NASA's controlMe files gets the microgravity 5-hmC reads and the reverse; both the group (1 g or microgravity) and the antibody are wrong for those two samples, so the 1 g against microgravity comparison within each antibody is wrong for both antibodies. No NASA processed result is built on it. Who is wrong: NASA's assay table; the archive is consistent.",
    "In the assay table, the Raw Data File cells of controlMe and microgHm; compare with ENA run table PRJNA274134, columns run_accession and sample_title.",
    "swap the two Raw Data File entries (SRR1781973/974 and SRR1781975/976) between the rows controlMe and microgHm. Nothing else changes.")
blk('LA02. OSD-14 (Pseudomonas aeruginosa PAO1 in a rotating wall vessel, GSE16970): the gravity labels of the vessel arrays are the reverse of the depositors\'',
    "`s_OSD-14.txt` and the SampleTable: GSM424829-31 (Paer_PA01_cells_RWV-H_Rep1-3) are \"uG by RWV\"; GSM424832-33 (RWV-V_Rep1-2) are \"1G by RWV\"; the three RPM arrays (GSM424834-36) are \"uG by random positioning machine\". In OSD-15 NASA labels the same two arrays GSM424832-33 \"uG by rotating wall vessel\".",
    "GSM424829-31 (horizontal): 1G by RWV (normal gravity); GSM424832-33 (vertical): uG by RWV (low-shear modelled microgravity).",
    "GEO writes it in four fields of every record (title, source, characteristic, protocol): horizontal = normal gravity (NG), vertical = LSMMG. NASA's own OSD-15 labels the vertical arrays uG, so NASA's two studies disagree about the same two arrays. Certain: the contradiction with the depositors and with OSD-15. Medium: that the depositors' words are the hardware truth (neither run could read the paper's orientation sentence) and the direction of the expression effects (label-free tests lean the depositors' way but do not decide; section vii item 1).",
    "5 of 8 arrays (3 horizontal, 2 vertical); the 3 RPM arrays are not affected.",
    "NASA's SampleTable groups and the contrasts (1G by RWV against uG by RWV, and each against RPM) are built on these labels, so if the depositors are right the sign of the RWV effect is reversed in every contrast that involves the vessel arrays. Who is wrong: NASA's factor assignment in OSD-14.",
    "open `s_OSD-14.txt` and `s_OSD-15.txt`: GSM424832 is 1G in one and uG in the other. Open GEO GSM424829: \"normal gravity ... horizontal position (NG)\".",
    "relabel the five rows as above in `s_OSD-14.txt`, the SampleTable and the contrasts, and regenerate the differential-expression tables (their sign flips). If NASA prefers to leave the labels, a note that OSD-14 and OSD-15 label GSM424832-33 differently, and that the depositors' record says the opposite, is the minimum.")
blk('LB05. OSD-178 (human IMR90 cells, bystander time course after alpha-particle irradiation, E-GEOD-21059): one array is in the direct group instead of the bystander group',
    "`s_OSD-178.txt`: GSM526647 has Radiation Distance \"directly irradiated (outer dish)\", time 4 hour. NASA's SampleTable puts it in \"He-4 ion radiation & directly irradiated (outer dish) & 4 hour\" with GSM526642-645 (5 samples); \"bystander (inner dish) & 4 hour\" holds only GSM526646, 648, 649 (3 samples). Every other time point has 4 and 4.",
    "Radiation Distance \"bystander (inner dish)\" for GSM526647.",
    "GEO GSM526647: title \"IMR90 4 h bystander rep2\", source \"Lung fibroblast, bystander, 4.0 hr, rep2\", treatment \"bystander\"; the series numbers GSM526642-645 direct, 646-649 bystander, 650-653 control. 72 of 72 rows compared; this is the only mismatch. A p53-response score from NASA's normalised table puts GSM526647 with the non-direct samples (second check: 15 genes, score -0.05 against 0.79 to 1.06 for the four direct arrays; method error at 4 h 0 of 12). The tests cannot separate bystander from sham, so \"bystander\" rests on the GEO label and numbering.",
    "1 of 72 rows.",
    "NASA's processed groups have 5 direct and 3 bystander arrays at 4 h; 66 of the 306 listed contrasts involve one of those two groups (34 each, 2 between them; recomputed in `consolidation/checks/l2b_contrasts.out`). The wrong member dilutes the direct 4 h response and removes a replicate from the bystander group. Who is wrong: NASA's sample table.",
    "open `s_OSD-178.txt`, row GSM526647 (outer dish, 4), and GEO GSM526647 (title: bystander rep2); count the 4 h groups in the SampleTable: 5 and 3.",
    "set Factor Value[Radiation Distance] of GSM526647 to \"bystander (inner dish)\" and regenerate the SampleTable, run sheet, contrasts and differential-expression tables for the 4 h groups.")
blk('LB07. OSD-350 (30 fungal isolates from the ISS and a cargo capsule, genome sequencing): 27 of 30 strain names carry another isolate\'s BioSample, run and assembly',
    "`s_OSD-350.txt` and the assay table: for 27 of the 30 strain names the BioSample (SAMN), run (SRR) and assembly (GCA) belong, in the archive, to another strain. Example: IIF6SW-F2 (Aspergillus unguis) lists SAMN16361139, SRR12819680, which are strain IF2SG-B2, Penicillium chrysogenum. Three rows are right (F3-1F3-F, IF2SW-F5, IIF7SW-F2).",
    "for each name the SAMN, SRR and GCA whose archive strain equals the name: 27-row table in `consolidation/row_tables.md` (also `verification_B/checks/lb_350_correction_table.csv`).",
    "In the archive the BioSample, run and assembly of one isolate agree on strain and species for 30 of 30 (ENA, NCBI Datasets). The depositors' paper (Table 1, Microbiol Resour Announc 2021) gives the same strain-to-run relation as the archive for 30 of 30 and the same species as NASA's name for 30 of 30, so NASA's strain and species are right as a pair and the accessions are shifted (a rank-order pairing, probably). The second check found the same 27 and the same 15.",
    "27 of 30 rows; in 15 of the 27 the attached genome is of another species than NASA's organism for the row (4 rows labelled P. chrysogenum have a P. camemberti genome, 3 the reverse, IIF6SW-F2 labelled A. unguis has a P. chrysogenum genome, and so on); the other 12 are other strains of the same species.",
    "The study has no processed table. Any per-strain analysis (assembly statistics, species identification, gene content, isolation site) is attached to the wrong strain name for 27 of 30 and to the wrong species for 15. Who is wrong: NASA's assay and sample tables.",
    "open BioSample SAMN16361139: strain IF2SG-B2 (Penicillium chrysogenum), while NASA's row IIF6SW-F2 lists it; open Table 1 of the paper (PMC8104057): IIF6SW-F2 is SRR12819688, an Aspergillus unguis.",
    "re-key SAMN, SRR and GCA (and the columns derived from the assembly, such as genus) by strain name as in the table. ENA lists two further runs (SRR12825363, SRR12825367) that NASA does not list: not resolved (LX06).")
blk('LB10. OSD-936 (human HEK293 cells, gravitational and mechanical forces, RNA-seq and Ribo-seq): a laminin-coated sample is recorded as non-coated',
    "`s_OSD-936.txt`: sample s-microg_1h_laminin has Factor Value[Coating] \"Non-coated\"; the 24 h laminin sample and the two 1 g laminin samples are \"Laminin coated\".",
    "\"Laminin coated\" for s-microg_1h_laminin.",
    "NASA's own sample name, GEO's title (RNA_s-microg_1h_laminin) and GEO's treatment (\"with laminin-coating\") agree; the same condition at 24 h is coded laminin.",
    "1 of 16 samples.",
    "NASA's ground SampleTable puts it with s-microg_1h in \"uG by random positioning machine, 1 hour, Non-coated\", and no \"1 hour, Laminin coated\" group exists; 8 of the 20 ground contrasts use the mixed group (recomputed). Who is wrong: NASA's sample table.",
    "open the sample table: the sample name contains \"laminin\" and Coating says Non-coated.",
    "set Coating to \"Laminin coated\" for s-microg_1h_laminin; regenerate the SampleTable, run sheet and the ground contrasts.")
blk('LB02. OSD-280 (astronaut saliva, 16S, PRJNA539937): three in-flight samples are labelled pre-flight',
    "`s_OSD-280.txt`: SRR8985925, SRR8985945 and SRR8985898 (Source Name R-14; NASA's own timepoint text \"14 days before return\") have Factor Value[Time] \"pre-flight\"; the fourth R-14 sample, SRR8985928, is \"during flight\".",
    "Factor Value[Time] \"during flight\" for the three.",
    "BioSamples SAMN11515304, 313, 323: collection point \"in\", flight_time_ref R-14, location the International Space Station; the paper's late in-flight point is \"10 days before landing\" and no pre-flight point is within 60 days of launch. Cross-tab of NASA's Time factor against the archive's collection point: 88 of 91 agree. Two runs agree.",
    "3 of 91 rows (subjects 5, 6, 7); pre-flight has 28 rows in NASA's table instead of 25, during flight 22 instead of 25. Two further rows have a wrong free-text timepoint (LX01, tier 3).",
    "The study has no NASA processed group comparison (amplicon counts and taxonomy only); anyone grouping by the Time factor puts three in-flight samples into the baseline. Tier 1 by the OSD-532 precedent (the first check notes a stricter reading would give 2). Who is wrong: NASA's Time factor.",
    "filter `s_OSD-280.txt` for Source Name R-14: four rows, three say pre-flight, one during flight; open BioSample SAMN11515304.",
    "set Factor Value[Time] to \"during flight\" for SRR8985925, SRR8985945, SRR8985898 (rows in `consolidation/row_tables.md`).")
blk('LP01. OSD-301 (Eruca sativa seeds, "Rocket Science", PRJNA606141): the Treatment factor is exchanged on all 18 rows',
    "`s_OSD-301.txt`: the nine `_noCAAT_` rows (Source Name \"Eruca sativa dry seeds ...\") have Factor Value[Treatment] \"CAAT\"; the nine `_CAAT_` rows (\"... CAAT 15d seeds ...\") have \"Dry\". The same values come from NASA's second interface (biodata API).",
    "\"Dry\" on the nine `_noCAAT_` rows and \"CAAT\" on the nine `_CAAT_` rows.",
    "NASA's own Sample Name, Source Name and raw file name agree with ENA's experiment titles, the library names (`_ds_`, `_15d_`) and the two BioSamples (SAMN14086239 dry seed, age 3 d; SAMN14086240 CAAT 15 d). The factor alone disagrees, in all 18 rows; the Spaceflight factor agrees 18 of 18. Two runs agree.",
    "18 of 18 rows.",
    "NASA holds raw reads only for this study (36 files and the ISA zip), so no NASA result is built on it; anyone or any later processing that groups by the factor exchanges dry and aged seeds. Who is wrong: NASA's metadata (factor column only); the deposit is right.",
    "open `s_OSD-301.txt`: row 1 Source Name \"Eruca sativa dry seeds Earth-WS replicate 1\", Treatment \"CAAT\".",
    "exchange the two values on every row (table in `consolidation/row_tables.md`).")
blk('LP02. OSD-531 (Arabidopsis inflorescence stems, two-colour arrays, GSE58417): all four channel-2 rows repeat channel 1\'s flank',
    "`s_OSD-531.txt` models each array as two samples (\"GSMxxxx 1\", Cy5; \"GSMxxxx 2\", Cy3) with the same flank in both rows (for example GSM1410577 1 and 2 both \"Lower flanks\"); the dye-swapped arrays likewise.",
    "GSM1410577 channel 2 and GSM1410579 channel 2: Upper flanks; GSM1410578 channel 2 and GSM1410580 channel 2: Lower flanks (Factor Value[Tissue segment] and Source Name).",
    "GEO gives channel 1 and channel 2 of each array opposite flanks (577 and 579: ch1 lower, ch2 upper; 578 and 580 swapped). In NASA's raw files the auxin-response genes the paper reports flip sign with the dye swap (second check: 30 min, dye-corrected lower-minus-upper +1.50 log2, 17 of 19 genes, sign test p = 0.00036; first check: IAA5 +2.75 and -2.70). Under NASA's labels the flank effect cancels. The 10-minute arrays give a weak signal; the verdict rests on the 30-minute pair and on GEO's records.",
    "4 of 8 rows (all channel-2 rows).",
    "Every array compares a flank with itself in NASA's labels. No NASA processed table exists. Who is wrong: NASA's metadata (channel-2 rows copied from channel 1).",
    "open `s_OSD-531.txt`: rows GSM1410577 1 and GSM1410577 2 both say \"Lower flanks\"; open GEO GSM1410577: channel 2 \"Upper flanks at 10 min\".",
    "set the four channel-2 rows as above.")
blk('LA03. OSD-276 (ISS swabs, 16S, PRJNA376404; single check): two sample locations exchanged',
    "`s_OSD-276.txt`: SP7 has Sample Location \"STBD crew quarters air vent\" and SP8 \"lab aft air vent\". Location is the study's only factor.",
    "SP7 = lab aft air vent; SP8 = STBD crew quarters air vent.",
    "BioSample SAMN06392627 (SP7) and ENA's description of SRS2042977 say lab aft air vent, SAMN06392628 (SP8) and SRS2042975 say STBD crew quarters air vent; 13 of the other 13 samples agree. The paper's site table (Lang et al. 2017, PeerJ, PMC5827671) lists the 15 sites in an order that puts the aft lab vent seventh and the starboard crew vent eighth (an inference, not a sentence). The read counts do not separate the two assignments.",
    "2 of 15 samples.",
    "Two samples sit in each other's level of the only factor. No NASA processed comparison is built on it (counts only). Tier 1 on the reading of this consolidation (item 10); the first check gave 2. Who is wrong: NASA's sample table (which of NASA and the archive copied the laboratory's sheet wrongly is not known; the sheet is not public). Confidence medium.",
    "open `s_OSD-276.txt`, find SP7; open BioSample SAMN06392627: \"lab aft air vent\".",
    "exchange the two Sample Location values.")
blk('LA04. OSD-128 (human cells, ionizing radiation and modelled microgravity, miRNA arrays, GSE20120; single check): the Time factor is exchanged between two samples',
    "`s_OSD-128.txt`: GSM502123 (Source Name 24h-1g-A) has Time 4 hour; GSM502332 (4h-mmg-A) has 24 hour. Of the 48 rows whose name carries a time, 46 agree with the factor.",
    "GSM502123: 24 hour; GSM502332: 4 hour.",
    "NASA's own Source Name, the GEO title and the GEO source text (\"... modelled microgravity (mmg) for 4h\") agree against NASA's factor.",
    "2 of 72 rows.",
    "NASA built no processed group table for this study (only the depositors' series matrix is stored), so no NASA comparison changes; anyone filtering by Time gets one 1 g 24 h sample at 4 h and one microgravity 4 h sample at 24 h. Tier 1 on the reading of this consolidation (item 10); the first check gave 2. Who is wrong: NASA's sample table.",
    "filter `s_OSD-128.txt` for GSM502123: Source Name 24h-1g-A, Time 4; GEO GSM502123 is titled 24h-1g-A.",
    "exchange the two Time values.")
blk('LB27. OSD-192 (land snail Helix lucorum, 30-day flight, RNA-seq, PRJNA400816; single check): the four sequenced control snails are recorded as the Naive group',
    "`s_OSD-192.txt`: \"statocyst1 to 4 control 2015\" have Spaceflight \"Naive\", Food Deprivation No, Water Deprivation No, Animal Housing Standard. NASA's own protocol text defines the Naive group as normal conditions and the Starvation group as no food or water in a crowded habitat.",
    "these four are the starvation group: Food Deprivation Yes, Water Deprivation Yes, Animal Housing crowded; the Spaceflight level is not \"Naive\".",
    "BioSample title \"starvation control group of snails\", ENA sample alias \"ST group\" (the flight samples are \"PF group\"), and the paper (Frontiers Cell Neurosci 2017, PMC5672023: FPKM values for the ST group (\"control\" samples) and the PF-e group) agree.",
    "4 of 12 samples.",
    "A user reading the factors would believe flown snails were compared with well-fed unstressed controls. No NASA processed table exists. Tier 1 on the reading of this consolidation (item 10): four of twelve samples are in the wrong level of the study's design factor; the first check gave 2. Who is wrong: NASA's factor values for the four samples.",
    "read the protocol text in `i_Investigation.txt` (ST starved) and the sample table rows \"statocyst1-4 control 2015\" (no deprivation); open the ENA record: \"ST group\".",
    "set the four samples to the starvation level (Food Deprivation Yes, Water Deprivation Yes, Animal Housing crowded) and rename the level that is not Naive accordingly.")
A("OSD-565 (LP17 / G3) is also tier 1 but CONFIRMED IN PART; its five-part statement is in section (iv).")
A('')
# ---------------- (iii) ----------------
def table(sel, cols, header):
    A(header[0]); A(header[1])
    for r in sel:
        A(row_md(cols(r)))
def checks(r): return '2' if r['second_id'] else 'single'
conf23 = [r for r in rows if r['final_verdict'].startswith('CONFIRMED') and not r['final_verdict'].startswith('CONFIRMED IN PART') and r['tier'] in ('2', '3')]
A('## (iii) Confirmed, tier 2 and tier 3 (%d)' % len(conf23))
A('')
A('"Processed" says whether a NASA processed result is built on the wrong value. "Checks" is the number of independent checks that confirmed it (single = one check; LX items = the second check only, re-read by me in NASA\'s copy where marked in the note).')
A('')
hdr = ('| id | study | what is wrong | rows affected | correct value or action | who is wrong | tier | processed | instance of | checks |', '|---|---|---|---|---|---|---|---|---|---|')
conf23.sort(key=lambda r: (r['tier'], r['id']))
table(conf23, lambda r: [r['id'], r['studies'], r['statement'][:200], r['n_samples_or_rows'], r['correct_value'], r['who_is_wrong'], r['tier'], r['nasa_processed_result_built_on_it'], r['instance_of_earlier_finding'], checks(r)], hdr)
A('')
A("Five-minute checks for the tier-2 items are in the claim sheets named in `consolidated.csv`; the ones most likely to be raised: OSD-255, open GEO GSM3932693 (a macaque cell-line record) and then GSM3832693 (\"Retina_Ground Control_9\"); OSD-340, open the assay table row \"112 - 502 - 0.1 Gy Fe +/-\" (run SRR7749712) and ENA run SRR7749712 (sample 170, library 170_S15); OSD-455 (LB22), filter the day-7 controls: eight \"sham-irradiated\", GSM3537826 and 827 \"Cesium-137 gamma radiation, 0 gray\"; OSD-794, compare one collection date for 96 samples (06-Feb-2017) with Table 1 of the paper; OSD-295, strain C57BL/6NCrl in NASA and C57BL/6J in GEO for 36 of 36.")
A('')
# ---------------- (iv) ----------------
cip = [r for r in rows if r['final_verdict'] == 'CONFIRMED IN PART']
A('## (iv) Confirmed in part (%d)' % len(cip))
A('')
A("What is confirmed and what is not is in the second column; the tier applies to the confirmed part.")
A('')
hdr = ('| id | study | confirmed / not confirmed | rows affected | correct value or action | who is wrong | tier | processed | checks |', '|---|---|---|---|---|---|---|---|---|')
cip.sort(key=lambda r: (r['tier'], r['id']))
table(cip, lambda r: [r['id'], r['studies'], r['statement'][:160] + ' // ' + (r['note'] or ''), r['n_samples_or_rows'], r['correct_value'], r['who_is_wrong'], r['tier'], r['nasa_processed_result_built_on_it'], checks(r)], hdr)
A('')
blk('LP17 / G3. OSD-565 (Arabidopsis in the KSC fixation tube, suborbital flight, GSE214377): NASA\'s root group "Treatment 1" pools the time course\'s own Q1 roots with a separate tube-reproducibility set (tier 1, confirmed in part)',
    "`s_OSD-565.txt` and the GLDS-558 SampleTable: 15 root samples form one group, \"Plant Roots & Treatment 1\": GSM6604838-840 (Source Name \"Quiescent 1, Roots, Replicate 1-3\") and GSM6604865-876 (\"Quiescent 1, Roots, KFT A [B, C, D], Replicate 1-3\"). Every other root group has 3 samples. The plate set of the same reproducibility test (GSM6604877-879) has its own level, Treatment 6.",
    "a factor level (or a new factor such as Experiment set) that keeps GSM6604838-840 (time course) apart from GSM6604865-876 (KFT A-D); the root contrasts against Treatment 1 regenerated with GSM6604838-840 only.",
    "The paper (Haveman et al. 2022, Life 12:1871) says the four extra tubes were actuated \"to assess the variability and reproducibility\"; the depositors' result files compare the time course only with Q1R (Q1R_Q2R, Q1R_Q3R, ...) and the tubes only with each other and the plate. NASA's group mean and standard deviation are reproduced to 5e-7 only by all 15 samples (second check). The two sets differ in 373-549 genes between the time-course tube and each of Q1A-D against 2-17 between tubes within the set (pre-registered rule met); PC1 (33% of variance) separates them; their first reads come from different instrument runs and flow cells. NASA's own differential-expression counts for root Treatment 1 against Treatments 2, 3, 4, 5 and 6 are 991, 1,988, 2,823, 729 and 105 genes at adjusted p below 0.05 (recomputed in `consolidation/checks/l2_reconcile.out`); NASA's fold changes follow the tube set (r 0.73-0.77) and not the time-course controls (0.24-0.44). Why the two sets differ (growth batch, seed stock, processing) is not known from public data.",
    "15 samples in one group, of which 12 are not the time course's own; 4 root contrasts (Treatment 1 against 2, 3, 4, 5) affected, the contrast against 6 little (126 against 119 genes by the second check's method).",
    "NASA's root contrasts against Treatment 1 mostly measure the difference between two separately sequenced sample sets, not the effect of the time or of clinorotation; 80% of the reference group is from the set that none of Treatments 2 to 5 belongs to. In part: no factor value is wrong in meaning (\"Treatment 1\" fits either set on its own), so this is a missing factor in the design carried into NASA's processing. Who is wrong: NASA's metadata design and the processing that followed it; the archive keeps the sets apart in titles and result files.",
    "open `GLDS-558_rna_seq_SampleTable.csv`: \"Plant.Roots...Treatment.1...\" has 15 samples, every other root group 3; open GEO GSM6604865 (title \"Quiescent 1, Roots, KFT A, Replicate 1\").",
    "add the separating factor and regenerate the root contrasts as above; meanwhile a note on the GLDS-558 differential-expression and SampleTable files that Roots Treatment 1 pools two separately sequenced sets. See item 7 of section (vii) for the gene counts to quote.")
# ---------------- (v) ----------------
nc = [r for r in claims if r['final_verdict'] == 'NOT CONFIRMED']
def grp(r):
    s = r['reason_if_not_confirmed'].lower()
    if s.startswith('by design'): return 'D'
    if s.startswith('convention'): return 'E'
    if 'taxonomy' in s or 'out of date' in s: return 'C'
    if 'typo' in s: return 'B'
    return 'A'
G = {'A': 'The archive record is the wrong one: copied template text, crossed or loose description text, generic source text', 'B': 'The archive record is the wrong one: typos', 'C': 'The archive record is out of date: taxonomy revised or older name', 'D': 'By design (two-colour arrays, intended reuse, depositors\' design, both descriptions true)', 'E': 'Conventions and definitions (reference points, naming schemes, blank values)'}
A('## (v) Not confirmed, one line each (%d claims)' % len(nc))
A('')
A("This section matters. A contradiction between NASA's record and the original deposit is not evidence against NASA by itself: in %d of the 122 claims (%d%%) the check found that NASA's value is the one the paper, the other archive fields or the rest of the record support, or that there is no error at all." % (len(nc), round(100 * len(nc) / 122)))
A('')
short = {}
for k in 'ABCDE':
    sel = [r for r in nc if grp(r) == k]
    A('**%s (%d).**' % (G[k], len(sel)))
    for r in sel:
        st = r['statement']
        st = re.sub(r'\s+', ' ', st)[:150].rstrip(' ,;.')
        cv = re.sub(r'^none:?\s*', '', r['correct_value']).strip().rstrip('.')
        who = r['who_is_wrong'].rstrip('.')
        why = '; '.join(x for x in (who if not who.lower().startswith('nobody') or not cv else '', cv) if x) or who
        A('- %s %s (%s): %s. Why not: %s.' % (r['id'], r['studies'], r['n_samples_or_rows'], st, why[:230]))
    A('')
A("Of the 43, the plain cases to remember: two-colour arrays list one GEO accession on two NASA rows (the two channels; OSD-20, 28, 31, 396, 8, 45, 144); GEO description lines copied from another group or from a template (OSD-21, 368, 369, 318, 546, 367, 114); a dose or strain typed wrongly in GEO (OSD-129: 20 Gy for 2 Gy; OSD-72: strain template); and outdated taxon names (OSD-306, 497).")
A('')
# ---------------- (vi) ----------------
cd = [r for r in claims if r['final_verdict'] == 'CANNOT DETERMINE']
A('## (vi) Cannot determine (%d claims) and unverified items (3)' % len(cd))
A('')
A("**OSD-901 (LB08) matters most.** GEO's titles for GSM8596801 to 803 say \"Space-1 to Space-3\" and for GSM8596804 to 806 \"Ground-1 to Ground-3\"; GEO's characteristics for the same records say \"treatment: ground\" and \"treatment: space\". NASA follows the characteristics (801-803 Ground Control, \"cryopreserved for 6 months on earth\"; 804-806 Space Flight). **If the archive's titles are right, all six samples are in the wrong group** (NASA's Ground Control and Space Flight exchanged for 6 of 6) and the sign of every contrast in the GLDS-730 SampleTable and contrasts is reversed. For the titles: the depositors' own counts table `GSE280403_RawCounts.txt.gz` has columns Space-1 to 3 that correlate with NASA's STAR counts of GSM8596801 to 803 (r 0.995 against 0.985-0.989 for the others) and Ground-1 to 3 with 804 to 806; the ENA run numbers run in the same reversed order; the paper says Fgf21 was down in Space cells (counts 0 to 11: a hint only). For the characteristics: NASA's cryopreservation parameter derives from them. These three depositor items are one laboratory's analysis chain, not independent, and no expression test can show which tubes flew (six months at -95 degrees C leaves no trace the paper itself could find). The paper reports no significant difference, so the practical damage is small either way. **What would settle it:** the laboratory's or JAXA's tube-to-sample manifest, or the paper's Table S1 or the labels of its Figure 3C heat map matched to GSM numbers.")
A('')
A('| id | study | rows | what is unknown | what would settle it | tier if NASA is wrong |')
A('|---|---|---|---|---|---|')
for r in cd:
    if r['id'] == 'LB08': continue
    A(row_md([r['id'], r['studies'], r['n_samples_or_rows'], r['correct_value'], r['note'].replace('Would settle it: ', '') or r['who_is_wrong'], r['first_verifier_tier']]))
for i in ('LX03', 'LX05', 'LX06'):
    r = R[i]
    A(row_md([r['id'] + ' (unverified)', r['studies'], r['n_samples_or_rows'], r['statement'], r['note'], 'n/a']))
A('')
A("Also open from earlier batches and not touched here: OSD-96 and OSD-322 read counts, OSD-720 F37, OSD-61 genotype.")
A('')
# ---------------- (vii) ----------------
A('## (vii) Reconciliations')
A('')
A("For each item: what the first check and the second check said, why they differ, and the statement to quote. Scripts and outputs written for this section: `consolidation/checks/l2_reconcile.py/.out`, `l2b_contrasts.py/.out`, `l4_row_tables.py/.out`; row tables in `consolidation/row_tables.md`.")
A('')
A("**1. OSD-14: what is certain and what is medium confidence.** Certain, checked in NASA's local files and in GEO by both runs (`l2_reconcile.out`): NASA's OSD-14 labels GSM424829-31 (RWV-H) \"uG by RWV\" and GSM424832-33 (RWV-V) \"1G by RWV\"; the GEO record writes horizontal = \"normal gravity (NG)\" and vertical = \"LSMMG\" in title, source, characteristic and protocol; NASA's OSD-15 labels GSM424832-33 \"uG by rotating wall vessel\", so NASA's two studies disagree about the same two arrays; OSD-14's SampleTable and contrasts follow the OSD-14 labels. Medium: that the depositors' words describe the hardware as it was (the first check took them as such; the second could read only the paper's abstract, which says the RPM response was highly similar to normal gravity), and the sign of the expression effect: the RPM mean profile is nearer the horizontal arrays (first: RMSD-type distances 0.179, 0.172, 0.337 against 0.219, 0.225, 0.449; second: 0.171 against 0.271), algU is higher in the vertical arrays (first: p 0.02, n 3 against 2; second: +1.53 log2), but the 12 alginate-operon probesets are lower in the vertical arrays (12 of 12, both), and no error rate could be measured for the tests. Statement to quote: \"NASA labels the same two arrays, GSM424832 and GSM424833, 1G in OSD-14 and uG in OSD-15; the depositors' GEO record calls them LSMMG, and calls GSM424829-31 normal gravity, the reverse of OSD-14.\" Do not quote the direction of the expression effect.")
A('')
A("**2. OSD-178: confidence medium against high.** The same row (GSM526647), the same label, the same effect. The first check counted the label proof as three GEO fields plus the series numbering, and found its two label-free tests inconclusive (an 11-gene p53 score favoured bystander, GSM526647 -0.09 against 0.65 to 1.15 for direct; a 150-gene signature was borderline, 0.439 against a 0.39 midpoint), so it gave medium. The second check used a 15-gene p53 score with leave-one-out validation (0 of 12 errors at 4 h, 17 of 72 over all times) and found GSM526647 at -0.05 against 0.79 to 1.06, and stated that the test cannot separate bystander from sham. Both agree the test is consistent with \"not directly irradiated\" and that \"bystander\" rests on the archive label. 66 of the 306 contrasts involve the two groups: recomputed here, 34 + 34 - 2 = 66. Statement to quote: \"GEO's title, source name and treatment field for GSM526647 all say bystander and the series numbers it with the bystander block; NASA says directly irradiated; a p53-response score places it with the non-directly-irradiated samples.\"")
A('')
A("**3. OSD-280: three rows plus two free-text rows.** The first check (LB02) found three rows whose Time factor says pre-flight where NASA's own Source Name (R-14) and archive say in flight: SRR8985925, SRR8985945, SRR8985898. The second check (F2) confirmed those three and added two rows, SRR8985910 and SRR8985976, whose Source Name is R+18 and Time factor post-flight (both right) but whose free-text Parameter Value[Sample Collection Timepoint] says \"180 days after return\" (should be 18). Both were re-read in NASA's copy: the three rows read as stated, and the two free-text rows are as stated (`l2_reconcile.out`; note that ten other rows legitimately carry \"180 days\" for L-180 and R+180). So: 3 rows at tier 1 (CONFIRMED, two checks) and 2 rows at tier 3 (LX01, one check, re-read in this consolidation). The second check also noted that BioSample SAMN11515342 has Houston coordinates although collected in flight: the archive contradicting itself (LX04), no NASA error.")
A('')
A("**4. OSD-350: bacteria or fungi, 27 of 30, 15 of another species.** The second check's starting statement said bacteria; the isolates are fungi (Aspergillus and Penicillium); both checks' sheets use the right organisms. Both give 27 of 30 rows with another isolate's BioSample, run and assembly (the three right: F3-1F3-F, IF2SW-F5, IIF7SW-F2). Both give 15 of 30 rows whose attached genome is a different species from NASA's organism for the row; since the three right rows trivially agree, the 15 are among the 27. First: \"species of the attached run matches the archive's strain in 30 of 30 and NASA's own name in 15 of 30\"; second: \"species label differs for 15 of 30\"; these are the same count. Statement to quote: \"27 of 30 rows carry another isolate's BioSample, run and assembly; 15 of 30 carry a genome of a different species from the row's organism.\" Exact rows and values: `consolidation/row_tables.md`. Open: ENA lists 32 runs, NASA 30 (LX06).")
A('')
A("**5. OSD-340: RNA-seq or whole-exome; the tier.** The second check's starting statement said RNA-seq; the study is whole-exome sequencing (NASA's assay table: Whole Exome Sequencing; ENA experiment titles \"WES of heavy ion induced murine lymphoma\"); both checks' counts are about exome runs and agree: 41 of 52 rows hold the run of another animal, 11 are right (one differs only by a stray semicolon in NASA's name), 16 of the 41 attach an animal of the other sex (recomputed from F7_rows.csv against NASA's Sex column: 16). In all 41 the other animal has the same genotype, radiation type and dose as NASA's row. Sex by reads could not decide (first check: 5 against 5 over the informative rows; the lymphomas' copy-number changes defeat the X-to-autosome ratio); the decision rests on ENA's library names (alias, title, library and BioSample isolate agree for 52 of 52) and on NASA's pairing being a rank pairing (48 of 52 rows reproduce sorting both lists, ENA's relation 8 of 52). **Tier.** The first check gave 2 (groups intact), the second check 1 (\"tier 1 for per-animal use and tier 2 for group-level use\"). By the standard: tier 1 needs a sample in the wrong group or condition, or a processed result built on a wrong value. Here (a) the factors NASA records (Genotype, Ionizing Radiation, Absorbed Radiation Dose) are the same for both animals in all 41 pairs, so no sample is in the wrong group; (b) Sex is a characteristic, not a factor; (c) NASA has no processed table for the study (raw exome reads only). The error is a wrong data file inside a group, which the earlier batches rated tier 2 (A09 OSD-391, 46 of 63 isolate runs from another isolate of the same species; A10 OSD-36) and rated tier 1 only where a row crossed a group (OSD-455's GSM3537708; OSD-720's M16). So: tier 2, with the statement that for any per-animal use (variant calls by tumour, sex or litter covariates) 41 of 52 samples are attached to another animal. Exact rows: `consolidation/row_tables.md`.")
A('')
A("**6. OSD-301: the organism.** The second check's starting statement said Arabidopsis; the study is salad rocket, Eruca sativa (NASA's organism field: Eruca vesicaria; cultivar Miller; \"Rocket Science\"). Both checks use Eruca. Nothing in NASA's record is wrong about the organism (`l2_reconcile.out`: 18 of 18 rows Eruca vesicaria). The Treatment finding is the same in both: 18 of 18 rows exchanged. G1 adds archive-only remarks (library-name numbering rep2-4 against titles 1-3 for three Earth dry-seed runs; the paper says single-end, the runs are paired-end; the paper excluded \"Space - dry seed replicate 2\" as an outlier, SRR12079435), kept as LX07: no NASA action.")
A('')
A("**7. OSD-565: gene counts and what the fault is.** What the fault is: both runs agree on every fact (the 15-sample group, which 12 are the tube set, that the tube set separates from the time course, that NASA's root contrasts against Treatment 1 follow the tube set). They differ only in wording: the first check called it CONFIRMED IN PART because no factor value is wrong in meaning (it is a missing factor); the second called it CONFIRMED and described it as \"a fault of design encoding, not of a mistyped value\". FINAL is therefore CONFIRMED IN PART (the first check did not confirm the claim as a wrong value), tier 1, and the statement to quote is the design statement of section (iv). Gene counts: these come from different statistics and do not conflict. (a) NASA's own differential-expression table, adjusted p below 0.05, root Treatment 1 against Treatments 2, 3, 4, 5, 6: 991, 1,988, 2,823, 729, 105 (first check; the same numbers were recomputed). (b) The second check's own recomputation (|log2FC| at least 1, Welch p at most 0.01, genes with mean at least 10) with the pooled 15 as reference: 840, 693, 768, 713, 126; with the time-course Q1 alone: 66, 48, 79, 70, 420; with the 12 tube-set samples alone: 1,076, 890, 962, 913, 119. (c) The first check's counts against the paper (|log2FC| above 1): NASA 508, 674, 1,306 root genes (paper 123, 183, 240), a difference of pipelines. Quote (a) as NASA's numbers and, if a size is wanted, \"about ten times as many genes with the pooled reference as with the time course alone (second check's method)\"; do not quote a \"corrected\" NASA count, none was computed with NASA's pipeline. Cause of the tube set's difference: unknown. LX02 and LX03 are small items of the same study (comment cell \"Leaves, Q3\" on GSM6604853, re-read in NASA's copy; one-lane statement against three flow cells in the first reads of the root runs, not re-read in this consolidation).")
A('')
A("**8. OSD-255.** Both: all 16 accessions are exactly 100,000 too high (NASA GSM3932693 to GSM3932708; the retina samples are GSM3832693 to GSM3832708, GSE131954; SRR9158512 to 527 are right and in order); no group is wrong; the expression data are retina (first check: Rho 219,000-300,000 counts in 16 of 16). One difference of wording: the first check's sheet calls the records at the wrong numbers \"mouse stem-cell single-cell data\"; the second check, and the GEO organism field of all 16 records in `tables/OSD-255.csv` (`geo_organism`), say Macaca fascicularis (single-cell samples, series GSE134009/134010). Quote Macaca fascicularis. Tier 2 in both (a wrong identifier a careful user trips over; the wrong accession is also the name of every column of NASA's processed tables). The earlier T18 for OSD-255 (lens genes in three eyes, tier 3) is a different matter.")
A('')
A("**9. OSD-86, OSD-936, OSD-531, OSD-301 rows, OSD-14 row list.** No difference between first and second checks on rows or corrections; the row lists are in section (ii) and `consolidation/row_tables.md`.")
A('')
A("**10. Tiers.** First check, second check, this consolidation (only where they differ or I changed one):")
A('')
A('| claim | first | second check | mine | reason |')
A('|---|---|---|---|---|')
A(row_md(['LA01 OSD-340', '2', '1', '2', 'item 5']))
A(row_md(['LA03 OSD-276', '2', '-', '1', "Location is the only factor and two samples exchange levels; precedent OSD-532 (a label that puts a sample in the wrong level counts even without a NASA processed table); check A used the narrower test 'a processed comparison is affected'"]))
A(row_md(['LA04 OSD-128', '2', '-', '1', 'Time is a design factor and two samples exchange levels; same reason']))
A(row_md(['LB27 OSD-192', '2', '-', '1', 'four of twelve samples in the wrong level of the design factor (control recorded as naive, in fact starved); same reason']))
A(row_md(['LA06 OSD-132', '2', '-', '3', 'the names were right when published and the same laboratory later revised them; treated as OSD-306 and OSD-497 (taxonomy revised), kept as in part because the laboratory\'s own later paper contradicts four names']))
A(row_md(['LB02 OSD-280', '1', '1 (rows), 3 (text)', '1 and 3', 'rows and text separated (LX01)']))
A(row_md(['LP17 OSD-565', '1', '1', '1', 'unchanged; FINAL in part']))
A(row_md(['LA45 OSD-1005, LB12 OSD-916, LB11 OSD-279, LB22 OSD-455, LP15 OSD-625', '2', '-', '2', 'kept: the gravity level, the spaceflight factor or the group biology is right and only a hardware word, a location, a single-level factor or a naming split is wrong; no NASA group is built on the wrong value (OSD-455: a spurious 2-sample group, same biology)']))
A('')
A("All other tiers are the checks' (see the `first_verifier_tier` and `tier` columns of `consolidated.csv`). Rule applied across these: a wrong data file inside one group is tier 2; a wrong value that puts a sample in another level of the main design factor is tier 1 whether or not NASA built a table on it; dates, accessions, identifiers, strain and organism text are tier 2; internal inconsistencies, comment cells and typographical slips are tier 3.")
A('')
A("**11. Other points.** (a) OSD-532 and OSD-288 each carry a known part (MG6; the extract-name pattern) and a new strain part, counted in part, tier 2 and 3. (b) LP22 (OSD-217): the run's RNA-seq half pointed the wrong way, the reads decide it (report A1 stands). (c) LB20 and LB21 were confirmed by their check but are A03 and A04: counted once, in the fourth batch. (d) The first check of OSD-14 and OSD-340 used the word \"new\"; none of the 11 second-checked findings is an instance of an earlier finding in the same study. (e) The check B's side finding on OSD-304's study title is LX08.")
A('')
# ---------------- (viii) ----------------
A('## (viii) Limits')
A('')
A("- **Coverage.** The reading could only reach studies in which NASA lists a sample-level archive accession: 312 studies. 333 studies list no archive accession in their sample or assay tables and could not be read this way (this includes OSD-61, where only a series accession is cited). 4 studies have no sample table (OSD-97, 131, 158, 232); OSD-140 lists 36 samples all deleted by GEO. Within the 312, 132 samples list no accession. Studies that cite only a series (11 with E-MTAB only, 7 with PRJ only) were not matched to samples by name.")
A("- **One run per study.** 207 of the 312 studies produced no flag; that is not a clean bill. Of the 15 earlier tier-1 or tier-2 findings in studies the reading reached, the runs found 12 and missed 3 (OSD-426, 720, 391); the same rate applied elsewhere would leave about one error in five unseen, from a small number and not a measured error rate.")
A("- **What a reading pass cannot see.** A label that is wrong in the same way in NASA's record and in the original deposit, because NASA copied it faithfully (an archive that is itself wrong, as the 43 not-confirmed claims show it often is). A wrong file or run attached to a sample when the archive text for the accession NASA lists agrees with NASA's own text (OSD-720, OSD-391). A swap between samples whose descriptions read alike. Attributes the archive does not state. Errors that need the raw data, the paper's tables or the laboratory's sheets to settle (OSD-901, OSD-113, OSD-432): the archive contradicting itself leaves NASA's choice undecidable without an outside reference.")
A("- **What the checks could and could not do.** No sequence reads were read for OSD-86, OSD-350, OSD-340 (reads fetched for 38 of 52 runs gave no decision on sex), OSD-301 and others: the archive relations decide. Label-free tests did not decide OSD-14, OSD-178 (in part), OSD-295, OSD-367, OSD-432, OSD-901 and their sheets say so. Paper full text could not be read for OSD-14 (orientation of the vessels). Camera dates of only 2 of 206 photographs were read directly for OSD-120 (LP36). For OSD-565 the reason the two sets differ is unknown. Three tier-1 findings (OSD-276, OSD-128, OSD-192) and all tier-2 and tier-3 findings other than OSD-340, 255 rest on one check.")
A("- **Method.** The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. The second checks did not see the first checks' folders. The live service was compared with the 17 December copy for every study with a new verdict: no change, so nothing is ALREADY CORRECTED. NASA's local copy and the archive's text are the only references used.")
open(V + 'CONSOLIDATED.md', 'w').write('\n'.join(L) + '\n')
print('written', len(L), 'lines;', sum(len(x) for x in L), 'characters; not confirmed groups:', collections.Counter(grp(r) for r in nc))
