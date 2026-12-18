# Gene-level Nnt (ENSMUSG00000025453) CPM from NASA STAR counts, tissue-matched across studies of known substrain (controls) and MHU-3 (457, 690).
import pandas as pd, numpy as np, glob
g='ENSMUSG00000025453'
studies=[ # osd, gl, tissue, labelled/known substrain
 (463,463,'liver','6J (RR-23, Jackson)'),(242,242,'liver','6J (RR-9, Jackson)'),(48,48,'liver','6J (RR-1 NASA validation, Jackson)'),
 (47,47,'liver','6NTac (RR-1 CASIS, Taconic)'),(294,294,'liver','6NCrl (record says; Charles River)'),
 (513,513,'kidney','6J (RR-23)'),(771,674,'kidney','6NTac (RRRM-2)'),
 (421,421,'thymus','6J (RR-9)'),(244,244,'thymus','6NTac (record says)'),(515,515,'thymus','6J (RR-23)'),
 (457,457,'Liver','MHU-3 (record 6NCrl)'),(457,457,'Kidney','MHU-3 (record 6NCrl)'),(457,457,'thymus','MHU-3 (record 6NCrl)'),(457,457,'Spleen','MHU-3 (record 6NCrl)')]
out=[]
for osd,gl,tis,lab in studies:
    d=pd.read_csv(f'data/OSD-{osd}/GLDS-{gl}_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
    if g not in d.index: out.append((osd,tis,lab,'Nnt not in table')); continue
    cpm=d.loc[g]/d[~d.index.str.startswith('ERCC')].sum()*1e6
    if osd==457:
        rs=pd.read_csv('data/OSD-457/GLDS-457_rna_seq_bulkRNASeq_v2_runsheet.csv').set_index('Sample Name')
        for geno in ['Wild Type','Nrf2KO']:
            idx=rs[(rs['Factor Value[Tissue]']==tis)&(rs['Factor Value[Genotype]']==geno)].index
            out.append((osd,tis+' '+geno,lab,len(idx),round(cpm[idx].median(),2),round(cpm[idx].min(),2),round(cpm[idx].max(),2)))
    else:
        out.append((osd,tis,lab,d.shape[1],round(cpm.median(),2),round(cpm.min(),2),round(cpm.max(),2)))
        if osd==294: pass
O=pd.DataFrame(out,columns=['osd','tissue','substrain_label','n','median_cpm','min_cpm','max_cpm'][:len(out[0])] if len(set(map(len,out)))==1 else None)
print(O.to_string())
