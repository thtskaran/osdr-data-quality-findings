# Classify the raw scan output (b3_scan.py) into identifier_conflicts.csv ; add leading-zero tag formatting list.
import pandas as pd, re, glob
R='research_notes/NASA record verification/v6_identifiers/'
d=pd.read_csv(R+'identifier_conflicts_raw.csv')
def studies_in(v): return sorted({int(x) for m in re.finditer(r'studies \[([^\]]*)\]',v) for x in m.group(1).split(',') if x.strip()})
rows=[]
for _,r in d.iterrows():
    f,m,v,k,a=r.field,r.mission,r['values'],r.kind,r.animal_key
    cls,label,note='unreviewed','NEW',''
    S=studies_in(v)
    if k=='formatting_only':
        cls,label,note='formatting','NEW','same value, different spelling/format/unit (no conflict)'
    elif f=='tag' and m=='RR9' and a=='F4': cls,label,note='REAL','CLAIM V6-B','2C39 in OSD-478 Post rows only; 2C38 in 478 Pre, 583, 242 and raw files'
    elif m=='RR23' and f in('tag','body_weight_euthanasia','subject_id'):
        cls,label,note='REAL','CLAIM V6-A','OSD-665 column displaced against other ten RR-23 studies'
    elif m=='RR23' and f in('euth_date','dissection_date'): cls,label,note='REAL','NEW (+V6-A rows for OSD-665)','OSD-576 (ground-control animals 14-Jan instead of 17-Jan) and OSD-525 (vivarium animals 17-Jan instead of 20-Jan) disagree with the other studies and with the study descriptions (flight 14, ground 17, vivarium 20 Jan 2021); OSD-665 rows GC1 techrep1 / V1 techrep1-2 carry the displaced date as well'
    elif f=='strain' and m=='MHU3': cls,label,note='REAL','CLAIM V6-C','OSD-457 C57BL/6NCrl vs OSD-690 C57BL/6J; paper and OSD-457 protocol text say C57BL/6J background'
    elif f=='strain' and m=='RR1': cls,label,note='cohort name collision','CLAIM V6-C','OSD-47 (RR-1 CASIS cohort, 8-month-old Taconic C57BL/6NTac) and OSD-489/804 (RR-1 NASA validation cohort, 16-week Jackson C57BL/6J) share Source Names such as RR-1_BSL_M1 but are different animals; not a strain conflict'
    elif f in('animal_source','age_launch','age_euth') and m=='RR1' and 47 in S: cls,label,note='cohort name collision','CLAIM V6-C','as for strain: OSD-47 is the CASIS cohort'
    elif f=='age_factor' and m=='RRRM2': cls,label,note='REAL','CLAIM V6-D','OSD-771 Factor Value[Age] opposite to YNG/OLD code; all other RRRM-2 studies agree with the code'
    elif f=='group' and m=='RR9' and a=='GC2': cls,label,note='REAL','CLAIM V6-B','OSD-343 NEG_22 labelled Space Flight; Source Name GC2'
    elif f=='group' and m=='RR9': cls,label,note='formatting','NEW','Cohort Control #1 vs 1 (punctuation)'
    elif f=='subject_id' and m=='RR3': cls,label,note='REAL','NEW','OSD-162 ALSDA Biospecimen Subject ID swapped: flight 550 / ground 549, versus flight 549 / ground 550 in OSD-137, 161, 163, 270, 352'
    elif f=='animal_source' and m=='RR3': cls,label,note='REAL (unresolved)','NEW','OSD-168 says Jackson Laboratory for RR-3 BALB/c animals; OSD-137, 161, 162, 163, 194, 270, 352 say Taconic Biosciences'
    elif f=='animal_source': cls,label,note='formatting','NEW','supplier spelled differently (Laboratories/Laboratory/Labs/(USA)/(Japan))'
    elif f=='age_euth' and m=='RR10': cls,label,note='REAL','NEW','OSD-667 records Age at Euthanasia 15-16 weeks for flight/ground/vivarium animals (same as basal) whereas OSD-462, 563, 564, 612, 899, 900 give 18-19 (flight) / 19-20 (ground, vivarium)'
    elif f=='age_euth' and m=='RR1': cls,label,note='formatting','NEW','OSD-804 gives Age at Euthanasia in weeks and days in the same table'
    elif f=='age_launch' and m=='MHU8': cls,label,note='formatting','NEW','11 vs 11-12 weeks (precision of age at launch)'
    elif f in('euth_date','dissection_date') and m=='MHU8': cls,label,note='REAL (unresolved)','NEW','MHU-8_HGC01 euthanasia/dissection 16-Apr-2023 in OSD-759 vs 19-Apr-2023 in OSD-758; same animal name and body weights'
    elif f=='carcass_weight': cls,label,note='REAL (unresolved)','NEW','carcass weight differs between studies of the same animal (different measurement/tissue batch or transcription)'
    elif f in('euth_date','dissection_date') and m in('RR3','RR9','RRRM2'): cls,label,note='REAL (unresolved)','NEW','euthanasia/dissection date differs between studies of the same animal (different dissection batches or a transcription error); no document available to decide'
    elif f=='age_launch' and 'POOL' in a: cls,label,note='cohort name collision','CLAIM V6-C','OSD-48 pooled liver sample mixes RR-1 CASIS (8 months, Taconic) and validation (16 weeks) animals; records both'
    elif f=='dissection_date' and m=='RR10': cls,label,note='n/a','NEW','OSD-612 column mis-mapped in scan (weight text in a date-like column); see notes'
    rows.append(dict(mission=m,animal=a,field=f,kind=k,cls=cls,label=label,studies_and_values=v,note=note))
O=pd.DataFrame(rows)
# tag formatting: hex tags shorter than 4 characters (leading zero lost), any rodent study
fm=[]
for fpath in glob.glob('data/OSD-*/*/s_*.txt'):
    osd=int(re.search(r'OSD-(\d+)',fpath).group(1)); t=pd.read_csv(fpath,sep='\t',dtype=str)
    cols=[c for c in t.columns if re.search(r'RFID',c)]
    for c in cols:
        for i,x in t[c].dropna().items():
            x=str(x).strip()
            if re.fullmatch(r'[0-9A-Fa-f]{1,3}',x): fm.append(dict(mission='',animal=t.loc[i,'Source Name'],field='tag',kind='formatting_only',cls='formatting',label='CLAIM V6-B' if (osd==478 and x=='455') else 'NEW',studies_and_values=f'OSD-{osd}: {x} (short tag, leading zero lost)',note='RFID tags are 4 hexadecimal characters; value shorter than 4'))
O=pd.concat([O,pd.DataFrame(fm)])
O.to_csv(R+'identifier_conflicts.csv',index=False)
print(O.groupby(['cls','label']).size()); print(O[O.cls=='unreviewed'][['mission','animal','field','studies_and_values']].to_string())
print('short-tag rows by study:',pd.DataFrame(fm).studies_and_values.str.extract(r'(OSD-\d+)')[0].value_counts().to_dict() if fm else {})
