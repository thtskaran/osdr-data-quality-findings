import pandas as pd, numpy as np, glob
R='data/'
def sexcheck(osd,f,sf):
    x=pd.read_csv(f,low_memory=False)
    sc=[c for c in x.columns if c.startswith('GSM')]
    if not sc: sc=[c for c in x.columns[10:]]
    s=pd.read_csv(sf,sep='\t')
    sexcol=[c for c in s.columns if 'Sex' in c or 'sex' in c][0]
    xi=x[x.SYMBOL=='XIST'][sc].mean(); ry=x[x.SYMBOL=='RPS4Y1'][sc].mean()
    gap=xi-ry
    print(osd,f.split('/')[-1],len(sc),'min|gap|',round(gap.abs().min(),2),'F by genes',int((gap>0).sum()))
    gs=pd.Series(np.where(gap>0,'Female','Male'),index=sc)
    s['key']=s['Sample Name'].astype(str)
    # match by GSM or by name containment
    rec={}
    for c in sc:
        k=c.split('_')[0]
        hit=s[s['key'].str.contains(k)]
        if len(hit)==0: hit=s[s['Source Name'].astype(str).str.contains(k)]
        if len(hit)>=1: rec[c]=hit[sexcol].iloc[0]
    r=pd.Series(rec)
    m=pd.concat([r,gs],axis=1,keys=['rec','gene']).dropna()
    print('  matched',len(m),'of',len(sc),'contradict',int((m.rec!=m.gene).sum()), m.rec.value_counts().to_dict())
    return m
for f,sf in [(glob.glob(R+'OSD-155/*normalized_expression*')[0],R+'OSD-155/OSD-155_metadata_E-GEOD-23515-v1-ISA/s_OSD-155.txt')]+\
  [(R+f'OSD-157/GLDS-157_array_normalized_expression_{a}_GLmicroarray.csv',R+'OSD-157/OSD-157_metadata_OSD-157-ISA/s_OSD-157.txt') for a in ['G4112A','G4112F']]:
    try: sexcheck(155 if '155' in f else 157,f,sf)
    except Exception as e: print('ERR',f,e)
