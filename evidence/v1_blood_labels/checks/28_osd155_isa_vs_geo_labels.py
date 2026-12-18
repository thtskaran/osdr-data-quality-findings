import csv, pandas as pd
G=pd.read_csv('research_notes/NASA record verification/v1_blood_labels/checks/22_osd155_geo_deposit_control.csv',index_col=0)
r=list(csv.reader(open('data/OSD-155/OSD-155_metadata_E-GEOD-23515-v1-ISA/s_OSD-155.txt'),delimiter='\t')); h=r[0]
N=pd.DataFrame([{'gsm':x[1].split()[0],'donor':x[h.index('Characteristics[Donor]')],'sex':x[h.index('Characteristics[Sex]')].lower(),'age':x[h.index('Characteristics[age]')],'dose':float(x[h.index('Factor Value[Absorbed Radiation Dose]')]),'smoker':x[h.index('Factor Value[Smoking Status]')]} for x in r[1:]]).set_index('gsm')
J=G.join(N,rsuffix='_nasa')
print('arrays',len(J),'| donor equal',(J.donor==J.donor_nasa).sum(),'| sex equal',(J.gender==J.sex).sum(),'| age equal',(J.age.str.replace(' years','')==J.age_nasa).sum() if 'age_nasa' in J else 'n/a','| dose equal',(J.dose==J.dose_nasa).sum())
print('arrays per donor (GEO):',J.groupby('donor').size().value_counts().to_dict(),'; donor with 3 arrays:',J.groupby('donor').size()[lambda s:s==3].index.tolist(),'; doses present for it:',sorted(J[J.donor.isin(J.groupby('donor').size()[lambda s:s==3].index)].dose.tolist()))
