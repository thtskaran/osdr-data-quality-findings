# Reconciliation 1: same OSD-245 / OSD-247 columns, share of counted reads under the first check's gene set, the second check's gene set, their union and their intersection.
import pandas as pd
OUT='third-batch/consolidation/checks/r1_marker_sets.out'
S={
'245':{'T':['Ttn','Tnni2','Cmya5','Ryr1','Obscn','Mylpf','Flnc','Acta1','Myh4','Myh1','Myh2','Ckm','Mb','Tcap','Tnnt3','Tnnc2','Atp2a1','Mybpc1'],
       'C':['Acta1','Ckm','Myh1','Myh2','Myh4','Tnnt3','Tnni2','Tnnc2','Mylpf','Myl1','Atp2a1','Pvalb','Actn3','Casq1'],
       'cols':['Mmus_C57-6T_LVR_BSL_ISS-T_Rep9_B8','Mmus_C57-6T_LVR_FLT_ISS-T_Rep1_F5','Mmus_C57-6T_LVR_FLT_ISS-T_Rep3_F9']},
'247':{'T':['Try4','Try5','Prss2','Ctrb1','Cela1','Cela2a','Cela3b','Cpa1','Cpa2','Pnlip','Reg1','Pla2g1b','Amy2a5','Cel','Cpb1','Ctrl'],
       'C':['Cela1','Cela2a','Cela3b','Cpa1','Cpa2','Cpb1','Prss2','Try4','Try5','Pnlip','Pnliprp1','Ctrb1','Ctrl','Cel','Pla2g1b','Reg1','Ins1','Ins2','Gcg','Clps','Amy2a5'],
       'cols':['Mmus_C57-6T_CLN_FLT_LAR_Rep10_F10','Mmus_C57-6T_CLN_BSL_LAR_Rep7_B8','Mmus_C57-6T_CLN_BSL_LAR_Rep8_B9']}}
out=[]
for osd,d in S.items():
    p=f'data/OSD-{osd}/GLDS-{osd}_rna_seq_'
    de=pd.read_csv(p+'differential_expression_GLbulkRNAseq.csv',usecols=['ENSEMBL','SYMBOL']).drop_duplicates('ENSEMBL').set_index('ENSEMBL').SYMBOL
    c=pd.read_csv(p+'RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
    sym=de.reindex(c.index); tot=c.sum()
    toks={}
    for e,s in sym.items():
        if isinstance(s,str):
            for t in s.split('|'): toks.setdefault(t,[]).append(e)
    sets={'T(first)':d['T'],'C(second)':d['C'],'union':sorted(set(d['T'])|set(d['C'])),'intersection':sorted(set(d['T'])&set(d['C']))}
    for nm,g in sets.items():
        # exact match on whole SYMBOL string (second checker) vs token match (first verifier)
        ex=[e for e in c.index if sym.get(e) in g]
        tk=[e for x in g for e in toks.get(x,[]) if e in c.index]
        for label,ids in (('exact-symbol',ex),('token',sorted(set(tk)))):
            sh=c.loc[ids].sum()/tot*100
            out.append(f'OSD-{osd} set={nm} ({len(set(g))} named, {len(ids)} found, {label}): '+'; '.join(f'{k.split("_")[-1]} {sh[k]:.3f}%' for k in d['cols'])+f'; median of all columns {sh.median():.4f}%')
open(OUT,'w').write('\n'.join(out)); print('\n'.join(out))
