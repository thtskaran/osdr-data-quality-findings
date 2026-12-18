import pandas as pd,glob
ROOT='<project>'
d=pd.read_csv(glob.glob(f'{ROOT}/data/OSD-457/*runsheet*.csv')[0],dtype=str)
x=d[d['Factor Value[Tissue]']=='Liver'].copy()
x['osd']='OSD-457'; x['sample']=x['Sample Name']; x['group']='457_'+x['Factor Value[Genotype]'].str.replace(' ','')+'_'+x['Factor Value[Spaceflight]'].str.replace(' ','')
x['tissue']='liver'; x['url']=x['read1_path']; x['paired']=x['paired_end']
x[['osd','sample','group','tissue','url','paired']].to_csv(ROOT+'/research_notes/NASA record verification/x4_fields_second_check/checks/e_samples2.tsv',sep='\t',index=False)
print(len(x))
