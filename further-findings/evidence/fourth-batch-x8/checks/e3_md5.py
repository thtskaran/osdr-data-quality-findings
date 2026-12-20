import pandas as pd
D="data/OSD-720/"
X="downloads/"
m=pd.read_csv(D+"GLDS-699_rna-seq_raw_md5sum_GLbulkRNAseq.tsv",sep="\t",header=None,names=["f","md5"])
m=m[m.f.str.contains("fastq")]
m["gsm"]=m.f.str.extract(r"(GSM\d+)"); m["read"]=m.f.str.extract(r"_(R[12])_raw")
ena=pd.read_csv(X+"ena.tsv",sep="\t")
e=[]
for _,r in ena.iterrows():
    a=r.fastq_md5.split(";")
    for k,x in enumerate(a): e.append((r.sample_alias,r.run_accession,r.secondary_sample_accession,k+1,x))
e=pd.DataFrame(e,columns=["ena_gsm","run","srs","n","md5"])
mm=m.merge(e,on="md5",how="left")
print("NASA raw fastq md5 rows",len(m),"found in ENA md5 list:",mm.ena_gsm.notna().sum())
mis=mm[mm.gsm!=mm.ena_gsm]
print(mis[["f","gsm","ena_gsm","run","srs","n","read"]].to_string())
