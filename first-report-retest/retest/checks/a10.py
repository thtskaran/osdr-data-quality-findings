import pandas as pd, numpy as np, re, glob
D='data/OSD-719/'
rs=pd.read_csv(D+'GLDS-641_rna_seq_bulkRNASeq_v2_runsheet.csv')
a=pd.read_csv(glob.glob(D+'OSD-719_metadata*/a_OSD-719*rna-seq*')[0],sep='\t')
rs['run_r1']=rs.read1_path.str.extract(r'rna-seq_(D\d+_S\d+)')[0]
a['asy']=a['Raw Data File'].str.extract(r'rna-seq_(D\d+_S\d+)')[0]
m=rs[['Sample Name','Factor Value[Sex]','Factor Value[Ionizing Radiation]','run_r1']].merge(a[['Sample Name','asy']],on='Sample Name')
m['same']=m.run_r1==m.asy
print(m.to_string()); print('differ',int((~m.same).sum()),'of',len(m))
sz={}
import json
for l in open('manifest/files.jsonl'):
    if '"OSD-719"' in l:
        j=json.loads(l)
        mm=re.search(r'(D\d+_S\d+)_L001_R1_raw',j['file_name'])
        if mm and j['file_name'].endswith('fastq.gz'): sz[mm.group(1)]=j['file_size']
print(sz)
tr={}
for f in glob.glob(D+'*_R1_GLbulkRNAseq_trimming_report.txt'):
    t=open(f).read(); sn=re.search(r'rna_seq_(\d+)_R1',f).group(1)
    tr[sn]=int(re.search(r'Total reads processed:\s+([\d,]+)',t).group(1).replace(',',''))
print('reads by sample (NASA trimming reports)',tr)
m['sample']=m['Sample Name'].astype(str)
m['reads']=m['sample'].map(tr)
m['bytes_run']=m.run_r1.map(sz); m['bytes_asy']=m.asy.map(sz)
m['bpr_run']=m.bytes_run/m.reads; m['bpr_asy']=m.bytes_asy/m.reads
print(m[['sample','run_r1','asy','reads','bpr_run','bpr_asy']].round(1).to_string())
for c in ['bpr_run','bpr_asy']: print(c,'min',m[c].min().round(1),'max',m[c].max().round(1),'spread (max-min)/mean',((m[c].max()-m[c].min())/m[c].mean()).round(3),'cv',(m[c].std()/m[c].mean()).round(3))
n=pd.read_csv(D+'GLDS-641_rna_seq_Normalized_Counts_GLbulkRNAseq.csv',index_col=0)
u=pd.read_csv(D+'GLDS-641_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
cpm=u/u.sum()*1e6
ys={'Ddx3y':'ENSMUSG00000069045','Kdm5d':'ENSMUSG00000056673','Eif2s3y':'ENSMUSG00000069049','Uty':'ENSMUSG00000015611'}
ys={k:v for k,v in ys.items() if v in cpm.index}
x=cpm.loc['ENSMUSG00000086503']; y=cpm.loc[list(ys.values())].sum()
sx=pd.read_csv(D+'GLDS-641_rna_seq_SampleTable_GLbulkRNAseq.csv',index_col=0)
out=pd.DataFrame({'Xist_cpm':x.round(1),'Ygenes_cpm':y.round(1)}); out['group']=sx.iloc[:,0] if sx.shape[1]>0 else ''
out=out.join(m.set_index('sample')[['Factor Value[Sex]']])
print(out.to_string())
