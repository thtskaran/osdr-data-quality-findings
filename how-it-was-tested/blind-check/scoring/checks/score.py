import csv,re,math,collections
R=''
key={r['brief_id']:r for r in csv.DictReader(open(R+'blind-check/key/key.csv'))}
br={r['brief_id']:r for r in csv.DictReader(open(R+'blind-check/questions/briefs.csv'))}
asi={r['id']:r for r in csv.DictReader(open(R+'blind-check/key/all_single_check.csv'))}
ans={}
for f in ['blind-check/answers/non-plant-1/answers_NP1.csv','blind-check/answers/non-plant-2/answers_NP2.csv','blind-check/answers/non-plant-3/answers_NP3.csv','blind-check/answers/non-plant-4/answers_NP4.csv','blind-check/answers/plant/answers_P1.csv','blind-check/answers/plant/answers_P2.csv']:
    for r in csv.DictReader(open(R+f)): ans[r['brief_id']]=r
A='AGREES';P='AGREES IN PART';N='RUN FOUND NOTHING';S='RUN FOUND SOMETHING ELSE';C='CANNOT DETERMINE by run'
CT='CONFIRMED TWICE';CP='CONFIRMED IN PART';W='WITHDRAWN';U='UNDETERMINED'
# brief: (class, retier, status, who_is_right, note)
O={
'B002':(A,'3 (comment text); 1 for GSM526647 (new, see decoy B150)',CT,'both','Run also found GSM526647 filed as directly irradiated; GEO says bystander (scoring run verified).'),
'B003':(P,'3',W,'both: no error','Both read the same facts: flight GMT, ground EST, each value carries its zone. A convention, not an error. Withdraw as an error; keep as a note.'),
'B004':(A,'1 (first said 2)',CT,'both','Two day-7 controls carry a distinct group label and enter contrasts as a separate group of 2: processed result built on a wrong group, so tier 1 by the standard.'),
'B012':(N,'3',CP,'first (scoring run re-read data)','Run tested the dye label only (Cy3/Cy5). Scoring run read s_OSD-51.txt: GSM370267 channel 2 tissue = Pre-BR Vastus Lateralis cRNA pool while channel 1 is Soleus and sibling GSM370268 pool is Soleus. Internal inconsistency real; archive cannot say which pool.'),
'B026':(S,'n/a',U,'unknown','Ground-arm dates cannot be checked against any source (both). Run found OSD-244 baseline rows 16-Jan-2018: that is finding N31 (B091), already known.'),
'B027':(N,'3',CP,'both on facts','Run found no sample outside retina; flagged M22 and M31 lens transcripts, which are among the first check\'s M21, M22, M31. QC observation, not a record error.'),
'B029':(N,'3',CP,'different thresholds','First flagged FL2, VL9, FL3 (hair keratins) and GL16 (inflammatory); run flagged FL4 muscle by its rule. Both: no mislabel, small admixture. QC observation only.'),
'B110':(N,'3',CP,'both on facts','Same samples at trace level (GSM3932694 lens, 696 muscle 0.054%). No mislabel by either. QC observation only.'),
'B145':(N,'3',CP,'both on facts','Kidney trace 0.005% in F6, V1 below any sensible threshold; run saw 0.00-0.01% foreign fraction. No error in record; QC observation only.'),
'B136':(N,'3',CP,'both on facts','First: muscle in F8, G8, V9 below 1% of reads. Run flagged three samples at 0.4-0.6% muscle by its rule but called all samples lung. QC observation only.'),
'B147':(P,'3',CP,'both on facts','Both see HGC07 Xist far above the other 34 optic nerves (log2 9.6 vs max 5.7; 16.9 cpm vs under 1.2) with normal male Y genes. Run calls this still male, no discrepancy; first asked only for a flag. Downgrade to an observation (tier 3).'),
'B030':(A,'1 (first said 2)',CT,'both','All 65 samples carry Space Flight, there is no ground group; Kourou ground samples are in the wrong condition.'),
'B035':(P,'2',CP,'unresolved: both agree NASA 15-Mar-2015 is wrong','First: correct date 2015-05-15 (IIF = second flight; sibling records) and BioSample 2015-03-04 also wrong. Run: correct date 04-Mar-2015 (BioSample), without sibling studies. Corrected value needs the submitters.'),
'B038':(P,'3 (C600); 2 (A584)',CP,'both on C600; A584 open','C600 stage cell agreed. Run cannot say which of GSM4716101/GSM4716231 has the wrong age group; first names GSM4716101 from the original deposit of A584.'),
'B041':(S,'3',CP,'run on names; first on omission','First said ground library names agree 6 of 6. Run mapping (b041_mapping.txt) shows NASA HC_ISS_01-03 (23 d) paired with RRBS files titled HCLAR01/13/17 and HC_LAR_01,13,18 (40 d) with HGCISS01-03, and 18 vs 17. First\'s sub-claim is withdrawn; the omission of High/Low 5mC stands.'),
'B043':(N,'3',CT,'first (scoring run re-query)','Run read the dashboard page (6 series x 21949 rows) not the API. Scoring run queried /eda/api/missions/RR-7/telemetry_data/ on 2026-12-20: 43,898 rows, 21,949 unique times (each twice).'),
'B045':(P,'3',CP,'run adds detail','First: unit or meaning of field, none strictly wrong. Run: OSD-225 dose in millisievert in an absorbed-dose field; OSD-95 concentration in a field named Dose.'),
'B049':(A,'3',CP,'both','First could not retrieve Fig S4. Run read it: NASA Run Number matches neither EMCS runs nor sequencing flow cells; meaning unknown.'),
'B056':(A,'3',CP,'NASA right on run evidence','Cell line 01582 vs 10582: GEO characteristic disagrees with GEO title and acknowledgements; NASA follows title. Archive deposit error, not NASA.'),
'B059':(N,'n/a',W,'run','No error shown: group date convention; 24 vs 22-23 days is the ground-control one-day offset.'),
'B061':(A,'3',CT,'both','Same four isolates differ (IMV 01167, 00882, 00293, 00236). NASA reproduces the 2017 paper; BioSample carries the lab\'s later names. NASA is out of date rather than mistyped; which names are right needs the depositor.'),
'B065':(P,'1 (at least 4 of 12 samples)',CP,'unresolved','See summary: paper says only PF-e and ST (n 4+4) were sequenced, so a sequenced Naive group contradicts the paper, but the paper does not say which set of four controls is ST. Archive (ENA alias, BioSample titles) says statocyst1-4 = ST; k-samples are labelled PF group (control in space) there but NASA codes them starved. Conflict covers 8 of 12 samples.'),
'B069':(A,'2',CP,'depositor; direction open','Both: F16 gamma with 0 cGy in GEO and NASA (76 of 76 agree). Scoring run read PMC12280083: every gamma mouse got 100 cGy. So the 0 cGy is wrong, but whether the animal is gamma 100 cGy or a sham cannot be told (tier 1 if sham).'),
'B074':(P,'3 (a); 2 (b)',CP,'first on (a); (b) unconfirmed','(a) parental irradiation labelled on embryos: both. (b) five standard-curve rows in the embryo group: run notes them but does not call them an error.'),
'B082':(C,'n/a',U,'unknown','Both: no per-animal euthanasia time or zone in NASA tables. Needs lab clock times.'),
'B083':(A,'3',CP,'NASA probably right','GEO description fields reversed relative to title/source; NASA follows title. Direction not provable.'),
'B084':(A,'3',CP,'NASA probably right','GSM1848867: title rapamycin, source name placebo; NASA follows title and paper counts. Expression classifier at chance.'),
'B085':(P,'3',CP,'both','Both: 238/239 ground dates (14 Feb start, 23 Mar end) do not match the paper. Differs: first quotes paper window 18 Jan-22 Mar, run quotes supplement start 18 Feb, end 20 Mar, sacrifice 22 Mar.'),
'B087':(P,'2 (1 if factor wrong)',CP,'unresolved','Same contradiction (token GC vs factor Vivarium Control, 3 of 3). Run resolves to Ground Control; first notes G1-G3 vs G4-G6 and that the factor may have come from animal IDs. Not resolvable from public data.'),
'B092':(P,'3',CP,'both','First: convention, nothing beyond N02. Run: OSD-714 GC end before start (this is N02) and OSD-289 GC window 35 d vs duration field 39.'),
'B097':(A,'2',CT,'both','Thresholds reconciled: first rule (share >10x median and >0.1%) flags 20; run 0.5% flags 8. Same six above 1% (GL5, FI17, VL1, VI14, FI16, VI16) and same BI16, BL16. The count 20 is rule-dependent; 6 and 8 are firm.'),
'B102':(N,'n/a',W,'run','No error shown: sex of 8 libraries agrees with ENA library names; BioSample pooled, so nothing to contradict.'),
'B118':(N,'3',CP,'first (scoring run re-read data)','Run compared Raw Data File columns only (correct). Scoring run read both a_OSD-26 tables: Trimmed and Filtered Sequence Data cells of Group-3, Group-4/Subject-2 and Group-5 name the preceding row\'s SRR (3 of 6).'),
'B120':(A,'3',CP,'NASA probably right','GEO sample field says 11 weeks, GEO summary and NASA say 10.'),
'B130':(A,'3',CP,'NASA right','GEO file-name strings shifted; NASA labels agree with title, treatment and design.'),
'B138':(A,'3',CP,'both','First undetermined; run settles as omission of 80 h exposure duration in 7 samples plus a GEO temperature slip.'),
'B139':(A,'3',CT,'both','Run also found OSD-478 F4 rows with 2C39 and 2C38 for one animal (verified by scoring run, new).'),
'B144':(A,'1 if titles right',CP,'direction unresolved','Archive self-contradiction confirmed twice (6 of 6). Depositor count table and paper labelling follow the titles; characteristics (and NASA) the opposite. Needs tube manifest.'),
'B124':(A,'2',CT,'both','Run allows that if the paper defines bystander dose as the dish dose, only the 10 direct-positive rows are wrong.'),
'B134':(A,'2',CT,'both','M32 clear; M21 raised.'),
'B016':(A,'2',CT,'both',''),
'B104':(A,'3',CT,'both','Direction (NASA vs ENA) not provable; run notes barcode order favours ENA.'),
'B148':('DECOY PASS','','','',''),
# plant
'B049x':None,
'B101':(A,'1 (first said 3)',CT,'both','Two cop1 controls have the other\'s UV-B wavelength in the public sample table; runsheet right.'),
'B113':(A,'2',CT,'both',''),
'B019':(A,'2',CT,'both','Run adds OSD-218 listing none; both papers are Califar 2020.'),
'B009':(A,'2',CT,'both',''),
}
def num(t):
    m=re.search(r'[123]',t);return int(m.group()) if m else None
rows=[]
for b in sorted(key):
    k=key[b];a=ans.get(b)
    dec=k['is_decoy']=='True'
    ft=k['first_verdict']+(' tier '+k['tier'] if k['tier'] else '')
    if dec:
        if a['verdict']=='NO DISCREPANCY':
            cl='DECOY: NO DISCREPANCY (correct)';rt='';st='';right='';note=''
        else:
            cl='DECOY: REPORTED DISCREPANCY (real new error, verified)';rt='1';st='';right='run'
            note={'B150':'OSD-178 GSM526647 is directly irradiated (outer dish) in NASA, bystander in GEO (title, source name, treatment); NASA 4 h groups 5/3, all other groups 4. Verified by scoring run from GEO and s_OSD-178.txt.','B128':'OSD-510: 24 mock rows have blank time factor though source names and GEO give 20 min to 24 h; 24 groups of 2 become 14 (two mock groups of 12). Verified by scoring run from s_OSD-510.txt.'}[b]
        rows.append([b,k['source_id'],br[b]['study'],'True',ft,a['verdict'],cl,rt,right,note,'']);continue
    if b in O and O[b][0] not in ('DECOY PASS',):
        cl,rt,st,right,note=O[b]
    else:
        cl=A;rt=str(num(k['tier']) or 3);st=CT;right='both';note=''
        if a['verdict']=='NO DISCREPANCY': raise SystemExit('unclassified '+b)
    rows.append([b,k['source_id'],br[b]['study'],'False',ft,a['verdict'],cl,rt,right,note,st])
with open(R+'blind-check/scoring/scores.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['brief_id','source_id','study','is_decoy','first_verdict_and_tier','checker_verdict','class','re_tiered','who_is_right_where_they_differ','note','final_status']);w.writerows(rows)
# stats
def wil(k,n,z=1.96):
    if n==0:return (0,0)
    p=k/n;d=1+z*z/n;c=p+z*z/(2*n);s=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n));return ((c-s)/d,(c+s)/d)
def fmt(k,n):
    lo,hi=wil(k,n);return f'{k}/{n} = {100*k/n:.0f}% (95% CI {100*lo:.0f}-{100*hi:.0f}%)' if n else '0/0'
real=[r for r in rows if r[3]=='False']
print('status',collections.Counter(r[10] for r in real))
print('class',collections.Counter(r[6] for r in real))
def tierof(r):
    m=re.search(r'tier (\d)',r[4]);return m.group(1) if m else 'n/a'
# rate among first CONFIRMED* (not CANNOT DETERMINE)
conf=[r for r in real if r[4].startswith('CONFIRMED')]
def ok(r): return r[10] in (CT,CP) and r[6] in (A,P)  # checker agreed in whole or in part
def strict(r): return r[6]==A
print('all confirmed-by-first',len(conf))
for lab,fn in (('strict (run AGREES, incl. scorer-resolved)',lambda r: r[10]==CT),('lenient (AGREES or IN PART, still standing as error)',lambda r: r[10] in (CT,CP) and r[6] in (A,P)),('not withdrawn/downgraded by run=found nothing',lambda r:r[6]!=N)):
    print(lab, fmt(sum(fn(r) for r in conf),len(conf)))
    for t in '123':
        g=[r for r in conf if tierof(r)==t];print('  tier',t,fmt(sum(fn(r) for r in g),len(g)))
sid2batch={x['id']:x['batch'] for x in asi.values()}
for lab,fn in (('strict',lambda r:r[10]==CT),('lenient',lambda r:r[10] in (CT,CP) and r[6] in (A,P))):
    print(lab,'by batch')
    for bt in sorted(set(sid2batch.values())):
        g=[r for r in conf if sid2batch.get(r[1])==bt];print('  ',bt,fmt(sum(fn(r) for r in g),len(g)))
dec=[r for r in rows if r[3]=='True'];print('decoys',len(dec),collections.Counter(r[6] for r in dec))
print('batches of all 128',collections.Counter(sid2batch.get(r[1]) for r in real))
print('first verdict',collections.Counter(r[4].split(' tier')[0] for r in real))
for r in real:
    if r[1] not in sid2batch: print('no batch',r[1])
