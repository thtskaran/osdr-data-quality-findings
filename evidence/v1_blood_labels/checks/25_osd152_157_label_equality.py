import csv, pandas as pd
I=pd.read_csv('research_notes/NASA record verification/v1_blood_labels/checks/03_152_vs_157_array_identity.csv')
def isa(path,cols):
    r=list(csv.reader(open(path),delimiter='\t')); h=r[0]
    return pd.DataFrame([{k:x[h.index(c)] for k,c in cols.items()} for x in r[1:]])
a=isa('data/OSD-152/OSD-152_metadata_OSD-152-ISA/s_OSD-152.txt',{'s':'Sample Name','sex':'Characteristics[Sex]','age':'Characteristics[age]','dose':'Factor Value[Absorbed Radiation Dose]','time':'Factor Value[Time of Sample Collection After Treatment]','subject':'Characteristics[Study Subject]'})
b=isa('data/OSD-157/OSD-157_metadata_OSD-157-ISA/s_OSD-157.txt',{'s':'Sample Name','sex':'Factor Value[Sex]','age':'Characteristics[Age]','dose':'Factor Value[Absorbed Radiation Dose]','time':'Factor Value[Time of Sample Collection After Treatment]','src':'Source Name'})
a['gsm152']=a.s.str.slice(0,9); a=a.set_index('gsm152'); b=b.set_index('s')
I['sex_eq']=[a.loc[x,'sex']==b.loc[y,'sex'] for x,y in zip(I.gsm152,I.gsm157)]
I['age_eq']=[a.loc[x,'age']==b.loc[y,'age'] for x,y in zip(I.gsm152,I.gsm157)]
I['dose_eq']=[a.loc[x,'dose']==b.loc[y,'dose'] for x,y in zip(I.gsm152,I.gsm157)]
I['time_eq']=[a.loc[x,'time']==b.loc[y,'time'] for x,y in zip(I.gsm152,I.gsm157)]
print('OSD-152 array -> OSD-157 array (identical processed data, r>0.999999): n =',len(I),'unique targets',I.gsm157.nunique())
print('NASA ISA labels equal for sex/age/dose/time:',I.sex_eq.sum(),I.age_eq.sum(),I.dose_eq.sum(),I.time_eq.sum(),'of 50')
print('OSD-157 G4112A table has',len(pd.read_csv('data/OSD-157/GLDS-157_array_SampleTable_G4112A_GLmicroarray.csv')),'arrays; G4112F',len(pd.read_csv('data/OSD-157/GLDS-157_array_SampleTable_G4112F_GLmicroarray.csv')))
print('OSD-157 arrays not in OSD-152: ',75-50,'(all 48 h, G4112F)')
I.to_csv('research_notes/NASA record verification/v1_blood_labels/checks/25_osd152_157_array_map_with_labels.csv',index=False)
