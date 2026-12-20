# For each driver sample named by l4_outliers.py, list the genes that make NASA's log2FC and group means disagree most,
# with the sample's share of the group sum, and flag the tissue of origin of each gene by symbol prefix/known markers.
import glob, re, numpy as np, pandas as pd
R='data/'; OUT='third-batch/checks/'
W=pd.read_csv('<internal working file, not published>')
drivers={'OSD-245':['Mmus_C57-6T_LVR_BSL_ISS-T_Rep9_B8','Mmus_C57-6T_LVR_FLT_ISS-T_Rep1_F5','Mmus_C57-6T_LVR_FLT_ISS-T_Rep3_F9'],
 'OSD-426':['EU190'],'OSD-247':['Mmus_C57-6T_CLN_FLT_LAR_Rep10_F10','Mmus_C57-6T_CLN_BSL_LAR_Rep7_B8'],
 'OSD-464':['RR23_LNG_FLT_F8','RR23_LNG_GC_G8','RR23_LNG_VIV_V9'],'OSD-512':['RR23_ADR_FLT_F5','RR23_ADR_GC_G1_techrep1'],
 'OSD-540':['GSM6456097'],'OSD-511':['RRRM1_MG_FLT_LAR_YNG_FL2','RRRM1_MG_VIV_LAR_YNG_VL9','RRRM1_MG_GC_LAR_OLD_GL16','RRRM1_MG_FLT_LAR_OLD_FL3'],
 'OSD-397':['M21','M36','M22'],'OSD-255':['GSM3932696','GSM3932702','GSM3932694'],'OSD-525':['RR23_Cb_FLT_F6','RR23_Cb_VIV_V1']}
mang=lambda x: re.sub(r'[^A-Za-z0-9_.]','.',x)
lines=[]
def P(*a):
    s=' '.join(str(x) for x in a); print(s,flush=True); lines.append(s)
for study,drv in drivers.items():
    n=study.split('-')[1]; d=R+study+'/'
    f=glob.glob(d+'GLDS-*_rna_seq_differential_expression_GLbulkRNAseq.csv')[0]
    st=pd.read_csv(glob.glob(d+'GLDS-*_rna_seq_SampleTable_GLbulkRNAseq.csv')[0]); st.columns=['sample','group']
    w=W[(W.study==study)&(W.r_both_ge10<0.9)]
    lab={mang(x):x for x in set(w.a)|set(w.b)}; st['group']=[lab.get(g,g) for g in st['group']]; grp=dict(zip(st['sample'],st['group']))
    hdr=pd.read_csv(f,nrows=0).columns; sc=[c for c in hdr if c in grp]
    de=pd.read_csv(f,usecols=['ENSEMBL','SYMBOL']+sc+[c for c in hdr if c.startswith('Log2fc_')])
    P('\n=====',study)
    for s in drv:
        g=grp[s]; # pair partner: first weak pair containing the group
        pr=[r for r in w.itertuples() if r.a==g or r.b==g]
        if not pr: continue
        r=pr[0]; a,b=r.a,r.b
        sa=[x for x in sc if grp[x]==a]; sb=[x for x in sc if grp[x]==b]
        lfc=de[f'Log2fc_({a})v({b})'].values.astype(float)
        ma=de[sa].mean(axis=1).values; mb=de[sb].mean(axis=1).values; rec=np.log2((ma+1)/(mb+1)); dis=np.abs(rec-lfc)
        ok=(ma>=10)&(mb>=10)&np.isfinite(dis)
        idx=np.argsort(-np.where(ok,dis,-1))[:8]
        P(f'sample {s} (group [{g}]) vs pair [{a}] v [{b}]; top discordant genes (symbol, sample value, median of other samples in its group, share of group sum, NASA log2FC, recomputed log2 ratio):')
        others=[x for x in (sa if g==a else sb) if x!=s]
        for i in idx:
            sv=de.loc[i,s]; med=np.median(de.loc[i,others].values.astype(float)); tot=de.loc[i,sa if g==a else sb].sum()
            P('   ',de.SYMBOL[i],round(float(sv),1),round(float(med),1),round(float(sv/tot),2),round(float(lfc[i]),2),round(float(rec[i]),2))
open(OUT+'l4c_discordant_genes.out','w').write('\n'.join(lines))
