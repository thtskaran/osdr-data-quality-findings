import pandas as pd, numpy as np, glob
R='data/'
def load(osd):
    d=R+f'OSD-{osd}/'
    f=glob.glob(d+'*array_normalized_expression_GLmicroarray.csv')[0]
    x=pd.read_csv(f,low_memory=False)
    s=pd.read_csv(glob.glob(d+f'OSD-{osd}_metadata*/s_OSD-{osd}.txt')[0],sep='\t')
    st=pd.read_csv(glob.glob(d+'*SampleTable_GLmicroarray.csv')[0])
    return x,s,st
for osd in [152,157,155]:
    x,s,st=load(osd)
    sc=[c for c in x.columns if c.startswith('GSM')]
    print(osd,len(sc),'xist rows',(x.SYMBOL=='XIST').sum(),'rps4y1',(x.SYMBOL=='RPS4Y1').sum(),'fdxr',(x.SYMBOL=='FDXR').sum())
    xi=x[x.SYMBOL=='XIST'][sc].mean(); ry=x[x.SYMBOL=='RPS4Y1'][sc].mean()
    gap=(xi-ry)
    print(' min |XIST-RPS4Y1|',gap.abs().min(), 'n female by genes',(gap>0).sum())
    s['gsm']=s['Sample Name'].str.extract(r'(GSM\d+)')
    sexcol=[c for c in s.columns if 'Sex' in c][0]
    rec=s.set_index('gsm')[sexcol]
    gene_sex=pd.Series(np.where(gap>0,'Female','Male'),index=[c.split('_')[0] for c in sc])
    m=pd.concat([rec,gene_sex],axis=1,keys=['rec','gene']).dropna()
    print(' compared',len(m),'contradict',int((m.rec!=m.gene).sum()),'rec counts',m.rec.value_counts().to_dict(),'gene counts',m.gene.value_counts().to_dict())
    print(' cross: rec F gene M',int(((m.rec=='Female')&(m.gene=='Male')).sum()),'rec M gene F',int(((m.rec=='Male')&(m.gene=='Female')).sum()))
    if osd==152:
        gs=list(m.index)
        print(' GSM225984-88 rec',list(rec.loc[[f'GSM{i}' for i in range(225984,225989)]]),'XIST',xi.iloc[:5].round(1).tolist(),'RPS4Y1',ry.iloc[:5].round(1).tolist())
        print(' GSM225989-93 rec',list(rec.loc[[f'GSM{i}' for i in range(225989,225994)]]),'XIST',xi.iloc[5:10].round(1).tolist(),'RPS4Y1',ry.iloc[5:10].round(1).tolist())
        fd=x[x.SYMBOL=='FDXR'][sc].mean(); fd.index=[c.split('_')[0] for c in sc]
        print(' FDXR lowest10',fd.sort_values().head(10).round(1).to_dict(), '11th',fd.sort_values().iloc[10].round(1))
        grp=st.set_index(st.columns[0])[st.columns[1]]; grp.index=[c.split('_')[0] for c in grp.index]
        print(grp.loc[fd.sort_values().head(10).index].to_dict())
        for g in ['GSM226006','GSM226011','GSM226026','GSM226015','GSM226009','GSM226014','GSM226024']:
            print(g,round(fd[g],1),grp[g])
