"""Assemble sample table (tissue class, family, recorded sex/strain) and CPM matrix for all mouse RNA-seq samples on disk."""
import numpy as np, pandas as pd, glob, re
ROOT='<project>'
X=ROOT+'/external/verification/v2_tissue_identity/'
man=pd.read_csv(X+'counts/manifest.csv')
cat=pd.read_csv(ROOT+'/catalogue/samples.csv')
stu=pd.read_csv(ROOT+'/catalogue/studies.csv').set_index('study')
uni=np.load(X+'counts/universe.npy')
# class by study (study-level), and by sample material for multi-tissue studies
S={}
def setc(ids,c):
    for i in ids: S['OSD-%d'%i]=c
setc([47,48,49,137,168,173,235,242,245,273,294,322,379,463,686],'liver')
setc([141,201,211,246,272,288,420,506],'spleen')
setc([244,289,421,515],'thymus')
setc([248,464,900],'lung')
setc([270,580,599,720,825,881],'heart')
setc([99,103,105,236,326,401,419,665,666,876,880,101],'muscle')
setc([104,274,295,714,770,935,949,955],'soleus')
setc([576],'muscle')
setc([102,163,253,462,513,771],'kidney')
setc([202,352],'brain'); setc([611,374,562,564],'hippocampus'); setc([525,561,563],'cerebellum'); setc([612,613],'cerebrum')
setc([98,161,512,566],'adrenal')
setc([100,162],'eye'); setc([194,203,255,397,758],'retina'); setc([759],'optic_nerve')
setc([237,238,239,240,241,243,254],'skin')
setc([247,667],'colon'); setc([899],'cecum')
setc([214,690],'bone_marrow'); setc([467,1003],'bone'); setc([511],'mammary'); setc([813],'placenta'); setc([719],'blood')
setc([318],'tumor'); setc([426,792,901],'cells')
fam={'soleus':'muscle','muscle':'muscle','cerebellum':'brain','hippocampus':'brain','cerebrum':'brain','brain':'brain','retina':'eye','eye':'eye','cecum':'colon'}
M={'Liver':'liver','Spleen':'spleen','thymus':'thymus','Kidney':'kidney','Cerebrum':'cerebrum','white adipose tissue':'wat','brown adipose tissue':'bat','Temporal Bone':'bone','Mandible':'bone'}
rows=[]
cm=cat.set_index(['study','sample'])
for _,r in man.iterrows():
    s=r['study']; samp=r['sample']; key=(s,samp.split('|')[0])
    c=S.get(s)
    sex=strain=''
    if key in cm.index:
        x=cm.loc[key]
        if isinstance(x,pd.DataFrame): x=x.iloc[0]
        sex=x['sex']; strain=x['strain']; mat=x['material']; grp=x['group']
        if c is None: c=M.get(mat,'?'+mat)
    else: mat=grp=''
    if s=='OSD-164' and key in cm.index: c='liver' if mat=='Liver' else 'spleen'
    if c is None: c='?'
    rows.append(dict(study=s,sample=samp,cls=c,family=fam.get(c,c),sex=sex,strain=strain,material=mat,group=grp,total_counts=r['total_counts']))
sm=pd.DataFrame(rows)
print(sm.groupby('cls').agg(n=('sample','size'),studies=('study','nunique')).sort_values('n',ascending=False))
print(sm[sm.cls.str.startswith('?')].groupby(['study','cls']).size())
# CPM
cpm=np.zeros((len(sm),len(uni)),dtype=np.float32)
i=0
for s in man.study.unique():
    z=np.load(X+'counts/%s.npz'%s,allow_pickle=True); c=z['counts']; tot=z['totals']  # genes x samples
    n=c.shape[1]
    cpm[i:i+n]=(c/np.maximum(tot,1)[None,:]*1e6).T
    assert list(z['samples'])==list(sm['sample'].iloc[i:i+n]), s
    i+=n
sm.to_csv(X+'samples_meta.csv',index=False)
np.save(X+'cpm.npy',cpm)
print(cpm.shape)
