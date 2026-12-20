import pandas as pd
c=pd.read_csv('data/OSD-276/GLDS-276_GAmplicon_counts.tsv',sep='\t',index_col=0)
print(c.shape, list(c.columns)[:3])
paper={'SP1':(45902,1744),'SP2':(31612,1320),'SP3':(63958,2457),'SP4':(76198,2820),'SP5':(77843,1995),'SP6':(74023,2129),'SP7':(64782,1456),'SP8':(63280,4294),'SP9':(26831,1036),'SP10':(50418,1757),'SP11':(61306,1349),'SP12':(50416,1429),'SP13':(62567,1678),'SP14':(70418,2904),'SP15':(57715,2380)}
for s in paper:
    col=[x for x in c.columns if x==s or x.endswith('_'+s) or x.startswith(s+'_')]
    col=col[0] if col else s
    v=c[col]; print(s,col,'ASV richness',int((v>0).sum()),'reads',int(v.sum()),'paper seqs/OTUs',paper[s])
