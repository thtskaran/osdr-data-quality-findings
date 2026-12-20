# Consolidated verification of the label-reading pass (claims LA01-LA46, LB01-LB41, LP01-LP36, second checks F1-F8 and G1-G3)

Compiled 19 December 2026 from: the reading pass itself (`README.md`, `answers/` for runs R1 to R4 and RP, `positive_controls_hidden_from_readers.csv`), the three verification folders (`verification_A/` claims LA01-LA46 from runs R1 and R2, `verification_B/` claims LB01-LB41 from R3 and R4, `verification_P/` claims LP01-LP36 from the plant run RP) and two blind second checks (`../label-second-check-x9/`, claims F1-F8, and `../label-second-check-x10/`, claims G1-G3). The second checks did not see the first checks' work. Standard and verdict words: `how-it-was-tested/PROTOCOL.md`. Form follows `../fourth-batch/CONSOLIDATED.md`. Table of every claim: `consolidated.csv` (this folder). Row lists and corrected values quoted below are in `consolidation/row_tables.md`. Paths are relative to `label-reading/` unless they start with `../`. The work was done with Argus (argus.obvix.io), an AI-assisted research tool, under the written protocol. The scripts and outputs of this document are in `consolidation/checks/` (`l1_build_csv.py`, `l2_reconcile.py`, `l2b_contrasts.py`, `l3_totals.py`, `l4_row_tables.py`, `l5_make_md.py`, each with its `.out`); they read NASA's local copy of 17 December and the tables the checks saved; no requests were made to outside services.

Tier: 1 = a sample is in the wrong group or condition, or a processed result is built on a wrong value; 2 = a wrong value a careful user would trip over; 3 = cosmetic or internal inconsistency. It was applied as in the earlier batches. Where a study has no NASA processed table, a factor value that puts a sample in the wrong level of the study's main design factor is still tier 1 (precedent OSD-532, second-batch N01), and the table says in its own column whether any NASA processed result is built on it. A wrong data file inside one group is tier 2 (A09, A10); a wrong value that only splits a group of biologically identical samples is tier 2; dates, accessions, strain and organism text are tier 2 or 3. Where I changed a check's tier, section (vii) item 10 says so and why. Where a claim has a second check, FINAL is CONFIRMED only if the first check and the second check both confirmed it; where it has none, the table says single check.

## (i) What was read, how the runs were tested, totals

**What was read.** Runs compared, row by row, NASA's description of each sample (every factor value, characteristic, parameter and comment) with the archive's own record of the same sample (GEO, BioSample, ENA text) wherever NASA lists an archive accession for the sample. 312 studies and 10,208 samples were read: 266 non-plant studies (8,917 samples) in four batches R1 to R4 and 46 plant studies (1,291 samples) by the plant run RP. One run read each study, every row. The runs were given the instructions described in `further-findings/evidence/README.md` (section: The label reading) and the side-by-side tables, not the list of known findings.

| Run | Studies read | Samples read | Studies with at least one flag | Flag rows | of which sure / probable / guess |
|---|---|---|---|---|---|
| R1 | 62 | 2,230 | 21 | 61 | 40 / 16 / 5 |
| R2 | 68 | 2,229 | 24 | 38 | 17 / 14 / 7 |
| R3 | 68 | 2,228 | 22 | 34 | 17 / 15 / 2 |
| R4 | 68 | 2,230 | 13 | 55 | 41 / 14 / 0 |
| RP | 46 | 1,291 | 25 | 41 | 34 / 5 / 2 |
| All | 312 | 10,208 | 105 | 229 | 149 / 64 / 16 |

The 229 flag rows became 122 claims: LA01-LA46 (45 sheets, LA38 unused; one sheet per flagged study of R1 and R2), LB01-LB41 (89 run rows of R3 and R4 in 35 studies), LP01-LP35 (41 run rows of RP in 25 studies) and LP36, an item the plant first check found on the way. Every claim was tested by a check from NASA's local copy (17 December), the live service (19 December: the ISA files of every study with a new verdict were identical to the local copy, so no claim is ALREADY CORRECTED), the archive records, the papers and, where useful, label-free tests on NASA's processed values. The serious findings had a blind second check: 8 non-plant claims (F1-F8) and 3 plant claims (G1-G3). Eight further items (LX01 to LX08, in `consolidated.csv`) come from the second checks, except LX08, which is a side finding in a first check's sheet.

**How the runs were tested.** Three known errors were hidden, unmarked, in the runs' batches (`positive_controls_hidden_from_readers.csv`):

| Known error | Batch | What a run should see | Found? |
|---|---|---|---|
| OSD-289 (second-batch N04) | R1 | the six MHU-2 flight samples have microgravity and 1g labels exchanged against the BioSample titles | Yes: R1 gave a pattern row and six contradiction rows, all `sure` (SAMD00185347 to 352) |
| OSD-532 (second-batch N01) | R2 | one flown animal (MHU1_MG6, GSM6594654) recorded as 1G on Earth, GEO says microgravity | Yes: R2 flagged it `sure`, 1 of 17 (and added a strain difference for 5 ground controls, LA20) |
| OSD-416 | RP | four ground-control root samples (GSM3330770 to 773) labelled leaf; every other field says roots. This is finding C7 of the 18 December report, so it is a known error and not a new one | Yes: RP flagged all four, `sure`, 4 of 48 |

A fourth, weaker case (OSD-217, report A1) was also in RP's batch; RP flagged 12 of 24 rows, but its reading of the RNA-seq half pointed the wrong way (the reads decide it; LP22). The runs were not told which studies were known cases.

**Already-confirmed errors re-found unprompted.** 17 studies with an error confirmed in the 18 December report or the second to fourth batches were re-found, each recognised by its check as known: OSD-3 (T01), 29 (A03), 289 (N04), 455 (A04), 825 (A06), 871 (A07), 532 (N01, the MG6 row), 288 (A08, the extract-name pattern), and from the plant run OSD-416 (C7), 44 (C8), 436 (C10), 434 (A18), 147 (TP11), 205 (TP10), 217 (A1), 476 (TP02), 510 (TP03). Counting only the findings of tier 1 or 2 from the second to fourth batches that sit in a study the reading could reach (a table exists): 15 such findings (OSD-3, 29, 289, 455, 476, 510, 532, 825, 871, 217, 205, 147, 426, 720, 391); the runs re-found 12 and did not flag 3: OSD-426 (one library is not mouse RNA: not a label against an archive text), OSD-720 and OSD-391 (the run attached to a sample is another sample's; the archive text for the accession NASA lists agrees with NASA). One run per study read these 15 studies; the miss rate is 3 of 15, from a small number.

**Totals, the 122 claims, FINAL verdict by tier** (the eight items LX01 to LX08 are counted separately below).

| FINAL verdict | Tier 1 | Tier 2 | Tier 3 | No tier | Total |
|---|---|---|---|---|---|
| CONFIRMED | 11 | 17 | 12 | 0 | 40 |
| CONFIRMED IN PART | 1 | 5 | 9 | 0 | 15 |
| KNOWN (re-found, not counted) | 0 | 0 | 0 | 15 | 15 |
| NOT CONFIRMED | 0 | 0 | 0 | 43 | 43 |
| CANNOT DETERMINE | 0 | 0 | 1 | 8 | 9 |
| All | 12 | 22 | 22 | 66 | 122 |

Notes on the counts.
- By sheet series: LA (45): CONFIRMED 10, in part 10, known 4, not confirmed 15, cannot determine 6. LB (41): 16, 3, 2, 17, 3. LP (36): 14, 2, 9, 11, 0.
- CONFIRMED tier 1 (11, all new): OSD-14 (LA02), OSD-276 (LA03), OSD-128 (LA04), OSD-86 (LB01), OSD-280 (LB02), OSD-178 (LB05), OSD-350 (LB07), OSD-936 (LB10), OSD-192 (LB27), OSD-301 (LP01), OSD-531 (LP02). Eight have a second check; OSD-276, 128 and 192 are single checks, and the tier of those three was raised in this consolidation (item 10). OSD-565 (LP17) is tier 1 but CONFIRMED IN PART, so it is not in the 11.
- LB20 (OSD-29) and LB21 (OSD-455) were CONFIRMED by their check but are the fourth-batch findings A03 and A04 re-found, so FINAL is KNOWN and they are not counted again. That is why the checks' own tallies of CONFIRMED (42) are two higher than the 40 here.
- The eight further items: CONFIRMED, single check, tier 3: LX01 (OSD-280 two free-text timepoints), LX02 (OSD-565 one comment cell), LX08 (OSD-304 study title); UNVERIFIED: LX03 (OSD-565 lane statement), LX05 (OSD-936 sample 1g_2), LX06 (OSD-350 two extra runs in ENA); not an error of NASA: LX04 (BioSample coordinates), LX07 (OSD-301 archive remarks).
- **Confirmed new findings of the label reading, strict CONFIRMED only (as the earlier batches counted):** 43 = tier 1: 11, tier 2: 17, tier 3: 15 (the 40 claims plus LX01, LX02, LX08). Confirmed in part: 15 (1 tier 1, 5 tier 2, 9 tier 3).
- New confirmed findings sit in 37 studies; 28 at tier 1 or 2, 11 at tier 1. Four of the 37 studies already had a confirmed finding of another fault (OSD-455 LB22, OSD-476 LP24, OSD-147 LP20, OSD-510 LP26); the others are studies with no earlier finding.

**The 11 second checks against the first checks.**

| first | second | study | first verdict (tier) | second verdict (tier) | FINAL (tier) | difference |
|---|---|---|---|---|---|---|
| LB01 | F1 | OSD-86 | CONFIRMED (1) | CONFIRMED (1) | CONFIRMED (1) | none |
| LB02 | F2 | OSD-280 | CONFIRMED (1), 3 rows | CONFIRMED (1 for 3 rows, 3 for 2 rows) | CONFIRMED (1); LX01 (3) | the second added two free-text rows (item 3) |
| LB07 | F3 | OSD-350 | CONFIRMED (1) | CONFIRMED (1) | CONFIRMED (1) | wording of the starting statement: fungi, not bacteria (item 4) |
| LB10 | F4 | OSD-936 | CONFIRMED (1) | CONFIRMED (1) | CONFIRMED (1) | second counted 8 of 20 contrasts; recomputed: 8 of 20 |
| LB05 | F5 | OSD-178 | CONFIRMED (1), confidence medium | CONFIRMED (1), confidence high | CONFIRMED (1) | confidence only (item 2) |
| LA02 | F6 | OSD-14 | CONFIRMED (1), direction medium | CONFIRMED (1), labels high, hardware medium | CONFIRMED (1) | what is certain (item 1) |
| LA01 | F7 | OSD-340 | CONFIRMED (2) | CONFIRMED (1) | CONFIRMED (2) | tier (item 5) |
| LA05 | F8 | OSD-255 | CONFIRMED (2) | CONFIRMED (2) | CONFIRMED (2) | species of the wrong GEO records (item 8) |
| LP01 | G1 | OSD-301 | CONFIRMED (1) | CONFIRMED (1) | CONFIRMED (1) | organism named in the second starting statement (item 6) |
| LP02 | G2 | OSD-531 | CONFIRMED (1) | CONFIRMED (1) | CONFIRMED (1) | none |
| LP17 | G3 | OSD-565 | CONFIRMED IN PART (1) | CONFIRMED (1) | CONFIRMED IN PART (1) | what the fault is; gene counts (item 7) |

None of the 11 second checks contradicts a first check on a fact. The differences are in tier (one), in confidence (two), in scope (two) and in wording or counts that come from different methods (three).

## (ii) Confirmed, tier 1: new findings (11)

Each block gives what the record says; what it should say; how we know; how many; what it does to an analysis; the five-minute check and the exact correction. Eight have a second check; OSD-276, OSD-128 and OSD-192 are single checks and are marked. The row lists and the long corrections (OSD-350, OSD-340) are in `consolidation/row_tables.md`.

### LB01. OSD-86 (human lymphoblastoid cells, simulated microgravity, DIP-seq, GSE65477): the sequencing runs of two groups are exchanged

1. **What the record says.** `a_OSD-86_dna-methylation-profiling_dip-seq_illumina.txt` lists, for sample controlMe (1G by HARV, 5-mC antibody), runs SRR1781973 and SRR1781974, and for microgHm (uG by HARV, 5-hmC antibody) SRR1781975 and SRR1781976. The other two samples (controlHm SRR1781971, 972; microgMe SRR1781977, 978) are listed as the archive has them.
2. **What it should say.** controlMe: SRR1781975, SRR1781976; microgHm: SRR1781973, SRR1781974.
3. **How we know.** ENA (PRJNA274134), GEO and BioSample agree with each other: SRR1781973 and 974 belong to GSM1598201 (title microgHm, antibody 5-hmC), SRR1781975 and 976 to GSM1598202 (controlMe, 5-mC). NASA lists the runs in the order of its own sample table, the archive's runs run in a different order. The second check found the same four runs. Reads were not read; the archive side rests on three agreeing archive records.
4. **How many.** 4 of 8 runs; 2 of 4 samples (the other two are right).
5. **What it does to an analysis.** The study holds 16 raw FASTQ files and no processed table. Anyone taking NASA's controlMe files gets the microgravity 5-hmC reads and the reverse; both the group (1 g or microgravity) and the antibody are wrong for those two samples, so the 1 g against microgravity comparison within each antibody is wrong for both antibodies. No NASA processed result is built on it. Who is wrong: NASA's assay table; the archive is consistent.

Five-minute check: In the assay table, the Raw Data File cells of controlMe and microgHm; compare with ENA run table PRJNA274134, columns run_accession and sample_title.

Exact correction: swap the two Raw Data File entries (SRR1781973/974 and SRR1781975/976) between the rows controlMe and microgHm. Nothing else changes.

### LA02. OSD-14 (Pseudomonas aeruginosa PAO1 in a rotating wall vessel, GSE16970): the gravity labels of the vessel arrays are the reverse of the depositors'

1. **What the record says.** `s_OSD-14.txt` and the SampleTable: GSM424829-31 (Paer_PA01_cells_RWV-H_Rep1-3) are "uG by RWV"; GSM424832-33 (RWV-V_Rep1-2) are "1G by RWV"; the three RPM arrays (GSM424834-36) are "uG by random positioning machine". In OSD-15 NASA labels the same two arrays GSM424832-33 "uG by rotating wall vessel".
2. **What it should say.** GSM424829-31 (horizontal): 1G by RWV (normal gravity); GSM424832-33 (vertical): uG by RWV (low-shear modelled microgravity).
3. **How we know.** GEO writes it in four fields of every record (title, source, characteristic, protocol): horizontal = normal gravity (NG), vertical = LSMMG. NASA's own OSD-15 labels the vertical arrays uG, so NASA's two studies disagree about the same two arrays. Certain: the contradiction with the depositors and with OSD-15. Medium: that the depositors' words are the hardware truth (neither run could read the paper's orientation sentence) and the direction of the expression effects (label-free tests lean the depositors' way but do not decide; section vii item 1).
4. **How many.** 5 of 8 arrays (3 horizontal, 2 vertical); the 3 RPM arrays are not affected.
5. **What it does to an analysis.** NASA's SampleTable groups and the contrasts (1G by RWV against uG by RWV, and each against RPM) are built on these labels, so if the depositors are right the sign of the RWV effect is reversed in every contrast that involves the vessel arrays. Who is wrong: NASA's factor assignment in OSD-14.

Five-minute check: open `s_OSD-14.txt` and `s_OSD-15.txt`: GSM424832 is 1G in one and uG in the other. Open GEO GSM424829: "normal gravity ... horizontal position (NG)".

Exact correction: relabel the five rows as above in `s_OSD-14.txt`, the SampleTable and the contrasts, and regenerate the differential-expression tables (their sign flips). If NASA prefers to leave the labels, a note that OSD-14 and OSD-15 label GSM424832-33 differently, and that the depositors' record says the opposite, is the minimum.

### LB05. OSD-178 (human IMR90 cells, bystander time course after alpha-particle irradiation, E-GEOD-21059): one array is in the direct group instead of the bystander group

1. **What the record says.** `s_OSD-178.txt`: GSM526647 has Radiation Distance "directly irradiated (outer dish)", time 4 hour. NASA's SampleTable puts it in "He-4 ion radiation & directly irradiated (outer dish) & 4 hour" with GSM526642-645 (5 samples); "bystander (inner dish) & 4 hour" holds only GSM526646, 648, 649 (3 samples). Every other time point has 4 and 4.
2. **What it should say.** Radiation Distance "bystander (inner dish)" for GSM526647.
3. **How we know.** GEO GSM526647: title "IMR90 4 h bystander rep2", source "Lung fibroblast, bystander, 4.0 hr, rep2", treatment "bystander"; the series numbers GSM526642-645 direct, 646-649 bystander, 650-653 control. 72 of 72 rows compared; this is the only mismatch. A p53-response score from NASA's normalised table puts GSM526647 with the non-direct samples (second check: 15 genes, score -0.05 against 0.79 to 1.06 for the four direct arrays; method error at 4 h 0 of 12). The tests cannot separate bystander from sham, so "bystander" rests on the GEO label and numbering.
4. **How many.** 1 of 72 rows.
5. **What it does to an analysis.** NASA's processed groups have 5 direct and 3 bystander arrays at 4 h; 66 of the 306 listed contrasts involve one of those two groups (34 each, 2 between them; recomputed in `consolidation/checks/l2b_contrasts.out`). The wrong member dilutes the direct 4 h response and removes a replicate from the bystander group. Who is wrong: NASA's sample table.

Five-minute check: open `s_OSD-178.txt`, row GSM526647 (outer dish, 4), and GEO GSM526647 (title: bystander rep2); count the 4 h groups in the SampleTable: 5 and 3.

Exact correction: set Factor Value[Radiation Distance] of GSM526647 to "bystander (inner dish)" and regenerate the SampleTable, run sheet, contrasts and differential-expression tables for the 4 h groups.

### LB07. OSD-350 (30 fungal isolates from the ISS and a cargo capsule, genome sequencing): 27 of 30 strain names carry another isolate's BioSample, run and assembly

1. **What the record says.** `s_OSD-350.txt` and the assay table: for 27 of the 30 strain names the BioSample (SAMN), run (SRR) and assembly (GCA) belong, in the archive, to another strain. Example: IIF6SW-F2 (Aspergillus unguis) lists SAMN16361139, SRR12819680, which are strain IF2SG-B2, Penicillium chrysogenum. Three rows are right (F3-1F3-F, IF2SW-F5, IIF7SW-F2).
2. **What it should say.** for each name the SAMN, SRR and GCA whose archive strain equals the name: 27-row table in `consolidation/row_tables.md` (also `verification_B/checks/lb_350_correction_table.csv`).
3. **How we know.** In the archive the BioSample, run and assembly of one isolate agree on strain and species for 30 of 30 (ENA, NCBI Datasets). The depositors' paper (Table 1, Microbiol Resour Announc 2021) gives the same strain-to-run relation as the archive for 30 of 30 and the same species as NASA's name for 30 of 30, so NASA's strain and species are right as a pair and the accessions are shifted (a rank-order pairing, probably). The second check found the same 27 and the same 15.
4. **How many.** 27 of 30 rows; in 15 of the 27 the attached genome is of another species than NASA's organism for the row (4 rows labelled P. chrysogenum have a P. camemberti genome, 3 the reverse, IIF6SW-F2 labelled A. unguis has a P. chrysogenum genome, and so on); the other 12 are other strains of the same species.
5. **What it does to an analysis.** The study has no processed table. Any per-strain analysis (assembly statistics, species identification, gene content, isolation site) is attached to the wrong strain name for 27 of 30 and to the wrong species for 15. Who is wrong: NASA's assay and sample tables.

Five-minute check: open BioSample SAMN16361139: strain IF2SG-B2 (Penicillium chrysogenum), while NASA's row IIF6SW-F2 lists it; open Table 1 of the paper (PMC8104057): IIF6SW-F2 is SRR12819688, an Aspergillus unguis.

Exact correction: re-key SAMN, SRR and GCA (and the columns derived from the assembly, such as genus) by strain name as in the table. ENA lists two further runs (SRR12825363, SRR12825367) that NASA does not list: not resolved (LX06).

### LB10. OSD-936 (human HEK293 cells, gravitational and mechanical forces, RNA-seq and Ribo-seq): a laminin-coated sample is recorded as non-coated

1. **What the record says.** `s_OSD-936.txt`: sample s-microg_1h_laminin has Factor Value[Coating] "Non-coated"; the 24 h laminin sample and the two 1 g laminin samples are "Laminin coated".
2. **What it should say.** "Laminin coated" for s-microg_1h_laminin.
3. **How we know.** NASA's own sample name, GEO's title (RNA_s-microg_1h_laminin) and GEO's treatment ("with laminin-coating") agree; the same condition at 24 h is coded laminin.
4. **How many.** 1 of 16 samples.
5. **What it does to an analysis.** NASA's ground SampleTable puts it with s-microg_1h in "uG by random positioning machine, 1 hour, Non-coated", and no "1 hour, Laminin coated" group exists; 8 of the 20 ground contrasts use the mixed group (recomputed). Who is wrong: NASA's sample table.

Five-minute check: open the sample table: the sample name contains "laminin" and Coating says Non-coated.

Exact correction: set Coating to "Laminin coated" for s-microg_1h_laminin; regenerate the SampleTable, run sheet and the ground contrasts.

### LB02. OSD-280 (astronaut saliva, 16S, PRJNA539937): three in-flight samples are labelled pre-flight

1. **What the record says.** `s_OSD-280.txt`: SRR8985925, SRR8985945 and SRR8985898 (Source Name R-14; NASA's own timepoint text "14 days before return") have Factor Value[Time] "pre-flight"; the fourth R-14 sample, SRR8985928, is "during flight".
2. **What it should say.** Factor Value[Time] "during flight" for the three.
3. **How we know.** BioSamples SAMN11515304, 313, 323: collection point "in", flight_time_ref R-14, location the International Space Station; the paper's late in-flight point is "10 days before landing" and no pre-flight point is within 60 days of launch. Cross-tab of NASA's Time factor against the archive's collection point: 88 of 91 agree. Two runs agree.
4. **How many.** 3 of 91 rows (subjects 5, 6, 7); pre-flight has 28 rows in NASA's table instead of 25, during flight 22 instead of 25. Two further rows have a wrong free-text timepoint (LX01, tier 3).
5. **What it does to an analysis.** The study has no NASA processed group comparison (amplicon counts and taxonomy only); anyone grouping by the Time factor puts three in-flight samples into the baseline. Tier 1 by the OSD-532 precedent (the first check notes a stricter reading would give 2). Who is wrong: NASA's Time factor.

Five-minute check: filter `s_OSD-280.txt` for Source Name R-14: four rows, three say pre-flight, one during flight; open BioSample SAMN11515304.

Exact correction: set Factor Value[Time] to "during flight" for SRR8985925, SRR8985945, SRR8985898 (rows in `consolidation/row_tables.md`).

### LP01. OSD-301 (Eruca sativa seeds, "Rocket Science", PRJNA606141): the Treatment factor is exchanged on all 18 rows

1. **What the record says.** `s_OSD-301.txt`: the nine `_noCAAT_` rows (Source Name "Eruca sativa dry seeds ...") have Factor Value[Treatment] "CAAT"; the nine `_CAAT_` rows ("... CAAT 15d seeds ...") have "Dry". The same values come from NASA's second interface (biodata API).
2. **What it should say.** "Dry" on the nine `_noCAAT_` rows and "CAAT" on the nine `_CAAT_` rows.
3. **How we know.** NASA's own Sample Name, Source Name and raw file name agree with ENA's experiment titles, the library names (`_ds_`, `_15d_`) and the two BioSamples (SAMN14086239 dry seed, age 3 d; SAMN14086240 CAAT 15 d). The factor alone disagrees, in all 18 rows; the Spaceflight factor agrees 18 of 18. Two runs agree.
4. **How many.** 18 of 18 rows.
5. **What it does to an analysis.** NASA holds raw reads only for this study (36 files and the ISA zip), so no NASA result is built on it; anyone or any later processing that groups by the factor exchanges dry and aged seeds. Who is wrong: NASA's metadata (factor column only); the deposit is right.

Five-minute check: open `s_OSD-301.txt`: row 1 Source Name "Eruca sativa dry seeds Earth-WS replicate 1", Treatment "CAAT".

Exact correction: exchange the two values on every row (table in `consolidation/row_tables.md`).

### LP02. OSD-531 (Arabidopsis inflorescence stems, two-colour arrays, GSE58417): all four channel-2 rows repeat channel 1's flank

1. **What the record says.** `s_OSD-531.txt` models each array as two samples ("GSMxxxx 1", Cy5; "GSMxxxx 2", Cy3) with the same flank in both rows (for example GSM1410577 1 and 2 both "Lower flanks"); the dye-swapped arrays likewise.
2. **What it should say.** GSM1410577 channel 2 and GSM1410579 channel 2: Upper flanks; GSM1410578 channel 2 and GSM1410580 channel 2: Lower flanks (Factor Value[Tissue segment] and Source Name).
3. **How we know.** GEO gives channel 1 and channel 2 of each array opposite flanks (577 and 579: ch1 lower, ch2 upper; 578 and 580 swapped). In NASA's raw files the auxin-response genes the paper reports flip sign with the dye swap (second check: 30 min, dye-corrected lower-minus-upper +1.50 log2, 17 of 19 genes, sign test p = 0.00036; first check: IAA5 +2.75 and -2.70). Under NASA's labels the flank effect cancels. The 10-minute arrays give a weak signal; the verdict rests on the 30-minute pair and on GEO's records.
4. **How many.** 4 of 8 rows (all channel-2 rows).
5. **What it does to an analysis.** Every array compares a flank with itself in NASA's labels. No NASA processed table exists. Who is wrong: NASA's metadata (channel-2 rows copied from channel 1).

Five-minute check: open `s_OSD-531.txt`: rows GSM1410577 1 and GSM1410577 2 both say "Lower flanks"; open GEO GSM1410577: channel 2 "Upper flanks at 10 min".

Exact correction: set the four channel-2 rows as above.

### LA03. OSD-276 (ISS swabs, 16S, PRJNA376404; single check): two sample locations exchanged

1. **What the record says.** `s_OSD-276.txt`: SP7 has Sample Location "STBD crew quarters air vent" and SP8 "lab aft air vent". Location is the study's only factor.
2. **What it should say.** SP7 = lab aft air vent; SP8 = STBD crew quarters air vent.
3. **How we know.** BioSample SAMN06392627 (SP7) and ENA's description of SRS2042977 say lab aft air vent, SAMN06392628 (SP8) and SRS2042975 say STBD crew quarters air vent; 13 of the other 13 samples agree. The paper's site table (Lang et al. 2017, PeerJ, PMC5827671) lists the 15 sites in an order that puts the aft lab vent seventh and the starboard crew vent eighth (an inference, not a sentence). The read counts do not separate the two assignments.
4. **How many.** 2 of 15 samples.
5. **What it does to an analysis.** Two samples sit in each other's level of the only factor. No NASA processed comparison is built on it (counts only). Tier 1 on the reading of this consolidation (item 10); the first check gave 2. Who is wrong: NASA's sample table (which of NASA and the archive copied the laboratory's sheet wrongly is not known; the sheet is not public). Confidence medium.

Five-minute check: open `s_OSD-276.txt`, find SP7; open BioSample SAMN06392627: "lab aft air vent".

Exact correction: exchange the two Sample Location values.

### LA04. OSD-128 (human cells, ionizing radiation and modelled microgravity, miRNA arrays, GSE20120; single check): the Time factor is exchanged between two samples

1. **What the record says.** `s_OSD-128.txt`: GSM502123 (Source Name 24h-1g-A) has Time 4 hour; GSM502332 (4h-mmg-A) has 24 hour. Of the 48 rows whose name carries a time, 46 agree with the factor.
2. **What it should say.** GSM502123: 24 hour; GSM502332: 4 hour.
3. **How we know.** NASA's own Source Name, the GEO title and the GEO source text ("... modelled microgravity (mmg) for 4h") agree against NASA's factor.
4. **How many.** 2 of 72 rows.
5. **What it does to an analysis.** NASA built no processed group table for this study (only the depositors' series matrix is stored), so no NASA comparison changes; anyone filtering by Time gets one 1 g 24 h sample at 4 h and one microgravity 4 h sample at 24 h. Tier 1 on the reading of this consolidation (item 10); the first check gave 2. Who is wrong: NASA's sample table.

Five-minute check: filter `s_OSD-128.txt` for GSM502123: Source Name 24h-1g-A, Time 4; GEO GSM502123 is titled 24h-1g-A.

Exact correction: exchange the two Time values.

### LB27. OSD-192 (land snail Helix lucorum, 30-day flight, RNA-seq, PRJNA400816; single check): the four sequenced control snails are recorded as the Naive group

1. **What the record says.** `s_OSD-192.txt`: "statocyst1 to 4 control 2015" have Spaceflight "Naive", Food Deprivation No, Water Deprivation No, Animal Housing Standard. NASA's own protocol text defines the Naive group as normal conditions and the Starvation group as no food or water in a crowded habitat.
2. **What it should say.** these four are the starvation group: Food Deprivation Yes, Water Deprivation Yes, Animal Housing crowded; the Spaceflight level is not "Naive".
3. **How we know.** BioSample title "starvation control group of snails", ENA sample alias "ST group" (the flight samples are "PF group"), and the paper (Frontiers Cell Neurosci 2017, PMC5672023: FPKM values for the ST group ("control" samples) and the PF-e group) agree.
4. **How many.** 4 of 12 samples.
5. **What it does to an analysis.** A user reading the factors would believe flown snails were compared with well-fed unstressed controls. No NASA processed table exists. Tier 1 on the reading of this consolidation (item 10): four of twelve samples are in the wrong level of the study's design factor; the first check gave 2. Who is wrong: NASA's factor values for the four samples.

Five-minute check: read the protocol text in `i_Investigation.txt` (ST starved) and the sample table rows "statocyst1-4 control 2015" (no deprivation); open the ENA record: "ST group".

Exact correction: set the four samples to the starvation level (Food Deprivation Yes, Water Deprivation Yes, Animal Housing crowded) and rename the level that is not Naive accordingly.

OSD-565 (LP17 / G3) is also tier 1 but CONFIRMED IN PART; its five-part statement is in section (iv).

## (iii) Confirmed, tier 2 and tier 3 (32)

"Processed" says whether a NASA processed result is built on the wrong value. "Checks" is the number of independent checks that confirmed it (single = one check; LX items = the second check only, re-read in NASA's copy where marked in the note).

| id | study | what is wrong | rows affected | correct value or action | who is wrong | tier | processed | instance of | checks |
|---|---|---|---|---|---|---|---|---|---|
| LA01 | OSD-340 | 41 of 52 sequencing runs belong, per ENA, to another animal of the same genotype, radiation and dose group; for 16 the other animal is of the other sex. Whole-exome study (not RNA-seq). | 41 of 52 exome runs (16 of the 41 carry the other sex); control row 184 dose text 1 of 52 (tier 3) | each sample with the run whose ENA sample alias and library name carry its own animal number (52-row table: ../label-second-check-x9/checks/F7_rows.csv) | NASA's assay table (runs attached by position inside each group: 48 of 52 rows reproduce a rank pairing; ENA is self-consistent) | 2 | no (no NASA processed table exists) (raw whole-exome reads only) | class of A09 (OSD-391, within-group run swap, tier 2) and A05 to A07; not an instance | 2 |
| LA05 | OSD-255 | NASA lists GEO accessions GSM3932693-GSM3932708 of an unrelated study | 16 of 16 sample accessions | GSM3832693 to GSM3832708 (NASA lists GSM3932693 to GSM3932708: each is 100,000 too high); the SRR runs, sample names and flight/ground labels are right | NASA's sample and assay tables; the wrong accession is the name of every column of the processed tables | 2 | identifiers only: processed tables carry the wrong accession in their column names; groups are right | no (not T18, which concerns eye dissection in the same study) | 2 |
| LA07 | OSD-303 | SRR11948415: organism "Thermus amyloliquefaciens"; SRR11948398: strain IIF7SG-B4 against source name IIF7SW-P1 | organism 1 of 30 (SRR11948398); duplicate Source Name 1 of 30 (tier 3) | Organism 'Bacillus amyloliquefaciens' (NASA: 'Thermus amyloliquefaciens', a name that exists in NCBI Taxonomy (taxid 1449080) but is the wrong organism for this isolate); Source Name of SRR11948398 'IIF7SG-B4' | NASA's sample table (two typing errors) | 2 | no (no NASA processed table exists) | no | single |
| LA08 | OSD-54 | Two-colour array: reference-RNA channel carries "Spaceflight" and a radiation dose | 12 of 24 rows (channel-2 reference-RNA rows) | Spaceflight 'Not Applicable' and no radiation dose on the 12 reference-channel rows | NASA's sample table (the sample's factor was copied to the reference channel) | 2 | no (no NASA processed table exists) (no group table) | no (class: OSD-396 handles this correctly) | single |
| LA35 | OSD-354 | GSM4716215 developmental stage Middle Adult v young adult; A584 post (young adult) against A584 pre (middle aged) | A584_post GSM4716101 (1 row, tier 2); C600 GSM4716215 stage cell (1 of 230, tier 3) | GSM4716101: Age 40-60 year, Middle Adult (same subject as A584); GSM4716215: developmental stage Young Adult (its Factor says 18-39) | C600: NASA's characteristic cell; A584_post: the depositor's new series, copied by NASA | 2 | no (no NASA processed table exists) | no | single |
| LA45 | OSD-1005 | GSM8954641/42: NASA "1G by random positioning machine" for the in-flight simulated-Earth-gravity samples | 2 of 23 (GSM8954641, GSM8954642) | Altered Gravity '1G by centrifugation' (the in-flight 1 g reference), not '1G by random positioning machine' | NASA's sample table | 2 | no (no NASA processed table exists) | no | single |
| LA46 | OSD-183 | Dose 0 gray on "direct irradiated bystander positive", 1 gray on "bystander negative" groups | 20 of 50 (10 DBP + 10 BN, both cell lines) | dose 1 gray for direct irradiated groups, 0 gray for bystander and controls (NASA has the doses assigned by micronucleus class) | NASA's parameter columns | 2 | no (the group table is built on the correct factor columns) | no | single |
| LB11 | OSD-279 | 17 non-station samples labelled Space Flight | 17 of 65 | Spaceflight 'Ground Control' or 'Not Applicable' for the Kourou clean-room samples and the laboratory negative controls (NASA: Space Flight; the study has only that level) | NASA's single-level factor | 2 | no (no NASA processed table exists) | no | single |
| LB12 | OSD-916 | A vivarium control 'On ISS' | 1 of 25: GSM8897234 | Euthanasia Location 'On Earth' (NASA: On ISS) for the vivarium control | NASA's value | 2 | no (no NASA processed table exists) | no (cf. N53 where NASA groups were built on the factor; not so here) | single |
| LB13 | OSD-794 | One collection date for 96 samples against 13 dates in the archive | 86 of 96 (NASA); 18 of 96 (archive) | the date given per sample in Table 1 of the paper (verification_B/checks/lb_794_dates.csv, column paper_table1_date) | NASA (one date, 06-Feb-2017, for all 96); the archive is also wrong for 18 | 2 | no (no NASA processed table exists) | no (class: N35, N38 dates, tier 2) | single |
| LB22 | OSD-455 | Two Day-7 controls carry 'Cesium-137 gamma radiation (0 gray)' while the other eight are 'sham-irradiated' | 2 of 248: GSM3537826, GSM3537827 | Ionizing Radiation 'sham-irradiated' (NASA: Cesium-137 gamma radiation, 0 gray) like the other eight day-7 controls | NASA's factor value | 2 | yes: a 2-sample group appears in NASA's SampleTable and in 20+ contrasts, and the day-7 control has 8 samples instead of 10 | no (distinct from A04, same study) | single |
| LB25 | OSD-302 | Collection date 15-Mar-2015 at NASA, 2015-03-04 in the archive (IIF5SW-B1, B2, B5) | 3 of 19: IIF5SW-B1, B2, B5 | 2015-05-15 (NASA: 15-Mar-2015; the archive says 2015-03-04, also wrong) | both NASA and the archive (3 rows each) | 2 | no (no NASA processed table exists) | no (class: N38 dates) | single |
| LB26 | OSD-295 | Strain C57BL/6NCrl at NASA, C57BL/6J in the archive | 36 of 36 | Strain C57BL/6J (NIA rodent colony at Charles River) (NASA: C57BL/6NCrl) | NASA's value, probably inferred from 'Charles River' | 2 | no (no NASA processed table exists) | no | single |
| LP07 | OSD-120 | Flight PhyD dark Rep3 sample also carries ground WS accession GSM2493773 through an assay table | 1 of 90 image rows (..._GSM2493794_Day13) | its own image2.jpg, as NASA's curation sheet has it | NASA's image assay table | 2 | no (image table not used by RNA-seq processing) | no | single |
| LP15 | OSD-625 | One wild-type ground control has genotype level Col-0 instead of Wild Type | 1 of 16: SRS13753913 | Factor Value[Genotype] 'Wild Type' (NASA: Col-0, which splits the group) | NASA's metadata | 2 | no (no NASA processed table exists) | no | single |
| LP16 | OSD-210 | Two beam-irradiated mutants described as M0 generation of ANT (balloon) plants; archive says M1 generation of BNL plants | 2 of 5: GSM3426326, 327 | genotype text: Mutant #4 / #5, from the M1 generation of BNL plants (NASA describes balloon (ANT, M0) plants) | NASA's genotype text | 2 | no (no NASA processed table exists) | no | single |
| LP24 | OSD-476 | 16 plants: archive source says 20 day-old, characteristics 21; NASA follows 21 | 16 of 20 | Age at sample harvest 20 day (NASA: 21 day on 16 rows; the paper says harvest on day 20) | the original deposit (GEO characteristic) copied by NASA | 2 | no (age is not a factor) | no (new item in a study with TP02) | single |
| LB06 | OSD-178 | NASA comment text says '0.5 hr' on 21 samples whose time is 1 to 24 h | 21 of 72 (the run counted 20) | the comment text on rows whose time is 1 to 24 h: replace by the row's own time (NASA: "0.5 hr") | NASA's copied comment text | 3 | no | no | single |
| LB28 | OSD-192 | Sample names of two flight snails exchanged against the archive experiment titles | 2 of 12 | exchange the two flight-snail sample names (or the two runs) | NASA probably; which side is undetermined | 3 | no | no | single |
| LB29 | OSD-294 | Sample K28 at NASA, K18 in the archive | 1 of 30 | Source Name K18 (NASA: K28) | NASA's source name (typo) | 3 | no | no | single |
| LB30 | OSD-258 | Tag FB3 at NASA (comment), FB6 in the archive | 1 of 18: GSM4066601 | comment tag [FB6] (NASA: [FB3]) | NASA's copied comment (typo) | 3 | no | no | single |
| LP05 | OSD-321 | Four ire1 flight samples have growth environment ISS Environmental Simulator | 4 of 44: GSM4486057-060 | growth environment ISS-US Laboratory, radiation source outer space (NASA: ground value) | NASA's metadata | 3 | no | no | single |
| LP06 | OSD-321 | GSM4486043 and GSM4486044 each carry the other's GSM in the assay table | 2 of 44: GSM4486043, GSM4486044 | exchange the aligned-data and RSEM file-name cells between the two rows | NASA's assay table (same group) | 3 | no | no | single |
| LP11 | OSD-427 | GSM3331071 filled down the assay table onto 47 other rows | 47 of 48 | Parameter Value[Raw Counts Data]: each row's own genes.results and isoforms.results | NASA's assay table (file names filled down) | 3 | no (count columns are distinct) | no | single |
| LP13 | OSD-193 | Eight ground controls have growth environment ISS-Columbus | 8 of 32: GSM2516743-746 and 751-754 | growth environment ISSES (NASA: ISS-Columbus) | NASA's metadata | 3 | no | no | single |
| LP14 | OSD-625 | Two elp2-5 ground controls have growth environment ISS-Columbus | 2 of 16: SRS13753918-919 | growth environment ISSES | NASA's metadata | 3 | no (no NASA processed table exists) | no | single |
| LP20 | OSD-147 | All ground controls have Environment ISS | 9 of 18 | Parameter Value[Environment]: a ground value on the 9 Ground Control rows (NASA: ISS) | NASA's metadata | 3 | no | no (not part of TP11) | single |
| LP26 | OSD-510 | Mock GSM3072338 carries gamma-irradiator parameters | 1 of 48: GSM3072338 | irradiation source and energy Not Applicable | NASA's metadata | 3 | no | earlier lead X7-NEW-2 (unverified, now confirmed) | single |
| LP36 | OSD-120 | Date Photo Taken in the image assay table disagrees with the photographs' camera dates in 88 of 89 rows | 88 of 89 image rows | Date Photo Taken from each photograph's camera date (NASA has a rising series 2014-05-07 to 2014-08-04) | NASA's image assay table | 3 | no | no (new, not a run flag) | single |
| LX01 | OSD-280 | Two samples (SRR8985910, SRR8985976, source R+18) carry the free-text timepoint "180 days after return" | 2 of 91 | Parameter Value[Sample Collection Timepoint] '18 days after return' | NASA's text cell | 3 | no | no | 2 |
| LX02 | OSD-565 | Comment[Other Sample Source Name] of GSM6604853 reads "Leaves, Q3" while its Source Name, title, description and factor say Q4 | 1 of 45 | Comment 'Leaves, Q4' | the archive's source-name typo, copied by NASA | 3 | no | no | 2 |
| LX08 | OSD-304 | NASA's study title says 'X rays'; the factor, NASA's publication title and the paper say gamma rays (Cs-137) | study title | 'Global gene expression in response to gamma rays in mice deficient in Parp1' | the deposit (series title), copied by NASA | 3 | no | no | 2 |

Five-minute checks for the tier-2 items are in the claim sheets named in `consolidated.csv`; the ones most likely to be raised: OSD-255, open GEO GSM3932693 (a macaque cell-line record) and then GSM3832693 ("Retina_Ground Control_9"); OSD-340, open the assay table row "112 - 502 - 0.1 Gy Fe +/-" (run SRR7749712) and ENA run SRR7749712 (sample 170, library 170_S15); OSD-455 (LB22), filter the day-7 controls: eight "sham-irradiated", GSM3537826 and 827 "Cesium-137 gamma radiation, 0 gray"; OSD-794, compare one collection date for 96 samples (06-Feb-2017) with Table 1 of the paper; OSD-295, strain C57BL/6NCrl in NASA and C57BL/6J in GEO for 36 of 36.

## (iv) Confirmed in part (15)

What is confirmed and what is not is in the second column; the tier applies to the confirmed part.

| id | study | confirmed / not confirmed | rows affected | correct value or action | who is wrong | tier | processed | checks |
|---|---|---|---|---|---|---|---|---|
| LP17 | OSD-565 | NASA's Treatment 1 root group pools the main Q1 roots with the KFT A-D sets the archive keeps apart // In part, per the first check: no factor value is wrong in meaning ("Treatment 1" describes either set). The second check confirmed the pooling and its effect. Both agree on every fact (section vii item 7). | 15 samples in one group of NASA's SampleTable (12 of them are not the time course's own); 4 root contrasts | give GSM6604865-76 (KFT A-D) their own factor level and regenerate the root contrasts with Treatment 1 = GSM6604838-840 only | NASA's metadata design (no factor separates the two sets), carried into NASA's processing | 1 | yes: root group Treatment 1 and its contrasts against Treatments 2 to 5 (DE gene counts 991, 1988, 2823, 729 at adjusted p below 0.05, reproduced) | 2 |
| LA15 | OSD-11 | (a) growth medium LB v M9 for GSM341670-75; (b) GSM341673-75 source "on ground" v characteristic "after exposure to space flight"; (c) reference channel rows ca // | (a) 6 of 24 samples (GSM341670-75) medium; (c) 24 channel-2 reference rows labelled flight/ground; (b) none | (a) growth medium M9 minimal medium for GSM341670-75; (c) reference rows without flight/ground label; (b) NASA 'Ground Control' is right (GEO characteristic is a copy error) | (a), (c) NASA's sample table; (b) the archive | 2 | no (no NASA processed table exists) | single |
| LA20 | OSD-532 | GSM6594654 Altered Gravity "1G on Earth" in the microgravity group (KNOWN); GSM6594655-59 strain C57BL/6NCrl v C57BL/6J (NEW) // MG6 item is the second of the three planted known errors (section i). | strain: 5 of 17 ground controls (the MG6 item, 1 of 17, is N01) | strain C57BL/6J for the five ground-control mice (NASA: C57BL/6NCrl; archive and paper: C57BL/6J) | NASA's sample table | 2 | no (no strain factor) | single |
| LA28 | OSD-524 | Offspring labelled irradiated where the parents were treated; standard-curve records in the study // | (b) 5 of 41 rows (GSM2684094-98, control DNA mixtures); (a) 18 irradiated labels | (b) the 5 standard-curve rows are not zebrafish embryos and do not belong in the non-irradiated group; (a) the irradiated label belongs to the parental generation (F0) | (b) the archive record, copied by NASA; (a) NASA's wording | 2 | no (no NASA processed table exists) | single |
| LA39 | OSD-278 | Spaceflight = Space Flight for host flies injected with bacteria that were flown // | 3 of 12 flagged (6 by the same logic) | the factor describes where the injected bacteria were grown, not the flies: a value such as 'bacteria grown in space' | NASA's use of the standard Spaceflight factor for a design where only the pathogen flew | 2 | no (no NASA processed table exists) | single |
| LB24 | OSD-311 | Collection dates: 15-Mar-15 at NASA, 2015-05-15 in the archive (and 25-Sep-18 against 2015-05-15) // | 6 of 12 certain (IIF5SW-P1 to P5, IIFCSG-B1); 2 of 12 undetermined (IF2SW-F3, FJII-L5-SW-P2) | 2015-05-15 for the six (NASA: 15-Mar-15), after confirming with the submitters | NASA for the six (certain); undetermined for the other two | 2 | no (no NASA processed table exists) | single |
| LA06 | OSD-132 | Organism names of SAMN06076679, 680, 682, 684 differ from BioSample (A. terreus v A. aff. floccosus; A. pullulans v Scedosporium; C. cladosporioides v Byssochla // Tier 3 on the reading of this consolidation (first check 2): the names were right when published; handled like OSD-306 and OSD-497 (taxonomy revised). | 4 of 8 species names (3 more are genus-level generalisations) | the depositing laboratory's later names (2021 paper): IMV 01167 Aspergillus aff. floccosus; IMV 00882 Scedosporium sp.; IMV 00293 Fusarium oxysporum; IMV 00236 and 00045 unsettled | nobody erred: NASA follows the 2017 publication, which the same laboratory later revised | 3 | no (no NASA processed table exists) | single |
| LA23 | OSD-288 | Accession mirror order (KNOWN: extract name runs in reverse); GSM ground-control strain C57BL/6NCrl v C57BL/6J (NEW) // | strain 3 of 9 ground-control spleens | C57BL/6J for the three ground controls (same mission as OSD-532) | NASA's sample table (probably from the '6CR' name) | 3 | no | single |
| LA24 | OSD-9 | NASA factor "Fe-56 ion radiation" for cells that, in the archive, were exposed to activated medium // | 3 of 6 | factor wording 'medium conditioned by Fe-56-irradiated cells' for the treated samples (NASA: Fe-56 ion radiation); the 2.5 Gy belongs to the donor cells | NASA's factor wording (the study description is right) | 3 | no | single |
| LA30 | OSD-793 | Archive splits flight animals into High 5mC and Low 5mC groups, NASA does not; ground-control library names (HCLAR v HGCISS) against NASA 23/40 day // | 16 (8 + 6) | High and Low 5mC is the depositors' grouping of flight animals by a measured outcome; NASA does not record it; ground-control library names agree 6 of 6 | omission, not a wrong value | 3 | no | single |
| LA32 | OSD-35 | GSM889562 hypergravity "3G" (NASA) against GEO description "10G"; GSM889561 NASA comment names "Space Flight" for the clinorotation sample // | 5 (2) | comment text of the clinorotation row GSM889561: Clino Rotation; hypergravity level (3G in NASA, 10G in a GEO field) cannot be determined | (1) the archive contradicts itself; (2) NASA's comment cell | 3 | no | single |
| LA42 | OSD-722 | Hatchling baseline samples labelled "Inoculated with V. fischeri / Symbiotic" at 0 hour // | 3 of 96 | baseline hatchlings (GSM7892959-61): Treatment 'None / baseline', Symbiosis aposymbiotic or not applicable | NASA's ISA (a time-zero convention applied to the baseline) | 3 | no (no NASA processed table exists) | single |
| LB31 | OSD-51 | Channel-2 reference pool of GSM370267 is 'Vastus Lateralis' at NASA, the soleus sample's pool in the archive // | 1 of 170: GSM370267 channel 2 | Soleus pool (probably; NASA: Vastus Lateralis) | NASA's tissue factor of the reference channel (probably) | 3 | no | single |
| LB32 | OSD-26 | NASA location group mixes samples the archive assigns to the ISS bag (run's reading) // | 3 of 6 rows' trimmed/filtered file names (OSD-26) | each row's own SRR file names | NASA's assay table (copy-down) | 3 | no | single |
| LP04 | OSD-321 | Four samples the archive marks not used for further data processing are ordinary members of NASA's groups // | 4 of 44 (GSM4486051, 055, 069, 072) | optional comment that the depositor did not use these four; they are ordinary replicates | nobody strictly (the depositor's note was not carried) | 3 | yes (4 groups hold 5 not 4; no different from any replicate) | single |

### LP17 / G3. OSD-565 (Arabidopsis in the KSC fixation tube, suborbital flight, GSE214377): NASA's root group "Treatment 1" pools the time course's own Q1 roots with a separate tube-reproducibility set (tier 1, confirmed in part)

1. **What the record says.** `s_OSD-565.txt` and the GLDS-558 SampleTable: 15 root samples form one group, "Plant Roots & Treatment 1": GSM6604838-840 (Source Name "Quiescent 1, Roots, Replicate 1-3") and GSM6604865-876 ("Quiescent 1, Roots, KFT A [B, C, D], Replicate 1-3"). Every other root group has 3 samples. The plate set of the same reproducibility test (GSM6604877-879) has its own level, Treatment 6.
2. **What it should say.** a factor level (or a new factor such as Experiment set) that keeps GSM6604838-840 (time course) apart from GSM6604865-876 (KFT A-D); the root contrasts against Treatment 1 regenerated with GSM6604838-840 only.
3. **How we know.** The paper (Haveman et al. 2022, Life 12:1871) says the four extra tubes were actuated "to assess the variability and reproducibility"; the depositors' result files compare the time course only with Q1R (Q1R_Q2R, Q1R_Q3R, ...) and the tubes only with each other and the plate. NASA's group mean and standard deviation are reproduced to 5e-7 only by all 15 samples (second check). The two sets differ in 373-549 genes between the time-course tube and each of Q1A-D against 2-17 between tubes within the set (pre-registered rule met); PC1 (33% of variance) separates them; their first reads come from different instrument runs and flow cells. NASA's own differential-expression counts for root Treatment 1 against Treatments 2, 3, 4, 5 and 6 are 991, 1,988, 2,823, 729 and 105 genes at adjusted p below 0.05 (recomputed in `consolidation/checks/l2_reconcile.out`); NASA's fold changes follow the tube set (r 0.73-0.77) and not the time-course controls (0.24-0.44). Why the two sets differ (growth batch, seed stock, processing) is not known from public data.
4. **How many.** 15 samples in one group, of which 12 are not the time course's own; 4 root contrasts (Treatment 1 against 2, 3, 4, 5) affected, the contrast against 6 little (126 against 119 genes by the second check's method).
5. **What it does to an analysis.** NASA's root contrasts against Treatment 1 mostly measure the difference between two separately sequenced sample sets, not the effect of the time or of clinorotation; 80% of the reference group is from the set that none of Treatments 2 to 5 belongs to. In part: no factor value is wrong in meaning ("Treatment 1" fits either set on its own), so this is a missing factor in the design carried into NASA's processing. Who is wrong: NASA's metadata design and the processing that followed it; the archive keeps the sets apart in titles and result files.

Five-minute check: open `GLDS-558_rna_seq_SampleTable.csv`: "Plant.Roots...Treatment.1..." has 15 samples, every other root group 3; open GEO GSM6604865 (title "Quiescent 1, Roots, KFT A, Replicate 1").

Exact correction: add the separating factor and regenerate the root contrasts as above; meanwhile a note on the GLDS-558 differential-expression and SampleTable files that Roots Treatment 1 pools two separately sequenced sets. See item 7 of section (vii) for the gene counts to quote.

## (v) Not confirmed, one line each (43 claims)

This section matters. A contradiction between NASA's record and the original deposit is not evidence against NASA by itself: in 43 of the 122 claims (35%) the check found that NASA's value is the one the paper, the other archive fields or the rest of the record support, or that there is no error at all.

**The archive record is the wrong one: copied template text, crossed or loose description text, generic source text (19).**
- LA13 OSD-21 (8 (4+4); age 23): GEO descriptions of the ground (AEM) and flight groups appear exchanged; NASA follows the titles. Also age 65 day v 77 days (guess). Why not: the archive: two GEO description lines crossed; titles and sources agree with NASA; 65 d at launch + 12 d = 77 d.
- LA17 OSD-368 (12): NASA He-4 / 1 hour, 16 hour against archive descriptions "proton irradiated tissue model", "0 Gy-proton ... 1h ...4h". Why not: the archive description is template text (proton, 4 h, 0.1 Gy); titles agree with NASA.
- LA33 OSD-318 (23 (10)): NASA sham-irradiated for GSM3688552-61 against archive "BALB/c-Irradiated host" on every row. Why not: the archive source text is generic; sample tags agree with NASA 23 of 23.
- LA34 OSD-326 (8): NASA age at launch 9 week against GEO age 6-8 weeks. Why not: the archive (6-8 weeks); NASA's 9 weeks is the paper's age.
- LA36 OSD-369 (6): NASA He-4 / 0.5 Gy against archive description "0.1 Gy-proton irradiated". Why not: the archive description is template text.
- LB03 OSD-72 (4 of 50): Four mice BALB/c at NASA, C57BL/6 in the archive. Why not: the archive; NASA is right.
- LB15 OSD-114 (9 of 15): Archive dose text inside the descriptions does not follow the group names in 9 of 15 records. Why not: Archive description text (9 of 15 records). NASA is right.
- LB16 OSD-367 (10 of 16 (dose text), 9 of 16 (time text)): Archive descriptions say proton irradiation 0, 0.1 or 2.5 Gy and 4 h or 16 h; titles and NASA say 0 or 0.5 Gy alpha, 16 h. Why not: Archive description field. NASA follows the series design.
- LB40 OSD-356 (1 of 88): BioSample record with a plant as organism for one Vibrio sample. Why not: the deposit (BioSample SAMN10360407).
- LB04 OSD-72 (7 of 50): Seven ground controls 'non-irradiated' at NASA, 'Mixed space radiation' in the archive. Why not: the archive; NASA is right.
- LB18 OSD-73 (24 of 134 irradiated rows): Gamma at NASA, X-ray in the archive: what does the paper say?. Why not: the archive (loose label); the paper says gamma rays.
- LB19 OSD-304 (14 of 24): Gamma at NASA, X-ray in the archive: what does the paper say?. Why not: the deposit (series title and dose field); for the factor (paper: Cs-137 gamma); side item LX08.
- LB23 OSD-29 (2 of 8): Archive says gravity type microgravity for two samples NASA calls 1G centrifuge control. Why not: the archive characteristics field; (study has the known finding A03).
- LB33 OSD-30 (2 of 6): RWV Static replicates labelled 'simulated microgravity' in the archive source name. Why not: Archive source-name text.
- LB38 OSD-133 (3 of 14): Collection date for Russian day-6 ground controls. Why not: Archive attribute.
- LB39 OSD-305 (11 of 12): Archive source names count ATCC 27593 to 27603; characteristics say ATCC 27592. Why not: Archive source-name text.
- LB35 OSD-111 (2 of 18): Archive description names Bion M2 / M3 for two EDL samples. Why not: Archive description text.
- LP29 OSD-134 (1 of 33): GSM2342086 title Replica 2, description Rep3; NASA follows title. Why not: the GEO description; depositors' file names (A, B, C) support NASA's replicate number.
- LP30 OSD-136 (1 of 9): GSM2342104 title Replica 2, description Rep3; NASA follows title. Why not: the GEO description.

**The archive record is the wrong one: typos (5).**
- LA29 OSD-539 (18 (1)): GSM6238910 title letter c (lab control) but NASA Parabolic Flight. Why not: the archive (title letter typo; library numbers show NASA right).
- LA37 OSD-546 (13 (3)): GSM2696768-70 NASA "standard" medium; GEO source text "cultured in osteogenic medium". Why not: the archive source text copied from the osteogenic group.
- LB14 OSD-129 (10 of 20): Archive characteristics say 20 Gy, title and description say 2.0 Gy; NASA follows 2 Gy. Why not: Archive characteristics field (10 records). NASA is right.
- LB34 OSD-40 (2 of 12): Characteristics field names a 10-degree sample in two 20-degree records. Why not: Archive characteristics field.
- LP18 OSD-565 (1 of 45): GSM6604853 archive source name says Q3, title says Q4; NASA follows the title. Why not: the archive (GEO source name says Q3; NASA's factor, title, description and time say Q4); for the factor (see LX02 for the comment cell).

**The archive record is out of date: taxonomy revised or older name (2).**
- LA27 OSD-306 (3): NASA organism "Agrobacterium genomosp. 3" against ENA sample title "Agrobacterium tumefaciens" (1 of 3). Why not: the archive (older taxon name: genomosp. 3 is the older name of A. tomkonis).
- LB41 OSD-497 (5 of 51): Species names differ for 5 strains (and 2 'fungal sp.'). Why not: nobody (outdated name at NASA, taxonomy revised).

**By design (two-colour arrays, intended reuse, depositors' design, both descriptions true) (11).**
- LA09 OSD-20 (16): Duplicate accession: each of 8 GSM on one Ground and one Space Flight sample. Why not: nobody (by design).
- LA10 OSD-28 (4): Duplicate accession: each of 2 GSM on two NASA samples (4 of 4). Why not: nobody (by design).
- LA11 OSD-31 (20): Duplicate accession: 3 GSM shared by 20 samples with different labels. Why not: nobody (by design).
- LA12 OSD-396 (30): Duplicate accession: each of 15 GSM on two NASA samples. Why not: nobody (by design).
- LA31 OSD-15 (8 (2)): OSD-15 lists GSM424832/33, which OSD-14 lists as its own vertical RWV samples (foreign samples?). Why not: GSM424832/33 are legitimately in GSE22684 ("Two RWV samples also examined"); the real conflict is LA02.
- LB09 OSD-901 (6 of 6): Genotype C57BL6/Tg14 at NASA, DBA/Tg14 in the archive. Why not: the transgene line was bred into a DBA/2 background; both labels are true.
- LB36 OSD-342 (2 of 10): 'Maintained in microgravity at Explora BioLabs' for the 14-day recovery samples. Why not: nobody (archive wording).
- LP08 OSD-120 (72 of 90): Each light-grown GSM is the accession of 3-5 NASA imaging-day samples. Why not: nobody (imaging days of one plate share its GSM).
- LP28 OSD-144 (24 of 24): NASA Rep1-Rep4 per group are two biological replicates each on two dye-swapped arrays. Why not: nobody (biological replicate pairing kept in NASA's comment columns).
- LP32 OSD-301 (18 of 18): Nine runs per treatment share one BioSample. Why not: nobody (one BioSample per treatment is the depositors' design).
- LP35 OSD-8; OSD-45; OSD-144 (88 rows (OSD-8, 45, 144)): Same GSM on two NASA samples in two-colour arrays (Run: expected). Why not: nobody (two-colour arrays).

**Conventions and definitions (reference points, naming schemes, blank values) (6).**
- LA26 OSD-286 (8): NASA capsule CRV2/CRV1 against BioSample CRV6/CRV5. Why not: CRV1/2 are the depositors' library names of the vehicles named CRV5/6 in BioSample (a note would help).
- LA41 OSD-946 (44 (22)): NASA time "plus 64 day" against archive "after 70d Bed Rest". Why not: day 64 of a 70-day bed rest is the biopsy day.
- LP09 OSD-120 (36 of 90): Growth Time 13 day on the 36 RNA rows; archive age 11 days. Why not: 13 days agrees with the camera dates.
- LP31 OSD-301 (3 of 18): Three Earth dry-seed libraries numbered rep2-4 in library names, rep1-3 in titles; NASA follows titles. Why not: the archive contradicts itself; replicate numbering conflict inside the archive; group unaffected.
- LP33 OSD-46 (8 of 44): Eight unirradiated controls have sampling time not specified. Why not: NASA's Age factor already separates the controls.
- LP34 OSD-508 (4 of 36): Four mock samples have a blank time factor. Why not: nobody.

Of the 43, the plain cases to remember: two-colour arrays list one GEO accession on two NASA rows (the two channels; OSD-20, 28, 31, 396, 8, 45, 144); GEO description lines copied from another group or from a template (OSD-21, 368, 369, 318, 546, 367, 114); a dose or strain typed wrongly in GEO (OSD-129: 20 Gy for 2 Gy; OSD-72: strain template); and outdated taxon names (OSD-306, 497).

## (vi) Cannot determine (9 claims) and unverified items (3)

**OSD-901 (LB08) matters most.** GEO's titles for GSM8596801 to 803 say "Space-1 to Space-3" and for GSM8596804 to 806 "Ground-1 to Ground-3"; GEO's characteristics for the same records say "treatment: ground" and "treatment: space". NASA follows the characteristics (801-803 Ground Control, "cryopreserved for 6 months on earth"; 804-806 Space Flight). **If the archive's titles are right, all six samples are in the wrong group** (NASA's Ground Control and Space Flight exchanged for 6 of 6) and the sign of every contrast in the GLDS-730 SampleTable and contrasts is reversed. For the titles: the depositors' own counts table `GSE280403_RawCounts.txt.gz` has columns Space-1 to 3 that correlate with NASA's STAR counts of GSM8596801 to 803 (r 0.995 against 0.985-0.989 for the others) and Ground-1 to 3 with 804 to 806; the ENA run numbers run in the same reversed order; the paper says Fgf21 was down in Space cells (counts 0 to 11: a hint only). For the characteristics: NASA's cryopreservation parameter derives from them. These three depositor items are one laboratory's analysis chain, not independent, and no expression test can show which tubes flew (six months at -95 degrees C leaves no trace the paper itself could find). The paper reports no significant difference, so the practical damage is small either way. **What would settle it:** the laboratory's or JAXA's tube-to-sample manifest, or the paper's Table S1 or the labels of its Figure 3C heat map matched to GSM numbers.

| id | study | rows | what is unknown | what would settle it | tier if NASA is wrong |
|---|---|---|---|---|---|
| LA14 | OSD-113 | 6 of 6 (GEO description of Ground_001-003 says space flight and the reverse) | unknown | the depositors' sample sheet or a validated flight signature from another ICE-First dataset. | n/a |
| LA16 | OSD-287 | 8 libraries | unknown: one BioSample says pooled male and female; per-library sex comes from the ENA library names | the paper's methods or the authors, whether male and female pups were pooled within each library. | n/a |
| LA25 | OSD-34 | 7 of 50 | unknown: 80 h in seven GEO titles is absent from NASA factors | the depositors' sample sheet. | n/a (3 if confirmed in part) |
| LA40 | OSD-548 | 6 | unknown: 10 weeks (NASA) against 11 weeks (GEO); possibly different reference points | the depositors' methods; no paper is linked. | n/a |
| LA43 | OSD-881 | 1 of 76 (GSM9055395, F16) | unknown: sham animal, or gamma animal with a mistyped dose (GEO: gamma, 0 cGy) | the depositors' animal records. | n/a (1 if sham) |
| LA44 | OSD-998 | 8 of 20 | unknown: NASA 1 / 4 / 15 minute against file names instant / 1 min / 15 min | the depositors (no paper in the record). The order of times is the same either way. | n/a |
| LB17 | OSD-432 | 1 of 40 (GSM1848867) | unknown: rapamycin or placebo (archive title says rapamycin; source name and protocol field say placebo) | A weak signature test (59% leave-one-out) leans placebo. the depositors' sample sheet or the supplement of the Oncotarget 2015 paper. | 1 if NASA is wrong (treatment factor), 1 of 40 |
| LB37 | OSD-999 | 6 of 48 | unknown: cell line 01582 (NASA, title) or 10582 (archive characteristics) | the cell-bank record. | 3 |
| LX03 (unverified) | OSD-565 | root runs (30 files examined) | NASA protocol text says all libraries ran on one NovaSeq S4 lane; the first reads of the root runs come from three flow cells | Not re-read by me (needs ENA read headers). | n/a |
| LX05 (unverified) | OSD-936 | 1 of 16 | Sample 1g_2 is in the run sheet but not in the normalised counts or DE tables (rRNA contamination 81.7%) | Would settle it: NASA's processing log for the study. | n/a |
| LX06 (unverified) | OSD-350 | 2 runs | ENA lists 32 runs for the two projects, NASA 30 (SRR12825363 and SRR12825367 are not in NASA's table); the paper says 30 strains | Confirmed from NASA's side: neither SRR is in the 30 (l2_reconcile.out). Not resolved from the archive side. | n/a |

Also open from earlier batches and not touched here: OSD-96 and OSD-322 read counts, OSD-720 F37, OSD-61 genotype.

## (vii) Reconciliations

For each item: what the first check and the second check said, why they differ, and the statement to quote. Scripts and outputs written for this section: `consolidation/checks/l2_reconcile.py/.out`, `l2b_contrasts.py/.out`, `l4_row_tables.py/.out`; row tables in `consolidation/row_tables.md`.

**1. OSD-14: what is certain and what is medium confidence.** Certain, checked in NASA's local files and in GEO by both runs (`l2_reconcile.out`): NASA's OSD-14 labels GSM424829-31 (RWV-H) "uG by RWV" and GSM424832-33 (RWV-V) "1G by RWV"; the GEO record writes horizontal = "normal gravity (NG)" and vertical = "LSMMG" in title, source, characteristic and protocol; NASA's OSD-15 labels GSM424832-33 "uG by rotating wall vessel", so NASA's two studies disagree about the same two arrays; OSD-14's SampleTable and contrasts follow the OSD-14 labels. Medium: that the depositors' words describe the hardware as it was (the first check took them as such; the second could read only the paper's abstract, which says the RPM response was highly similar to normal gravity), and the sign of the expression effect: the RPM mean profile is nearer the horizontal arrays (first: RMSD-type distances 0.179, 0.172, 0.337 against 0.219, 0.225, 0.449; second: 0.171 against 0.271), algU is higher in the vertical arrays (first: p 0.02, n 3 against 2; second: +1.53 log2), but the 12 alginate-operon probesets are lower in the vertical arrays (12 of 12, both), and no error rate could be measured for the tests. Statement to quote: "NASA labels the same two arrays, GSM424832 and GSM424833, 1G in OSD-14 and uG in OSD-15; the depositors' GEO record calls them LSMMG, and calls GSM424829-31 normal gravity, the reverse of OSD-14." Do not quote the direction of the expression effect.

**2. OSD-178: confidence medium against high.** The same row (GSM526647), the same label, the same effect. The first check counted the label proof as three GEO fields plus the series numbering, and found its two label-free tests inconclusive (an 11-gene p53 score favoured bystander, GSM526647 -0.09 against 0.65 to 1.15 for direct; a 150-gene signature was borderline, 0.439 against a 0.39 midpoint), so it gave medium. The second check used a 15-gene p53 score with leave-one-out validation (0 of 12 errors at 4 h, 17 of 72 over all times) and found GSM526647 at -0.05 against 0.79 to 1.06, and stated that the test cannot separate bystander from sham. Both agree the test is consistent with "not directly irradiated" and that "bystander" rests on the archive label. 66 of the 306 contrasts involve the two groups: recomputed here, 34 + 34 - 2 = 66. Statement to quote: "GEO's title, source name and treatment field for GSM526647 all say bystander and the series numbers it with the bystander block; NASA says directly irradiated; a p53-response score places it with the non-directly-irradiated samples."

**3. OSD-280: three rows plus two free-text rows.** The first check (LB02) found three rows whose Time factor says pre-flight where NASA's own Source Name (R-14) and archive say in flight: SRR8985925, SRR8985945, SRR8985898. The second check (F2) confirmed those three and added two rows, SRR8985910 and SRR8985976, whose Source Name is R+18 and Time factor post-flight (both right) but whose free-text Parameter Value[Sample Collection Timepoint] says "180 days after return" (should be 18). Both were re-read in NASA's copy: the three rows read as stated, and the two free-text rows are as stated (`l2_reconcile.out`; note that ten other rows legitimately carry "180 days" for L-180 and R+180). So: 3 rows at tier 1 (CONFIRMED, two checks) and 2 rows at tier 3 (LX01, one check, re-read in this consolidation). The second check also noted that BioSample SAMN11515342 has Houston coordinates although collected in flight: the archive contradicting itself (LX04), no NASA error.

**4. OSD-350: bacteria or fungi, 27 of 30, 15 of another species.** The second check's starting statement said bacteria; the isolates are fungi (Aspergillus and Penicillium); both checks' sheets use the right organisms. Both give 27 of 30 rows with another isolate's BioSample, run and assembly (the three right: F3-1F3-F, IF2SW-F5, IIF7SW-F2). Both give 15 of 30 rows whose attached genome is a different species from NASA's organism for the row; since the three right rows trivially agree, the 15 are among the 27. First: "species of the attached run matches the archive's strain in 30 of 30 and NASA's own name in 15 of 30"; second: "species label differs for 15 of 30"; these are the same count. Statement to quote: "27 of 30 rows carry another isolate's BioSample, run and assembly; 15 of 30 carry a genome of a different species from the row's organism." Exact rows and values: `consolidation/row_tables.md`. Open: ENA lists 32 runs, NASA 30 (LX06).

**5. OSD-340: RNA-seq or whole-exome; the tier.** The second check's starting statement said RNA-seq; the study is whole-exome sequencing (NASA's assay table: Whole Exome Sequencing; ENA experiment titles "WES of heavy ion induced murine lymphoma"); both checks' counts are about exome runs and agree: 41 of 52 rows hold the run of another animal, 11 are right (one differs only by a stray semicolon in NASA's name), 16 of the 41 attach an animal of the other sex (recomputed from F7_rows.csv against NASA's Sex column: 16). In all 41 the other animal has the same genotype, radiation type and dose as NASA's row. Sex by reads could not decide (first check: 5 against 5 over the informative rows; the lymphomas' copy-number changes defeat the X-to-autosome ratio); the decision rests on ENA's library names (alias, title, library and BioSample isolate agree for 52 of 52) and on NASA's pairing being a rank pairing (48 of 52 rows reproduce sorting both lists, ENA's relation 8 of 52). **Tier.** The first check gave 2 (groups intact), the second check 1 ("tier 1 for per-animal use and tier 2 for group-level use"). By the standard: tier 1 needs a sample in the wrong group or condition, or a processed result built on a wrong value. Here (a) the factors NASA records (Genotype, Ionizing Radiation, Absorbed Radiation Dose) are the same for both animals in all 41 pairs, so no sample is in the wrong group; (b) Sex is a characteristic, not a factor; (c) NASA has no processed table for the study (raw exome reads only). The error is a wrong data file inside a group, which the earlier batches rated tier 2 (A09 OSD-391, 46 of 63 isolate runs from another isolate of the same species; A10 OSD-36) and rated tier 1 only where a row crossed a group (OSD-455's GSM3537708; OSD-720's M16). So: tier 2, with the statement that for any per-animal use (variant calls by tumour, sex or litter covariates) 41 of 52 samples are attached to another animal. Exact rows: `consolidation/row_tables.md`.

**6. OSD-301: the organism.** The second check's starting statement said Arabidopsis; the study is salad rocket, Eruca sativa (NASA's organism field: Eruca vesicaria; cultivar Miller; "Rocket Science"). Both checks use Eruca. Nothing in NASA's record is wrong about the organism (`l2_reconcile.out`: 18 of 18 rows Eruca vesicaria). The Treatment finding is the same in both: 18 of 18 rows exchanged. G1 adds archive-only remarks (library-name numbering rep2-4 against titles 1-3 for three Earth dry-seed runs; the paper says single-end, the runs are paired-end; the paper excluded "Space - dry seed replicate 2" as an outlier, SRR12079435), kept as LX07: no NASA action.

**7. OSD-565: gene counts and what the fault is.** What the fault is: both runs agree on every fact (the 15-sample group, which 12 are the tube set, that the tube set separates from the time course, that NASA's root contrasts against Treatment 1 follow the tube set). They differ only in wording: the first check called it CONFIRMED IN PART because no factor value is wrong in meaning (it is a missing factor); the second called it CONFIRMED and described it as "a fault of design encoding, not of a mistyped value". FINAL is therefore CONFIRMED IN PART (the first check did not confirm the claim as a wrong value), tier 1, and the statement to quote is the design statement of section (iv). Gene counts: these come from different statistics and do not conflict. (a) NASA's own differential-expression table, adjusted p below 0.05, root Treatment 1 against Treatments 2, 3, 4, 5, 6: 991, 1,988, 2,823, 729, 105 (first check; the same numbers were recomputed). (b) The second check's own recomputation (|log2FC| at least 1, Welch p at most 0.01, genes with mean at least 10) with the pooled 15 as reference: 840, 693, 768, 713, 126; with the time-course Q1 alone: 66, 48, 79, 70, 420; with the 12 tube-set samples alone: 1,076, 890, 962, 913, 119. (c) The first check's counts against the paper (|log2FC| above 1): NASA 508, 674, 1,306 root genes (paper 123, 183, 240), a difference of pipelines. Quote (a) as NASA's numbers and, if a size is wanted, "about ten times as many genes with the pooled reference as with the time course alone (second check's method)"; do not quote a "corrected" NASA count, none was computed with NASA's pipeline. Cause of the tube set's difference: unknown. LX02 and LX03 are small items of the same study (comment cell "Leaves, Q3" on GSM6604853, re-read in NASA's copy; one-lane statement against three flow cells in the first reads of the root runs, not re-read in this consolidation).

**8. OSD-255.** Both: all 16 accessions are exactly 100,000 too high (NASA GSM3932693 to GSM3932708; the retina samples are GSM3832693 to GSM3832708, GSE131954; SRR9158512 to 527 are right and in order); no group is wrong; the expression data are retina (first check: Rho 219,000-300,000 counts in 16 of 16). One difference of wording: the first check's sheet calls the records at the wrong numbers "mouse stem-cell single-cell data"; the second check, and the GEO organism field of all 16 records in `tables/OSD-255.csv` (`geo_organism`), say Macaca fascicularis (single-cell samples, series GSE134009/134010). Quote Macaca fascicularis. Tier 2 in both (a wrong identifier a careful user trips over; the wrong accession is also the name of every column of NASA's processed tables). The earlier T18 for OSD-255 (lens genes in three eyes, tier 3) is a different matter.

**9. OSD-86, OSD-936, OSD-531, OSD-301 rows, OSD-14 row list.** No difference between first and second checks on rows or corrections; the row lists are in section (ii) and `consolidation/row_tables.md`.

**10. Tiers.** First check, second check, this consolidation (only where they differ or I changed one):

| claim | first | second check | mine | reason |
|---|---|---|---|---|
| LA01 OSD-340 | 2 | 1 | 2 | item 5 |
| LA03 OSD-276 | 2 | - | 1 | Location is the only factor and two samples exchange levels; precedent OSD-532 (a label that puts a sample in the wrong level counts even without a NASA processed table); check A used the narrower test 'a processed comparison is affected' |
| LA04 OSD-128 | 2 | - | 1 | Time is a design factor and two samples exchange levels; same reason |
| LB27 OSD-192 | 2 | - | 1 | four of twelve samples in the wrong level of the design factor (control recorded as naive, in fact starved); same reason |
| LA06 OSD-132 | 2 | - | 3 | the names were right when published and the same laboratory later revised them; treated as OSD-306 and OSD-497 (taxonomy revised), kept as in part because the laboratory's own later paper contradicts four names |
| LB02 OSD-280 | 1 | 1 (rows), 3 (text) | 1 and 3 | rows and text separated (LX01) |
| LP17 OSD-565 | 1 | 1 | 1 | unchanged; FINAL in part |
| LA45 OSD-1005, LB12 OSD-916, LB11 OSD-279, LB22 OSD-455, LP15 OSD-625 | 2 | - | 2 | kept: the gravity level, the spaceflight factor or the group biology is right and only a hardware word, a location, a single-level factor or a naming split is wrong; no NASA group is built on the wrong value (OSD-455: a spurious 2-sample group, same biology) |

All other tiers are the checks' (see the `first_verifier_tier` and `tier` columns of `consolidated.csv`). Rule applied across these: a wrong data file inside one group is tier 2; a wrong value that puts a sample in another level of the main design factor is tier 1 whether or not NASA built a table on it; dates, accessions, identifiers, strain and organism text are tier 2; internal inconsistencies, comment cells and typographical slips are tier 3.

**11. Other points.** (a) OSD-532 and OSD-288 each carry a known part (MG6; the extract-name pattern) and a new strain part, counted in part, tier 2 and 3. (b) LP22 (OSD-217): the run's RNA-seq half pointed the wrong way, the reads decide it (report A1 stands). (c) LB20 and LB21 were confirmed by their check but are A03 and A04: counted once, in the fourth batch. (d) The first check of OSD-14 and OSD-340 used the word "new"; none of the 11 second-checked findings is an instance of an earlier finding in the same study. (e) The check B's side finding on OSD-304's study title is LX08.

## (viii) Limits

- **Coverage.** The reading could only reach studies in which NASA lists a sample-level archive accession: 312 studies. 333 studies list no archive accession in their sample or assay tables and could not be read this way (this includes OSD-61, where only a series accession is cited). 4 studies have no sample table (OSD-97, 131, 158, 232); OSD-140 lists 36 samples all deleted by GEO. Within the 312, 132 samples list no accession. Studies that cite only a series (11 with E-MTAB only, 7 with PRJ only) were not matched to samples by name.
- **One run per study.** 207 of the 312 studies produced no flag; that is not a clean bill. Of the 15 earlier tier-1 or tier-2 findings in studies the reading reached, the runs found 12 and missed 3 (OSD-426, 720, 391); the same rate applied elsewhere would leave about one error in five unseen, from a small number and not a measured error rate.
- **What a reading pass cannot see.** A label that is wrong in the same way in NASA's record and in the original deposit, because NASA copied it faithfully (an archive that is itself wrong, as the 43 not-confirmed claims show it often is). A wrong file or run attached to a sample when the archive text for the accession NASA lists agrees with NASA's own text (OSD-720, OSD-391). A swap between samples whose descriptions read alike. Attributes the archive does not state. Errors that need the raw data, the paper's tables or the laboratory's sheets to settle (OSD-901, OSD-113, OSD-432): the archive contradicting itself leaves NASA's choice undecidable without an outside reference.
- **What the checks could and could not do.** No sequence reads were read for OSD-86, OSD-350, OSD-340 (reads fetched for 38 of 52 runs gave no decision on sex), OSD-301 and others: the archive relations decide. Label-free tests did not decide OSD-14, OSD-178 (in part), OSD-295, OSD-367, OSD-432, OSD-901 and their sheets say so. Paper full text could not be read for OSD-14 (orientation of the vessels). Camera dates of only 2 of 206 photographs were read directly for OSD-120 (LP36). For OSD-565 the reason the two sets differ is unknown. Three tier-1 findings (OSD-276, OSD-128, OSD-192) and all tier-2 and tier-3 findings other than OSD-340, 255 rest on one check.
- **Method.** The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. The second checks did not see the first checks' folders. The live service was compared with the 17 December copy for every study with a new verdict: no change, so nothing is ALREADY CORRECTED. NASA's local copy and the archive's text are the only references used.
