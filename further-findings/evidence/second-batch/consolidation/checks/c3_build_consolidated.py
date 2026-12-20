# Builds second-batch/consolidated.csv (one row per N01-N71). Hand-entered adjudication fields + verdicts read from the checks' verdicts.csv.
import csv, re, os, collections
B="second-batch/"
V={}
for y in ("y1","y2","y3"):
    for r in csv.DictReader(open(B+y+"/verdicts.csv")): V[r["id"]]=(y,r)
reg={r["id"]:r for r in csv.DictReader(open(B+"register.csv"))}
# second checker: N -> (S id, verdict text)
X={
"N12":("S1","CONFIRMED"),
"N04":("S2","CONFIRMED (a: F10 duplicated; b: labels exchanged; which F10 row is right unresolved)"),
"N01":("S3","CONFIRMED"),
"N53":("S4","CONFIRMED (recomputation done for OSD-561 only, partial)"),
"N57":("S5","CONFIRMED (design undocumented; heart cohorts differ; kidney test not run)"),
"N52":("S6","OSD-512 CONFIRMED; OSD-515 CONFIRMED IN PART"),
"N28":("S7","CONFIRMED"),
"N30":("S8","CONFIRMED"),
"N34":("S9(a)","CONFIRMED IN PART"),
"N35":("S9(b)","CONFIRMED"),
"N38":("S10","CONFIRMED"),
"N36":("S11(1)","NOT CONFIRMED"),
"N25":("S11(2)","CONFIRMED"),
"N16":("S12","CONFIRMED (weights)"),
"N21":("S12","CONFIRMED IN PART (run sheet: columns exchanged in 5 of 5 rows confirmed; the 'sample names against wrong animals' wording of S12 is not borne out and is not part of N21)"),
}
XCLAIM={"N12":"S1","N04":"S2","N01":"S3","N53":"S4","N57":"S5","N52":"S6","N28":"S7","N30":"S8","N34":"S9","N35":"S9","N38":"S10","N36":"S11","N25":"S11","N16":"S12","N21":"S12"}
# id: (statement, FINAL, tier, rows, correct, who, instance_of_42, extra_evidence)
R={
"N01":("Animal MHU1_MG6 (flown, microgravity group) has Altered Gravity '1G on Earth'; its tag and GEO say microgravity","CONFIRMED","1","1 of 17 samples (1 of 6 MG)","uG (GEO GSM6594654 = Microgravity)","NASA metadata","no","x5/claims/S3.md"),
"N02":("MHU1_GC1-3 Experiment End Date 11-Mar-2016 is before the start date 31-Aug-2016","CONFIRMED","3","3 of 21 rows","3 Nov 2016 per the paper (likely day and month swapped)","NASA metadata","no",""),
"N03":("Ground-control windows differ from flight windows (35-day habitat phase against launch to splashdown); only N02 is a wrong value","CONFIRMED IN PART","3","3 of 3 MHU-1 GC rows","none (convention); N02 value as above","NASA metadata (inconsistent convention); paper arithmetic","no",""),
"N04":("In OSD-289 tag MHU2_F10 is on two rows with different gravity groups, and the microgravity and 1G labels of the six MHU-2 flight thymus samples are exchanged against the DDBJ deposit and the expression data","CONFIRMED","1","F10: 2 rows; labels: 6 of 6 MHU-2 flight samples","SAMD00185347-349 = uG; SAMD00185350-352 = 1G by centrifugation; which row is the real F10 unresolved","NASA metadata","no","x5/claims/S2.md; x5/checks/s2_a_md5.out; x5/checks/s2_b_expr.out"),
"N05":("MHU2_F7 carcass weight is 22.4 in OSD-238 and 24 in OSD-239","CONFIRMED","3","1 of 23 shared animals","unknown which table is right","NASA metadata","no",""),
"N06":("Ground-arm start and end dates of four MHU-2 studies disagree with the paper (18 Jan to 22 Mar); flight dates 17 v 18 Sep are splashdown v euthanasia and are fine","CONFIRMED IN PART","3","ground windows in 4 studies","paper window 18 Jan-22 Mar for ground","NASA metadata","no",""),
"N07":("Three MHU-2 ground thymus rows are named and deposited as ground control (GC) but the factor says Vivarium Control","CONFIRMED IN PART","2","3 of 3 MHU-2 ground thymus rows","unknown; the laboratory must say (tier 1 if the factor is the wrong one)","unknown","no",""),
"N08":("Text of OSD-238/239 says mice were '16-18 weeks old'; paper gives 9 weeks at launch (5 weeks at purchase is right)","CONFIRMED IN PART","3","text of 2 studies","9 weeks at launch","NASA description text","no",""),
"N09":("OSD-759 HGC01 euthanasia date 16-Apr; OSD-758 and all other HGC animals 19-Apr","CONFIRMED","3","1 of 12 HGC animals","19-Apr (as OSD-758)","NASA metadata (OSD-759, probable)","no",""),
"N10":("OSD-758 and 759 write 0.66G where the description and OSD-1003 say 0.67G","CONFIRMED","3","6 of 6 animals in each of OSD-758 and 759 (and contrast labels)","0.67G","NASA metadata","yes: F3",""),
"N11":("MHU-8 text says euthanasia within 6 h of splashdown on 15 April; 3 animals are dated 15-Apr and 20 are dated 16-Apr, which fits only under UTC or late splashdown","CANNOT DETERMINE","3 (if true)","23 flight animals","lab dissection times needed","none shown","no",""),
"N12":("OSD-702: all 5 rows of animal M24 and one of M25 are labelled Ground Control; one row each of M34 and M40 is labelled Space Flight; the depositor's vial list and master data sheet say the reverse","CONFIRMED","1","8 of 38 samples (4 of 7 animals)","M24 (5 rows) and M25_1: Space Flight; M34_1 and M40_1: Ground Control","NASA metadata","no","x5/claims/S1.md"),
"N13":("OSD-48 pool rows carry the other RR-1 cohort's strain, source and age (NASA pool: age 8; CASIS pool: C57BL/6J, age 8); one Source Name serves two pools","CONFIRMED","3","3 defects in 3 of 6 pool rows","see y1/claims/N13.md","NASA metadata","no",""),
"N14":("OSD-397 text says animals were 'simultaneously euthanized'; dated fields of OSD-419/164 show a 4-day ground delay (dates themselves are right)","CONFIRMED IN PART","3","text of OSD-397","none for the dates; the sentence is wrong or loose","Investigator text copied by NASA","no",""),
"N15":("OSD-47 dates 20-Sep-2014 and 16-Oct-2014 are the same on basal, ground and flight rows, so cannot be euthanasia dates (they are the study-level span)","NOT CONFIRMED","n/a","15 of 15 rows (none wrong)","none","nobody (study-level span; documentation gap)","no",""),
"N16":("Ground animals G7-G9 carry the carcass weights of baseline animals B7-B9 in OSD-270 and OSD-352","CONFIRMED","2","3 animals in each of 2 studies","G7 22.1, G8 20, G9 23.2 (OSD-161)","NASA metadata","no (same kind as C1, different study)","x5/claims/S12.md; x5/checks/s7_s12_meta.out"),
"N17":("Three bulk heart rows of OSD-270 are dated 13-Sep; the same animals are 15/15/16-Sep elsewhere in OSD-270 and siblings","CONFIRMED IN PART","2","3 of 270 rows","not provable from public data","unknown (NASA or submission sheet)","no",""),
"N18":("OSD-162 ground durations are 3-4 days too long against the study's own dates; G6 and G7 completion 21 v 22 May","CONFIRMED","3","7 of 7 ground rows (duration); 2 of 7 (completion)","durations from own dates and siblings; completion 22 May","NASA metadata","no (distinct from C4)",""),
"N19":("OSD-137 F6 completion date 18-May; its own duration of 41 days gives 19-May","CONFIRMED","3","1 row","19-May","NASA metadata","no",""),
"N20":("RR-3 and RR-6 basal rows have Basal Duration 1 in some sister studies and 0 in others","CONFIRMED IN PART","3","6 rows (OSD-163); 20 rows (OSD-245)","neither value shown wrong","NASA curation (no common convention)","no",""),
"N21":("OSD-270 run sheet: the values of 'Source Name' and 'Has Tech Reps' are exchanged","CONFIRMED","2","5 of 5 rows","Source Name = RR3_FLT_F1 etc.; Has Tech Reps = False","NASA processing","no","x5/claims/S12.md"),
"N22":("OSD-270 habitat field reads Rodent Flight Hardware (Transporter and Habitat) for ground controls as for flight","NOT CONFIRMED","n/a","22 ground rows (none wrong)","none","nobody (text says identical hardware)","no",""),
"N23":("Text says tissues were 'dissected at time of launch'; table shows euthanasia 9-Apr and dissection in September","CONFIRMED IN PART","3","text only (table right)","table values","Investigator text copied by NASA","no",""),
"N24":("OSD-240 UCLA arrival is dated June 2017; splashdown was 3 Jul 2017 and OSD-241 and the text say July","CONFIRMED","3","20 of 20 samples","04/05 July 2017","NASA metadata","no",""),
"N25":("GC1-LAR animal tag is 645 in OSD-240 and 646 in OSD-241","CONFIRMED","2","1 of 20 samples (1 of 19 shared animals)","0646 (OSD-417 has 0646 and no 0645; inferred, medium-high)","NASA metadata (OSD-240)","no (same mechanism as F5)","x5/claims/S11.md"),
"N26":("RFID/ALSDA tags damaged by a spreadsheet: 6.00E+50, 302, 23","CONFIRMED","3","5 of 39 rows (3 in OSD-240; 2 in OSD-241)","6E50, 0302, 0023 (OSD-417)","NASA metadata","yes: new instance of F5 (scientific-notation variant)",""),
"N27":("OSD-401 text says 32-week-old animals; paper and field say 30","CONFIRMED","3","text of 1 study","30 weeks","Original deposit (GEO summary) copied by NASA","no",""),
"N28":("OSD-244 ISS-T baseline animals have euthanasia date 16-Jan-2018 (the LAR ground date) instead of 09-Dec-2017","CONFIRMED","2","9 of 57 samples (9 of 9 ISS-T baseline rows)","09-Dec-2017","NASA metadata","no","x5/claims/S7.md"),
"N29":("OSD-243 gives one first-day date for a 4-day dissection window","CONFIRMED IN PART","3","19 of 53 rows","per-animal day not recoverable","NASA metadata","no",""),
"N30":("OSD-246 F7 and G6 carry the weights of absent neighbours F6 and G7","CONFIRMED","2","2 of 44 samples","F7 28.8 g; G6 28.0 g (sibling tables)","NASA metadata/processing","no","x5/claims/S8.md"),
"N31":("Dissection dates in OSD-244/245/247 are 1-2 days off the majority date","CONFIRMED IN PART","3","10 samples (7 OSD-244; 2 OSD-247; 1 OSD-245); F7 in 245/246 unresolved","majority dates; OSD-245 F3 22-May-2018","NASA metadata","no",""),
"N32":("RR-6 text gives 32 and 36 weeks in one record; field 36 supported","CONFIRMED IN PART","3","text of 7 studies","36 (reference time not stated)","NASA text lacks reference time","no",""),
"N33":("RR-6 ISS-T ground arm is dated 03-06 Feb 2018 against flight 06-09 Feb, and ground launch 12-Dec against flight 15-Dec-2017, in all six studies","CANNOT DETERMINE","1 (if true)","7 studies, all ground rows","unknown; no primary source gives ground euthanasia dates","undetermined","no",""),
"N34":("OSD-254 five C3H flight animals carry euthanasia date 27-Jul-2018 (the ground date); OSD-253 gives 25-Jul-2018","CONFIRMED IN PART","2","5 of 80 samples (F2, F6, F10, F14, F18)","25-Jul-2018 (likely; not proven)","NASA metadata (OSD-254, likely)","no","x5/claims/S9.md"),
"N35":("OSD-254 BSP dissection date has year 2020 or 2021 for 28 samples; study released 2019","CONFIRMED","2","28 of 80 samples","year 2019 (same day and month in OSD-253 for 27 of 27 comparable)","NASA metadata","no","x5/claims/S9.md; x5/checks/s7_s12_meta.out"),
"N36":("Two OSD-253 animals of different strains share RFID value 4E12","NOT CONFIRMED","n/a","2 of 112 (none shown wrong)","none","nobody shown (field holds only the last 4 characters)","no","consolidation/checks/c4_note_n36.txt"),
"N37":("Text says basal, ground and vivarium animals were euthanized and dissected at KSC while the field gives BSP dissection 1-6 Feb 2019","NOT CONFIRMED","n/a","n/a","none","nobody (record explains it)","no",""),
"N38":("OSD-511 FL3, FL11, FL17 dissection date 18-Jan (the vivarium date) instead of 16-Jan","CONFIRMED","2","3 of 43 samples (3 of 10 flight LAR rows)","16-Jan-2019","NASA metadata","no","x5/claims/S10.md"),
"N39":("One flight duration is 39 days in OSD-511 and about 40 in OSD-379","NOT CONFIRMED","n/a","n/a","none","nobody (explicit approximation)","no",""),
"N40":("All 20 OSD-379 HC_ISS animals carry the single date 29-Dec-2018 where flight needed 27-28 Dec","CANNOT DETERMINE","3 (if true)","20 samples","none","undetermined","no",""),
"N41":("Ground and vivarium rows carry a landing interval (2-4 days) although they never landed","NOT CONFIRMED","n/a","n/a","none","nobody (convention, wording)","no",""),
"N42":("OSD-242 F1 weight 23.9 against 23.6 g in sibling","CONFIRMED","3","1 sample","unknown (probably OSD-242 wrong)","NASA metadata (probably OSD-242)","no",""),
"N43":("Study text gives 9/18/2018; should be 9/18/2017","CONFIRMED","3","text of 4 studies (OSD-242, 420, 421, 250)","9/18/2017","NASA study description","no",""),
"N44":("OSD-242 Viv3 dated 18-Jun (ground date); text and OSD-250 say 22-23 Jun","CONFIRMED","3","1 of 23 samples","22-23 Jun 2018","NASA metadata","no",""),
"N45":("Single first-day date for an 18-20 Jun window","CONFIRMED IN PART","3","24 ground rows (OSD-242, 420, 421)","per-animal day unknown","undetermined","no",""),
"N46":("Leading zero lost from tags: OSD-478 f20 (0455) and OSD-242 B1 (0906)","CONFIRMED IN PART","3","f20: 4 rows OSD-478; B1: 1 row OSD-242","0455 (OSD-583); 0906 inferred only","NASA metadata","yes: f20 = C6/F5; B1 = new instance of F5",""),
"N47":("OSD-612 holds GMT and EST times in one column","CONFIRMED IN PART","3","10 of 10 times (format only)","none; each value carries its zone","nobody (convention)","F-family convention",""),
"N48":("OSD-612 F9 has a sample row but no bulk count column; text says four flight WT for bulk and five for single-nucleus","NOT CONFIRMED","n/a","1 of 10 (by design)","none","nobody","no",""),
"N49":("OSD-462 UPX assay table lacks rows for VIV V7-V12 although NASA processed them","CONFIRMED","3","6 of 46 UPX samples","add assay rows","NASA metadata","no",""),
"N50":("Same ground animals are '18-19' weeks in OSD-612 and '19-20' in OSD-899/900","CONFIRMED IN PART","3","15 rows","neither shown wrong","NASA metadata (inconsistent)","no",""),
"N51":("RR-10 studies differ in date formats, spellings of '18-19', genotype class; OSD-462 lacks date and age fields","CONFIRMED IN PART","3","7 studies; 30 date rows of OSD-900","none (format only)","NASA metadata (formatting)","F-family convention",""),
"N52":("OSD-515 thymus and OSD-512 adrenal samples carry foreign tissue: OSD-512 liver in 7 named adrenals (claim said adipose); OSD-515 muscle/heart/airway genes in F7-F9 (already A4) and in G2, G7, V7, V9","CONFIRMED IN PART","2","OSD-512: 7 of 27 animals (liver); OSD-515: 7 of 27 animals flagged by consolidation check, 3 of them already reported","flag the samples; no value can be restored","the laboratory (dissection); NASA carries them unflagged","OSD-515 F7-F9 and V9 = A4; G2, G7, V7 and all of OSD-512 new","consolidation/checks/c1_osd515_shares.out; x5/claims/S6.md; x5/checks/s6c_share.out"),
"N53":("OSD-561/562: Euthanasia Location 'On Earth' on ISS-T flight animals killed in orbit, and 'On ISS' on ground animal GO20; NASA's sample tables, contrasts and DE tables are built on these groups","CONFIRMED","1","8 rows in sample tables (561: 5 incl. FO11; 562: 3); 7 processed samples (4 of 26; 3 of 27)","561: FO11, FO12, FO13, FO15, FO18 On ISS; 562: FO18, FY10 On ISS; GO20 On Earth","NASA metadata and processing","no (not A6)","x5/claims/S4.md"),
"N54":("OSD-613 Duration is 53 days for all ISS-T flight rows; euthanasia date minus launch gives 54-56 for 7","CONFIRMED","3","7 of 9 ISS-T flight rows","per-animal value from OSD-580 and 771","NASA metadata","no",""),
"N55":("OSD-771 protocol text 'after 3 days' is a typo for 32; 33 in 561/562/580 disagrees with their text and dates","CONFIRMED IN PART","3","1 sentence (771); 22 LAR flight rows in 561/562/580","32","NASA metadata","no",""),
"N56":("RRRM-2 text says 55-58 days; fields say 53-56 (text counts from loading, fields from launch)","CONFIRMED IN PART","3","text of 5 studies v per-animal fields","none; reference point undefined","nobody demonstrably","no",""),
"N57":("RRRM-2 contrasts pool ISS-T and live-return ground (and basal, vivarium) controls into one group; cohort is not in the group definition","CONFIRMED IN PART","1","4 of 4 studies; all flight v ground contrasts of 580 and 771","not a wrong value; add a cohort factor or document and offer matched contrasts","NASA processing (group definition)","no (related to A6 in OSD-771)","consolidation/checks/c2_rrrm2_heart_reconcile.out; x5/claims/S5.md"),
"N58":("Deposited tables give liver 7203/9199/3413 and quadriceps 778/2979/10 DE genes where the paper gives 3798/784/2118 and 2/36/2","NOT CONFIRMED","n/a","n/a","none","nobody demonstrated (claim compared the wrong groups)","no",""),
"N59":("OSD-272-274 text says dissection times were recorded; no time field exists","CONFIRMED IN PART","3","3 studies","add times or reword","depositor omission","no",""),
"N60":("OSD-273 M53 sample name 'Wcar' against 'WCar' in other rows","CONFIRMED","3","1 of 23 identifiers","WCar","NASA/depositor naming","no",""),
"N61":("OSD-74 and OSD-117 dose column mixes gray and centigray, only on zero-dose rows","CONFIRMED IN PART","3","OSD-74 18 of 45 rows; OSD-117 3 of 15","none (no value wrong)","NASA metadata","yes: F4 (F4 text already says OSD-74, 117 are harmless)",""),
"N62":("OSD-225 gives mSv in an absorbed-dose field; OSD-95 'dose' is a drug concentration","CONFIRMED IN PART","3","OSD-225 3 of 3 rows (OSD-95 not an error)","none strictly","nobody strictly (author's unit)","no",""),
"N63":("Organism blank in the records of OSD-97, 131, 158, 232 (and 190, and 2 samples of OSD-161)","NOT CONFIRMED","n/a","2 of 33 rows of OSD-161 blank (empty pools)","none for the tables","nobody for tables (web-service JSON omits organism: see section vi)","no",""),
"N64":("OSD-374 has 16 sample rows but 8 pooled count columns","NOT CONFIRMED","n/a","n/a","none","nobody (pooling documented)","no",""),
"N65":("OSD-759 HGC07 optic nerve has Xist 9.56 against at most 5.74 in other samples with normal Y genes (possible RNA of both sexes)","CONFIRMED IN PART","2","1 of 35 optic-nerve samples","none; flag only","laboratory/sequencing contamination (not metadata)","category of B6 (new sample)",""),
"N66":("OSD-480 sheet runs 1-4 (four runs) against Fig. S4 of the paper, which lists five runs A-E","CANNOT DETERMINE","2 (if true)","n/a","Fig S4 could not be retrieved","unknown","no",""),
"N67":("OSD-480 growth time 6 d in 168 of 408 rows against a 120 h text; 8 samples without library","CONFIRMED IN PART","3","168 of 408 rows; 8 of 408 samples","5 days (probably); depositor to say","sheet (growth time); depositor (missing libraries)","no",""),
"N68":("OSD-223 records 14 flight samples as one 0.76G group; the paper resolves cassettes into 0.53, 0.65 and 0.88 g","NOT CONFIRMED","n/a","14 rows at 0.76 g = cassette position 3","none","nobody","no",""),
"N69":("OSD-65 every row holds both session dates","CONFIRMED IN PART","3","46 of 46 rows","one session date per sample (names do not give it)","NASA metadata (study-level value in sample field)","no",""),
"N70":("OSD-48 slide for animals M21-M22 shows a third section that is not liver","NOT CONFIRMED","n/a","1 slide","none","nobody","no",""),
"N71":("EDA API telemetry for RR-7, RR-10 (and RR-18) returns every time stamp twice; RR-4/8/17/22 return nothing; no units","CONFIRMED","3","RR-7: 21,949 times each twice (43,898 rows); RR-10, RR-18 also","deduplicate; state units","NASA web service","no (new)",""),
}
def evid(n):
    y,_=V[n]; paths=[f"{y}/claims/{n}.md"]
    if n in XCLAIM: paths.append(f"x5/claims/{XCLAIM[n]}.md")
    t=open(B+f"{y}/claims/{n}.md").read()
    m=re.search(r"## Scripts?.*",t,re.S)
    if m:
        for p in re.findall(r"[\w./*-]+\.(?:py|out|csv|sh|txt|awk)",m.group(0)):
            if "/" in p or p.startswith(("n","c","a")): paths.append(f"{y}/checks/{os.path.basename(p)}" if "/" not in p or p.startswith("checks/") else p)
    return paths
rows=[]; ok=lambda p: os.path.exists(B+p)
for i in range(1,72):
    n=f"N{i:02d}"; y,r=V[n]; st,fin,tier,rows_aff,corr,who,inst,extra=R[n]
    xs,xv=X.get(n,("",""))
    ev=[p for p in dict.fromkeys(evid(n)+[e.strip() for e in extra.split(";") if e.strip()]) if ok(p) or p.startswith("consolidation") ]
    study=reg[n]["study"].replace('"','')
    rows.append([n,study,st,y,r["verdict"],xs,xv,fin,tier,rows_aff,corr,who,inst,"; ".join(ev)])
hdr=["id","studies","error_in_plain_words","first_verifier","first_verdict","second_check_id","second_verdict","FINAL_verdict","tier","rows_or_samples_affected","correct_value_if_known","who_is_wrong","instance_of_reported_finding","evidence_files_relative_to_second_batch"]
with open(B+"../second-batch/consolidated.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(hdr); w.writerows(rows)
c=collections.Counter(r[7] for r in rows); print(c)
ct=collections.Counter((r[7],r[8]) for r in rows); 
for k in sorted(ct): print(k,ct[k])
