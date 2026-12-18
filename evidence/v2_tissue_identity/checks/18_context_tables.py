"""Context tables: study-level foreign medians; OSD-563 F1 technical metrics; OSD-759 (optic nerve) muscle fraction; thymus anatomy null; denominators."""
import sys; sys.path.insert(0,'<project>/research_notes/NASA record verification/v2_tissue_identity/checks')
import numpy as np, pandas as pd
from tilib import *
sm,cpm,genes,sym=load()
E=pd.read_csv(X+'estimates_all_annotated.csv')
T=['thymus','heart','liver','muscle','brain','kidney','colon','lung','spleen','adipose','blood']
pd.set_option('display.width',250); pd.set_option('display.max_rows',500)
# (a) study level
g=E.groupby(['study','cls'])
S=g[['f_home']+['x_'+t for t in T if t!='blood']].median()
S['n']=g.size(); S['n_flag']=g.flag.sum()
S.round(3).to_csv(X+'study_level.csv')
print('Studies whose median foreign family exceeds 0.10 (study-wide, not sample-specific):')
xs=['x_'+t for t in T if t!='blood']
hi=S[(S[xs].max(axis=1)>=0.10)]
print(hi[['n','f_home']+xs].round(2).to_string())
# (b) 563 F1
c=sm[(sm.study=='OSD-563')]
print('\nOSD-563: nuisance (mt/rRNA/7SK-like) read fraction and total counts per sample'); print(c[['sample','nuisance_frac','total_counts']].round(3).to_string())
print('cerebellum peers over all studies: nuisance_frac median %.2f, 95th %.2f; F1 = %.2f'%(sm[sm.cls=='cerebellum'].nuisance_frac.median(),sm[sm.cls=='cerebellum'].nuisance_frac.quantile(.95),sm[(sm.study=='OSD-563')&(sm['sample']=='RR10_Cb_FLT_WT_F1')].nuisance_frac.iloc[0]))
print('rank of F1 nuisance_frac among all %d samples: %d highest'%(len(sm),(sm.nuisance_frac>=sm[(sm.study=='OSD-563')&(sm['sample']=='RR10_Cb_FLT_WT_F1')].nuisance_frac.iloc[0]).sum()))
# (c) OSD-759
mk=pd.read_csv(X+'markers_final.csv'); gi={g_:i for i,g_ in enumerate(genes)}
gidx=np.array([gi[x] for x in mk.ensembl]); M=Model(sm,cpm,gidx)
Y=np.asarray(cpm[:,gidx])
names,Rm=M.design('cerebrum',exclude=('OSD-759',))
fr=[]
for i in sm.index[sm.study=='OSD-759']:
    b=wnnls(Y[i],Rm); fo,d=fractions(names,b,'cerebrum'); fr.append(d.get('muscle',0))
print('quantiles 5/25/50/75/95 of the muscle fraction:',np.round(np.percentile(fr,[5,25,50,75,95]),2).tolist())
print('\nOSD-759 (optic nerve): muscle fraction by NNLS with brain/others (home=brain family): median %.2f, range %.2f-%.2f, n=%d'%(np.median(fr),min(fr),max(fr),len(fr)))
s2e={}
for e,v in sym.items():
    for t_ in str(v).split('|'): s2e.setdefault(t_,e)
for gname in ['Mbp','Plp1','Mobp','Cnp','Acta1','Myh4','Ckm','Atp2a1','Tnnt3','Myh2','Myh1','Rho','Pde6b','Crx']:
    if gname not in s2e: continue
    j=gi[s2e[gname]]
    print('  %-6s median CPM: OSD-759 ON %8.1f | OSD-758 retina %8.1f | OSD-525 cerebellum %8.1f | muscle(all) %8.1f'%(gname,np.median(np.asarray(cpm)[(sm.study=='OSD-759').values,j]),np.median(np.asarray(cpm)[(sm.study=='OSD-758').values,j]),np.median(np.asarray(cpm)[(sm.study=='OSD-525').values,j]),np.median(np.asarray(cpm)[(sm.cls=='muscle').values,j])))
# (d) thymus anatomy null
th=E[E.cls=='thymus']
print('\nThymus samples: foreign family fractions by study (median, 90th, max) for samples NOT flagged')
for st,gg in th[~th.flag].groupby('study'):
    print(st,'n=%d'%len(gg),' '.join('%s %.2f/%.2f/%.2f'%(t,gg['x_'+t].median(),gg['x_'+t].quantile(.9),gg['x_'+t].max()) for t in ['heart','lung','muscle','liver','adipose','spleen','blood']))
print('all thymus samples (including flagged) heart/lung/muscle/liver fractions: quantiles 50/90/95/max')
for t in ['heart','lung','muscle','liver','adipose','spleen']:
    print('  ',t,th['x_'+t].quantile([.5,.9,.95,1]).round(3).tolist())
# (e) denominators
cat=pd.read_csv('<project>/catalogue/samples.csv')
tis=sm[~sm.cls.isin(['cells','tumor'])]
base=tis['sample'].str.replace(r'\|.*$','',regex=True).str.replace(r'_techrep\d+$','',regex=True).str.replace(r'_(no|w)ERCC','',regex=True)
print('\nDenominators: columns in tables',len(sm),'; excluding cell lines/tumour',len(tis),'; unique (study, sample after removing technical-replicate / prep suffixes)',len(set(zip(tis.study,base))))
print('catalogue mouse RNA-seq-with-counts studies',sm.study.nunique())
