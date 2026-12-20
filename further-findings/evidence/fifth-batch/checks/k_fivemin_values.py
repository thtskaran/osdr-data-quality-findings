import pandas as pd, numpy as np
R="data/"
def get(p,ids,cols=None):
    d=pd.read_csv(p,index_col=0); return d.loc[ids]
ids=["ENSMUSG00000057003","ENSMUSG00000031972"]
d=get(R+"OSD-379/GLDS-379_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv",ids)
print("OSD-379 Myh4, Acta1 (RSEM counts); study median:",d.median(1).round(0).tolist())
for c in ["GC_LAR_YNG_GL5","FLT_ISS-T_OLD_FI17","VIV_LAR_YNG_VL1","VIV_ISS-T_OLD_VI14","FLT_ISS-T_OLD_FI16","VIV_ISS-T_OLD_VI16","BSL_ISS-T_YNG_BI16","FLT_ISS-T_YNG_FI10"]:
    print("  ","RR8_LVR_"+c,d["RR8_LVR_"+c].round(0).astype(int).tolist())
d=get(R+"OSD-48/GLDS-48_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv",ids)
print("OSD-48 median",d.median(1).round(0).tolist())
for c in ["Mmus_C57-6J_LVR_GC_I_Rep2_M32","Mmus_C57-6J_LVR_FLT_I_Rep1_M21","Mmus_C57-6J_LVR_GC_I_Rep1_M31"]: print("  ",c,d[c].round(0).astype(int).tolist())
d=get(R+"OSD-720/GLDS-699_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv",["ENSMUSG00000086503","ENSMUSG00000069045"])
print("OSD-720 Xist, Ddx3y counts:"); 
for c in ["GSM8394997","GSM8394998","GSM8394999","GSM8395000"]: print("  ",c,d[c].round(1).tolist())
