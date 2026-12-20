import pandas as pd, re, numpy as np
ROOT="."; CK=ROOT+"/fifth-batch/checks/"
e=pd.read_csv(CK+"h5_ena_runs.tsv",sep="\t")
r=pd.read_csv(ROOT+"/data/OSD-720/GLDS-699_rna_seq_bulkRNASeq_v2_runsheet.csv")
r["srs"]=r.read1_path.str.extract(r"(SRS\d+)")
q=pd.read_csv(ROOT+"/data/OSD-720/GLDS-699_rna_seq_qc_metrics_GLbulkRNAseq.csv").set_index("sample")
m=r.merge(e,left_on="srs",right_on="secondary_sample_accession",how="left")
m["nasa_read_depth"]=m["Sample Name"].map(q.read_depth)
m["srs_alias_equals_name"]=m["Sample Name"]==m.sample_alias
m["depth_equals_ena_srs"]=m.nasa_read_depth==m.read_count
# alternative: depth equals the ENA read count of the run whose alias is the GSM name
byalias=e.set_index("sample_alias").read_count
m["depth_equals_ena_by_gsm"]=m["Sample Name"].map(byalias)==m.nasa_read_depth
cols=["Sample Name","Source Name","srs","sample_alias","sample_title","nasa_read_depth","read_count","srs_alias_equals_name","depth_equals_ena_srs","depth_equals_ena_by_gsm"]
m[cols].to_csv(CK+"h6_srs_mapping.csv",index=False)
print("runsheet rows",len(m),"; SRS maps to a different GSM alias than the sample name:",int((~m.srs_alias_equals_name).sum()))
print(m.loc[~m.srs_alias_equals_name,cols].to_string())
print("NASA read_depth equals ENA read count of the SRS in its own runsheet row:",int(m.depth_equals_ena_srs.sum()),"of",len(m))
print("NASA read_depth equals ENA read count looked up by the GSM name:",int(m.depth_equals_ena_by_gsm.sum()),"of",len(m))
print("Source Name vs ENA title mismatches:",int((m["Source Name"]!=m.sample_title).sum()))
