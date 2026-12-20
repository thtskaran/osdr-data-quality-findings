import csv, collections
B="second-batch/"
rows=list(csv.DictReader(open(B+"consolidated.csv")))
byv=collections.defaultdict(list)
for r in rows: byv[r["FINAL_verdict"]].append(r)
def tier(r): return r["tier"].split(" ")[0]
def cell(s): return s.replace("|","/").replace("\n"," ")
out=[]
w=out.append
w("# Consolidated verification of the 71 second-batch candidates (N01-N71)\n")
w("Compiled 19 December 2026 from the three first checks (y1, y2, y3), the second independent check (x5) and the checks listed in section (vii). Standard and verdict words: `how-it-was-tested/PROTOCOL.md`. Table of all 71: `consolidated.csv` (same folder). Paths are relative to `second-batch/` unless they start with `data/`.\n")
w("Tier: 1 = changes which group or condition a sample belongs to, or a processed result built on a wrong value; 2 = a wrong value a careful user would trip over; 3 = cosmetic or internal inconsistency. For candidates not confirmed the tier is not given; for CANNOT DETERMINE it is the tier if the claim were true. Tiers are the checks' `tier_after_check`, except N53 (check gave 2; raised to 1 because the processed groups are built on the wrong location) and N57 (kept at 1).\n")
w("Mapping of the second check's sheets to candidates (worked out from study numbers and content): S1=N12, S2=N04, S3=N01, S4=N53, S5=N57, S6=N52, S7=N28, S8=N30, S9=N34 (part a) and N35 (part b), S10=N38, S11=N36 (part 1) and N25 (part 2), S12=N16 (weights) and N21 (run sheet). Twelve sheets cover fifteen candidates.\n")
w("## (i) Totals\n")
w("| Final verdict | Tier 1 | Tier 2 | Tier 3 | Not given | Total |\n|---|---|---|---|---|---|")
tot=0
for v in ["CONFIRMED","CONFIRMED IN PART","NOT CONFIRMED","CANNOT DETERMINE"]:
    c=collections.Counter(tier(r) for r in byv[v]); n=len(byv[v]); tot+=n
    if v=="NOT CONFIRMED": w(f"| {v} | - | - | - | {n} | {n} |")
    elif v=="CANNOT DETERMINE": w(f"| {v} (tier if true) | {c['1']} | {c['2']} | {c['3']} | 0 | {n} |")
    else: w(f"| {v} | {c['1']} | {c['2']} | {c['3']} | 0 | {n} |")
w(f"| All | | | | | {tot} |\n")
w("No candidate is ALREADY CORRECTED: every first check and x5 found the live ISA files (and, for the files they re-fetched, the processed files) byte-identical to the 17 December copies.\n")
w("Of the 55 candidates confirmed or confirmed in part, these are instances of, or overlap with, findings already in the report of 18 December: N10 (F3, same 0.66G values), N26 (F5 mechanism, new studies OSD-240 and 241), N46 (f20 = C6/F5; B1 a new instance of F5), N61 (F4; the report's F4 text already says OSD-74 and OSD-117 mix units only on zero-dose rows, which is harmless), N47 and N51 (F-family conventions, no wrong value), N52 (OSD-515 F7-F9 and V9 = A4; the rest is new), N65 (category B6). N57 is related to A6 but is a different fault. All others are new to the 42.\n")
w("## (ii) Confirmed, tier 1 (4)\n")
w("Confirmed by the first check and, where a second check exists, by it too. All four have a second check.\n")
w("""### N01. OSD-532, MHU-1 plasma cell-free RNA: one flown animal recorded as '1G on Earth'

1. **What the record says.** `s_OSD-532.txt`: MHU1_MG6 has Factor Value[Spaceflight] = Space Flight and Factor Value[Altered Gravity] = 1G on Earth. MHU1_MG1-MG5 are Space Flight with uG, MHU1_AG1-6 Space Flight with 1G by centrifugation, MHU1_GC1-5 Ground Control with 1G on Earth. 'Space Flight' with '1G on Earth' occurs on no other row.
2. **What it should say.** Altered Gravity = uG for MHU1_MG6.
3. **How we know.** GEO record GSM6594654 (the sample NASA lists as MHU1_MG6) gives the treatment as Microgravity. The tag MG means microgravity. Live ISA file identical to our copy. Evidence: `y1/claims/N01.md`, `x5/claims/S3.md` (`x5/checks/s3_a.py`, `s3_a.out`).
4. **How many.** 1 of 17 samples (1 of 6 MG animals).
5. **What it does to an analysis.** A flown microgravity animal is counted with the 1 g Earth group in a 6 / 6 / 5 design (MG, AG, GC). Anyone grouping on the Altered Gravity factor puts MG6 in the wrong group. Who is wrong: NASA's metadata.
Five-minute check: open GSM6594654 on GEO (treatment: Microgravity); open `s_OSD-532.txt`, filter Source Name MHU1_MG*; MG6 alone differs.
""")
w("""### N04. OSD-289, MHU-1 and MHU-2 thymus: tag F10 twice, and the six MHU-2 flight samples have their microgravity and artificial-1g labels exchanged

1. **What the record says.** `s_OSD-289.txt`, MHU-2 flight rows: MHU2_F4 / F5 / F10 carry sample IDs SAMD00185347 / 348 / 349 and Altered Gravity '1G by centrifugation'; MHU2_F1 / F2 / F10 carry SAMD00185350 / 351 / 352 and 'uG'. Tag MHU2_F10 is therefore on two rows with different gravity groups.
2. **What it should say.** SAMD00185347-349 are the microgravity group (uG); SAMD00185350-352 are the 1G-by-centrifugation group. Which of the two F10 rows is the real F10 cannot be told from public data (the tsukuba laboratory that deposited the data could say).
3. **How we know.** The DDBJ deposit (project PRJDB8770) titles SAMD00185347-349 'mg' (microgravity) and 350-352 'ag'. Two independent readouts of NASA's own expression table agree with the deposit and not with NASA's labels: histone and cell-cycle gene scores (NASA '1G' triple lowest, as the MHU-1 microgravity group is) and projection on the MHU-1 MG-minus-AG axis (NASA '1G' triple ranks 1 of 20 partitions for microgravity-likeness). The second check tied the raw-file checksums of NASA's FLT_1G files to the DDBJ 'mg' runs. Limit: 3 v 3. Evidence: `y1/claims/N04.md` (`y1/checks/n04_thymus.py`, `.out`), `x5/claims/S2.md` (`x5/checks/s2_a_md5.out`, `s2_b_expr.out`, `s2_c_control.out`).
4. **How many.** F10: 2 rows. Labels: 6 of 6 MHU-2 flight thymus samples.
5. **What it does to an analysis.** Every microgravity v artificial-gravity contrast in OSD-289 (and the derived SampleTable, contrasts and differential-expression tables) has its sign reversed for MHU-2; one thymus sample cannot be tied to an animal. Who is wrong: NASA's metadata.
Five-minute check: filter Source Name = MHU2_F10 in `s_OSD-289.txt` (two rows); compare `Comment[Original Submitted Sample Name]` SAMD00185347-352 with the DDBJ sample titles.
""")
w("""### N12. OSD-702, RR-1 quadriceps tendon (atomic force microscopy): flight and ground labels contradict the animal

1. **What the record says.** `s_OSD-702.txt`, Factor Value[Spaceflight]: all five rows of M24 (M24QUL2_Trial5_1..5) are Ground Control; M25QUL2_Trial6_1 is Ground Control (its other four rows Space Flight); M34QUL2_Trial3_1 and M40QUL2_Trial6_1 are Space Flight (their other four rows Ground Control).
2. **What it should say.** M24 (5 rows) and M25_1: Space Flight. M34_1 and M40_1: Ground Control.
3. **How we know.** The depositor's own files in the study: `LSDS-99_Atomic_Force_Microscopy_Vial Naming.xlsx` (column F, Tendon Group) and `..._Master Data Sheet.xlsx` (sheet 'Sensitivity Calculations', column 'GC or SF', joined to NASA's rows by trial and micrograph number). The two sheets agree with each other and differ from NASA's table in exactly 8 of 38 rows; the other 30 agree. Evidence: `y1/claims/N12.md` (`y1/checks/n12_xlsx.py`, `n12b_groups.py`, `n12c_join.py`), `x5/claims/S1.md` (`x5/checks/s1_b.py`, `s1_b.out`).
4. **How many.** 8 of 38 sample rows; 4 of 7 animals.
5. **What it does to an analysis.** NASA's table shows 2 clean flight animals (M29, M30) and counts M24 as ground; correctly there are 4 flight animals (M24, M25, M29, M30) and 3 ground (M34, M39, M40). Any flight v ground comparison of tendon mechanics is built on the wrong groups for 4 animals. Who is wrong: NASA's metadata (curation step); the depositor's sheets are consistent.
Five-minute check: in `s_OSD-702.txt` sort by Source Name and read the Spaceflight factor for M24, M25, M34, M40; compare with the vial-naming workbook in the study files.
""")
w("""### N53. OSD-561 (cerebellum) and OSD-562 (hippocampus), RRRM-2: Euthanasia Location wrong for eight rows, and NASA's groups built on it

1. **What the record says.** Factor Value[Euthanasia Location]: in `s_OSD-561.txt` the five old ISS-T flight animals FO11, FO12, FO13, FO15, FO18 read 'On Earth'. In `s_OSD-562.txt` FO18 and FY10 (ISS-T flight) read 'On Earth' and ground control GO20 reads 'On ISS'.
2. **What it should say.** OSD-561: FO11, FO12, FO13, FO15, FO18 'On ISS'. OSD-562: FO18 and FY10 'On ISS'; GO20 'On Earth'.
3. **How we know.** The same animals (same Source Name) are 'On ISS' in OSD-562, 580 and 771 for the other ISS-T flight animals; the protocol text of OSD-561 and 562 says every ISS-T brain was dissected fresh on the station; FO18 and FY10 were killed on the same days as neighbours recorded 'On ISS'; ground controls are on Earth by definition. The processed groups follow the wrong values: recomputing NASA's log2 fold-change columns with the recorded groups gives |Spearman| 0.86-0.98 (62 contrasts). FO11 is in the sample table but not in NASA's processed data (26 columns in GLDS-556). Evidence: `y3/claims/N53.md` (`y3/checks/n53_n57_groups_and_effect.py`, `.out`, `n53_logfc_vs_groups_OSD-561.csv`, `-562.csv`), `x5/claims/S4.md` (`x5/checks/s4_561_groups.csv`, `s4_561.out`, `s4b_561_29.out`). Second-check limit: its recomputation was done for OSD-561 only.
4. **How many.** 8 rows in the two sample tables (OSD-561: 5; OSD-562: 3); 7 processed samples (4 of 26 in GLDS-556; 3 of 27 in GLDS-557).
5. **What it does to an analysis.** In OSD-561 the group '29 week Space Flight On Earth' holds 7 samples: 4 ISS-T animals killed in orbit and 3 live-return animals; no '29 week Space Flight On ISS' group exists, so the intended ISS-T flight v ISS-T ground comparison (4 v 3) is absent. In OSD-562 six of seven groups are mis-built and one group has a single animal (GO20). Gene lists are small either way (0-11 genes per affected NASA contrast); what changes is what the groups mean. Who is wrong: NASA's metadata and NASA's processing (which followed it).
Five-minute check: open `s_OSD-561.txt` and `s_OSD-580.txt`; compare Euthanasia Location for FO11-FO18 (same Source Name RRRM-2_FL_ISS_nn).
""")
w("## (iii) Confirmed, tier 2 and tier 3\n")
w("| id | studies | what is wrong | rows affected | correct value | who is wrong | tier | instance of |\n|---|---|---|---|---|---|---|---|")
for r in byv["CONFIRMED"]:
    if tier(r) in ("2","3"):
        w(f"| {r['id']} | {cell(r['studies'])} | {cell(r['error_in_plain_words'])} | {cell(r['rows_or_samples_affected'])} | {cell(r['correct_value_if_known'])} | {cell(r['who_is_wrong'])} | {tier(r)} | {cell(r['instance_of_reported_finding'])} |")
w("\nSecond checks of tier-2 items (N16, N21, N25, N28, N30, N35, N38) agree with the first checks on the rows and values; see section (vii) for the N21 and N25 notes.\n")
PART={
"N03":("windows of the three ground rows differ from the flight rows by convention","any wrong value other than N02"),
"N06":("ground start and end dates disagree with the paper","flight dates (17 v 18 Sep are splashdown v euthanasia)"),
"N07":("names and deposit say GC, factor says Vivarium Control","which of the two is right"),
"N08":("'16-18 week old' in OSD-238/239 text","the 5-week (purchase) and 9-week statements, which are right"),
"N14":("the sentence 'simultaneously euthanized' conflicts with the dated fields","the dates in OSD-419 and 164, which are right"),
"N17":("3 bulk heart rows differ from other dates for the same animals","which date is true (not provable from public data)"),
"N20":("Basal Duration differs between sister studies","that either value is wrong"),
"N23":("the sentence 'dissected at time of launch' is wrong","the table, which is right"),
"N29":("one first-day date is given for a 4-day window (19 of 53 rows)","a per-animal date (not recoverable)"),
"N31":("10 dissection dates differ by 1-2 days from the majority","which date is right; F7 in OSD-245/246 left unresolved"),
"N32":("one record gives both 32 and 36 weeks","the field value 36, which is supported; 32 may be age on arrival"),
"N34":("OSD-253 and OSD-254 disagree on the euthanasia date of exactly these 5 of 77 shared animals (27-Jul v 25-Jul-2018)","that OSD-254 is the wrong one (likely, not proved; the laboratory sheet would settle it)"),
"N45":("one first-day date for an 18-20 Jun window (24 rows)","per-animal dates (unknown)"),
"N46":("f20: leading zero lost, 0455 confirmed by OSD-583 (already reported as C6/F5)","B1 (OSD-242): 0906 is inferred only"),
"N47":("the facts: 5 GMT and 5 EST times in one column","any wrong value (ground EST equals flight UTC within 1 minute)"),
"N50":("same animals are '18-19' in OSD-612 and '19-20' in OSD-899/900","which is right (both within rounding of the dates)"),
"N51":("the format differences exist (dates, spellings, genotype class, OSD-462 lacks date and age fields)","any wrong value"),
"N52":("OSD-512: liver in 7 named adrenals (the claim said adipose, which is not supported); OSD-515: foreign muscle, heart and airway signal in 7 animals, 3 already reported","that any sample reaches 10% of reads from another tissue by our panels; the tissue identity of the contaminant is an inference"),
"N55":("'after 3 days' in OSD-771 text is a typo for 32; 33 in 561/562/580 disagrees with their own text and with 32+24=56","certainty that 33 is wrong in 22 LAR rows (medium)"),
"N56":("text 55-58 days equals fields 53-56 plus 2 days (loading v launch)","any wrong value; documentation ambiguity only"),
"N57":("pooling of ISS-T and live-return ground, basal and vivarium controls in 4 of 4 studies; heart cohorts differ (both age strata)","any wrong value; the kidney expression test by DESeq2 was not run; brain (3 v 3) cannot show it"),
"N59":("protocol text says dissection times were recorded but no field exists","a wrong value"),
"N61":("two units (gray, centigray) in one dose column","any wrong value (only on zero-dose rows)"),
"N62":("OSD-225 gives mSv in an absorbed-dose field","an error: it is the authors' unit; OSD-95 'dose' is a drug concentration and is right"),
"N65":("HGC07 optic nerve is an outlier (Xist 9.56 v at most 5.74, normal Y genes)","that it holds another animal's RNA; cause unknown; retina of the same animal is normal"),
"N67":("168 of 408 rows say 6 days growth against the record's 120 h text; 8 samples have no library","which growth time is right"),
"N69":("each of 46 rows holds both session dates","a wrong value; the sample's own session is not given"),
}
w("## (iv) Confirmed in part (%d)\n"%len(byv["CONFIRMED IN PART"]))
w("| id | studies | part confirmed | part not confirmed | tier | rows affected |\n|---|---|---|---|---|---|")
for r in byv["CONFIRMED IN PART"]:
    p=PART[r["id"]]; w(f"| {r['id']} | {cell(r['studies'])} | {p[0]} | {p[1]} | {tier(r)} | {cell(r['rows_or_samples_affected'])} |")
w("\n")
NC={
"N15":"OSD-47 dates are a study-level span (Initiation/Completion), not per-animal euthanasia dates; documentation gap only.",
"N22":"The habitat field names the hardware type; the text says ground used identical hardware.",
"N36":"The OSD-253 field holds only the last 4 characters of the tag. One duplicated value among 112 is expected about once in 10 tables of this size (about 9%); no full tag is public. First check (y2) said CONFIRMED; second check (x5) NOT CONFIRMED; weaker verdict kept (section vii).",
"N37":"The record itself explains carcass sectioning at KSC against tissue dissection in February 2019.",
"N39":"39 against about 40 days is an explicit approximation in the text.",
"N41":"Ground and vivarium rows carry the flight-matched interval by design; ISS rows blank. Wording only.",
"N48":"F9 is used only in the two single-nucleus assay tables; the text says so (4 flight WT for bulk, 5 for single-nucleus).",
"N58":"The claim compared NASA's numbers for the wrong groups; the paper's n corresponds to other groups (liver 6619/4397/2255, quadriceps 537/2553/11); NASA's log2 fold-changes follow NASA's counts. Method difference, not an error.",
"N63":"The sample tables of OSD-97, 131, 158, 190, 232 are filled; the 2 blanks in OSD-161 are empty pools. (The web-service JSON omits organism: section vi.)",
"N64":"Pooling of two hippocampi per library is in the protocol text and the assay table.",
"N68":"The record states 0.76 g = cassette position 3; the paper's 0.53/0.65/0.88 g are other positions and not in OSD-223. (The paper's sample numbers do not match the deposit: left open.)",
"N70":"The M21-M22 slide has an extra non-liver fragment, so does the M25-27 slide; no evidence of a wrong animal.",
}
CD={
"N11":"Dates fit the text only under UTC; splashdown time and the laboratory's dissection times are needed.",
"N33":"RR-6 ground dates fit the planned 12-Dec launch and the slip to 15-Dec; no primary source states the ground euthanasia dates. Tier 1 if it were an error.",
"N40":"No evidence either way for the single 29-Dec date of 20 HC_ISS animals.",
"N66":"Main-text ANOVA df=3 matches the four runs in the sheet; Fig. S4 (five runs A-E) could not be retrieved (PMC and journal block automated download).",
}
w("## (v) Not confirmed and cannot determine, one line each\n")
w("| id | studies | verdict | reason |\n|---|---|---|---|")
for r in byv["NOT CONFIRMED"]: w(f"| {r['id']} | {cell(r['studies'])} | NOT CONFIRMED | {NC[r['id']]} |")
for r in byv["CANNOT DETERMINE"]: w(f"| {r['id']} | {cell(r['studies'])} | CANNOT DETERMINE | {CD[r['id']]} |")
w("\nDo not raise these again without new evidence.\n")
open(B+"consolidation/checks/_md_part1.txt","w").write("\n".join(out))
print(len(byv["CONFIRMED IN PART"]),len(NC),len(CD))
