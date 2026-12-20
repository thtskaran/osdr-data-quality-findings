# Share of reads from a foreign-tissue gene set, per sample (RSEM unnormalised counts), for the studies where l4c named foreign-tissue genes.
# FLAG rule fixed before running: share > 10 x median(share of all other columns) AND share > 0.1% of counted reads.
import glob, numpy as np, pandas as pd
R='data/'; OUT='third-batch/checks/'
sets={
 'OSD-245':{'skeletal_muscle':['Ttn','Tnni2','Cmya5','Ryr1','Obscn','Mylpf','Flnc','Acta1','Myh4','Myh1','Myh2','Ckm','Mb','Tcap','Tnnt3','Tnnc2','Atp2a1','Mybpc1']},
 'OSD-247':{'pancreas':['Try4','Try5','Prss2','Ctrb1','Cela1','Cela2a','Cela3b','Cpa1','Cpa2','Pnlip','Reg1','Pla2g1b','Amy2a5','Cel','Cpb1','Ctrl']},
 'OSD-464':{'skeletal_muscle':['Myh4','Myh8','Myh1','Myh2','Acta1','Tnnc2','Mybpc1','Ckm','Tnnt3','Mylpf','Atp2a1'],'epidermis_foregut_epithelium':['Sprr3','Defb4','Serpinb3a','Hrnr','Dsc1','Cnfn','Krt1','Krt10','Krt14','Krt5','Lor','Flg']},
 'OSD-512':{'gut_pancreas':['S100g','Spink1','Cyp2j11','Muc13','Reg1','Try4','Ctrb1','Cela1','Pnlip','Cpa1']},
 'OSD-511':{'hair_follicle_keratins':['Krt25','Krt71','Krt73','Krt85','Krt27','Krt28','Dsg4','Krt31','Krt32','Krt35','Krt81','Krt83','Krt86']},
 'OSD-525':{'kidney':['Kap','Umod','Cyp2j5','Acsm2','Slc34a1','Lrp2','Slc22a6','Slc22a8','Cdh16','Aqp2']},
 'OSD-397':{'ocular_surface_epidermis':['Krt14','Krt1','Krt5','Spink5','Anxa8','Lypd3','Krt10','Krt12','Krt13','Lor','Flg'],'lens':['Mip','Gja8','Cryaa','Cryab','Crybb2','Cryga','Crygb','Crygc','Crygd','Crygs'],'skeletal_muscle':['Myh4','Acta1','Atp2a1','Ckm','Tnnt3']},
 'OSD-255':{'ocular_surface_epidermis':['Krt14','Krt1','Krt5','Spink5','Anxa8','Lypd3','Slurp1','Aldh3a1','Krt12','Krt13'],'lens':['Mip','Gja8','Cryaa','Cryab','Crybb2','Cryga','Crygb','Crygc','Crygd','Crygs'],'skeletal_muscle':['Myh4','Acta1','Atp2a1','Ckm','Tnnt3']},
}
rows=[];lines=[]
for study,ss in sets.items():
    d=R+study+'/'; g=study.split('-')[1]
    cnt=pd.read_csv(glob.glob(d+'GLDS-*_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv')[0],index_col=0)
    sym=pd.read_csv(glob.glob(d+'GLDS-*_rna_seq_differential_expression_GLbulkRNAseq.csv')[0],usecols=['ENSEMBL','SYMBOL']).drop_duplicates('ENSEMBL').set_index('ENSEMBL').SYMBOL
    inv={}
    for e,s in sym.items():
        if isinstance(s,str):
            for t in s.split('|'): inv.setdefault(t,e)
    tot=cnt.sum()
    for name,genes in ss.items():
        ids=[inv[x] for x in genes if x in inv and inv[x] in cnt.index]
        sh=cnt.loc[ids].sum()/tot
        for s in cnt.columns:
            med=sh.drop(s).median()
            rows.append((study,name,s,len(ids),sh[s],med,sh[s]/max(med,1e-7),bool(sh[s]>10*med and sh[s]>0.001)))
        fl=[(s,round(100*sh[s],2)) for s in cnt.columns if sh[s]>10*sh.drop(s).median() and sh[s]>0.001]
        lines.append(f'{study} {name}: {len(ids)}/{len(genes)} genes; median share of columns {100*sh.median():.4f}%; flagged {len(fl)} of {len(cnt.columns)}: {fl}')
        print(lines[-1],flush=True)
pd.DataFrame(rows,columns=['study','gene_set','sample','n_genes','share','median_share_others','ratio','flag']).to_csv(OUT+'l4d_foreign_shares.csv',index=False)
open(OUT+'l4d_foreign_shares.out','w').write('\n'.join(lines))
