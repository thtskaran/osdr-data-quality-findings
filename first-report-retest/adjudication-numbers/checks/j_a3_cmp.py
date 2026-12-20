import pandas as pd
R='downloads/'
o=pd.read_csv(R+'x2_tissue_second_check/de/244_all_F30_vs_G30.csv.gz',index_col=0)
for t in ['all','minus2']:
    f=pd.read_csv(R+f'deep/F1/de_244_{t}_p10_a0.1.csv',index_col=0)
    o2=pd.read_csv(R+'x2_tissue_second_check/de/244_%s_F30_vs_G30.csv.gz'%('all' if t=='all' else 'excl_2named_flightLAR'),index_col=0)
    j=o2.join(f,rsuffix='_f',how='outer')
    print(t,'orig genes',len(o2),'F1 genes',len(f),'only orig',(~o2.index.isin(f.index)).sum(),'only F1',(~f.index.isin(o2.index)).sum())
    print(' sig orig',(o2.padj<.05).sum(),'sig F1',(f.padj<.05).sum(),'both',((j.padj<.05)&(j.padj_f<.05)).sum())
    print(' n padj notna orig',o2.padj.notna().sum(),'F1',f.padj.notna().sum())
    b=j.dropna(subset=['log2FoldChange','log2FoldChange_f'])
    print(' lfc max abs diff',(b.log2FoldChange-b.log2FoldChange_f).abs().max())
    print(' ERCC in F1:',sum(str(i).startswith('ERCC') for i in f.index),'in orig',sum(str(i).startswith('ERCC') for i in o2.index))
