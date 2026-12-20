import sys; sys.path.insert(0,'first-report-retest/retest/checks')
from common import *
import re, numpy as np
# B2 other contaminated
u=pd.read_csv(D+'OSD-379/GLDS-379_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
a=u.loc['ENSMUSG00000031972'].sort_values(ascending=False); print('B2 top Acta1',a.head(9).round(0).to_dict()); print(' median',u.loc['ENSMUSG00000031972'].median(), 'n>10000',(a>10000).sum())
u=pd.read_csv(D+'OSD-236/GLDS-236_rna_seq_Unnormalized_Counts.csv',index_col=0); a=u.loc['ENSMUSG00000029368'].sort_values(ascending=False); print('B3 236 top Alb',a.head(4).round(0).to_dict())
# B4
u=pd.read_csv(D+'OSD-949/GLDS-774_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
o=[c for c in u.columns if 'GSM7711936' not in c]; print('B4 medians others',u.loc['ENSMUSG00000022878',o].median(),u.loc['ENSMUSG00000061780',o].median(),'cols',u.shape[1])
# B5
for osd,f in [(759,'GLDS-665_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv'),(759,'GLDS-665_rna-seq_RSEM_Unnormalized_Counts.csv'),(758,'GLDS-664_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv')]:
    u=pd.read_csv(D+f'OSD-{osd}/'+f,index_col=0); cpm=u/u.sum()*1e6
    print('B5',osd,f,u.shape[1],'Acta1 median raw',u.loc['ENSMUSG00000031972'].median(),'cpm median',round(cpm.loc['ENSMUSG00000031972'].median(),1),'Mbp median',u.loc['ENSMUSG00000041607'].median())
# B6
u=pd.read_csv(D+'OSD-240/GLDS-240_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
c=[x for x in u.columns if 'Rep8_F8' in x and 'DSKN' in x and 'FLT' in x]; print('B6 240',c)
for g in ['ENSMUSG00000069045','ENSMUSG00000056673']:
    o=[x for x in u.columns if x not in c]; print('  ',g,u.loc[g,c].tolist(),'others range',u.loc[g,o].min(),u.loc[g,o].max())
u=pd.read_csv(D+'OSD-566/GLDS-567_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0); cpm=u/u.sum()*1e6
ys=[g for g in ['ENSMUSG00000069045','ENSMUSG00000056673','ENSMUSG00000069049','ENSMUSG00000015611'] if g in cpm.index]
print('B6 566 ycols',len(ys),list(u.columns))
print(pd.DataFrame({'Xist':cpm.loc['ENSMUSG00000086503'].round(1),'Y':cpm.loc[ys].sum().round(1)}).T.to_string())
# C14
s=s_table(952); tc='Parameter Value[Recording Time (UTC)]'; lc='Parameter Value[Recording Light Cycle]'
h=s[tc].str.extract(r'^(\d+):')[0].astype(int); print('C14 hours',h.value_counts().sort_index().to_dict())
x=s[(h.isin([2,3]))]; print(' hour 2-3 rows',len(x),x[lc].value_counts().to_dict(), 'dates',sorted(x['Parameter Value[Recording Date]'].unique()), 'time range',x[tc].min(),x[tc].max())
print(' light vs hour',pd.crosstab(h,s[lc]).to_string())
# C8
a=a_tables(44); 
for k,v in a.items(): print('C8',k,v.shape,[c for c in v.columns if 'Hybrid' in c or 'Extract' in c or 'Scan' in c], v[col(v,'Hybridization Assay')[0]].head(3).tolist() if col(v,'Hybridization Assay') else '')
# F5
for osd in [478,513,515,463,464,512,525]:
    s=s_table(osd); c=col(s,'RFID')[0] if col(s,'RFID') else None
    if c is None: print(osd,'no rfid'); continue
    t=s[c]; print('F5',osd,'3-digit tags rows',int(t.str.fullmatch(r'\d{3}').sum()),'distinct animals',s.loc[t.str.fullmatch(r'\d{3}'),'Source Name'].nunique(), sorted(set(t[t.str.fullmatch(r'\d{3}')]))[:5])
for osd in [576]:
    s=s_table(osd); c=col(s,'RFID')[0]; print('576 tags with leading zero rows',int(s[c].str.startswith('0').sum()))
# E1 spaced headings
sp=[]
for osd in [20,36,46,55,56,107,124,127,140,157,159,190]:
    s=s_table(osd); bad=[c for c in s.columns if re.search(r'\w \[',c)]; sp.append((osd,bad[:3]))
print('E1 spaced headings',sp)
# F1
for osd,g in [(714,638),(136,None),(304,None)]:
    f=glob.glob(D+f'OSD-{osd}/*SampleTable*.csv')
    if f: print('F1',osd,pd.read_csv(f[0]).iloc[:,1].unique()[:4])
