import sys,re
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from isa import *
import pandas as pd
fn,df=read(771,'s')[0]
df['code']=df['Sample Name'].str.extract(r'_(YNG|OLD)_')[0]
df['grp']=df['Sample Name'].str.extract(r'_(ISS-T|LAR)_')[0].fillna('BSL')
A='Factor Value[Age]'; E='Parameter Value[Age at Euthanasia]'
exp={'12':'YNG','29':'OLD'}
df['age_code']=df[A].map(exp)
df['eut_code']=df[E].map({'12':'YNG','20':'YNG','24':'?','37':'OLD','29':'OLD'})
df['mm_factor']=df.code!=df.age_code
df['mm_eut']=df.code!=df.eut_code
print(pd.crosstab([df.grp],[df.mm_factor]))
print('total mismatch Age factor vs name code:',df.mm_factor.sum(),'of',len(df))
print('total mismatch eut-age vs name code:',df.mm_eut.sum())
print(df[df.mm_factor][['Sample Name','Factor Value[Spaceflight]',A,E,'code']].to_string())
# is the factor consistent with name in every non-mismatch sample?
print(pd.crosstab(df.code,df[A]))
print(pd.crosstab(df.code,df[E]))
# Recovery duration column
print(df['Parameter Value[Recovery Duration on Earth]'].value_counts())
# computed groups: runsheet
rs=pd.read_csv(ROOT+'/data/OSD-771/GLDS-674_rna_seq_bulkRNASeq_v2_runsheet.csv',dtype=str)
rs['code']=rs['Sample Name'].str.extract(r'_(YNG|OLD)_')[0]
print(pd.crosstab([rs['Factor Value[Spaceflight]'],rs['Factor Value[Age]'],rs['Factor Value[Euthanasia Location]']],rs.code))
# sample table condition
st=pd.read_csv(ROOT+'/data/OSD-771/GLDS-674_rna_seq_SampleTable_GLbulkRNAseq.csv',dtype=str,index_col=0)
st['code']=st.index.str.extract(r'_(YNG|OLD)_')[0].values
print(pd.crosstab(st.condition,st.code))
# agreement between runsheet and ISA

