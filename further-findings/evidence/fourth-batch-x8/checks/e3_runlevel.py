import pandas as pd, numpy as np, re, glob, os
D="data/OSD-720/"
X="downloads/"
rs=pd.read_csv(D+"GLDS-699_rna_seq_bulkRNASeq_v2_runsheet.csv")
rs["nasa_srs"]=rs.read1_path.str.extract(r"(SRS\d+)")
rs["nasa_srs_r2"]=rs.read2_path.str.extract(r"(SRS\d+)")
qc=pd.read_csv(D+"GLDS-699_rna_seq_qc_metrics_GLbulkRNAseq.csv",usecols=["sample","read_depth","raw_total_sequences_f","raw_total_sequences_r"]).set_index("sample")
ena=pd.read_csv(X+"ena.tsv",sep="\t")
# GEO side
geo={}
for f in glob.glob(X+"gsm/GSM*.txt"):
    g=os.path.basename(f)[:-4]; t=open(f).read()
    m=re.search(r"term=(SRX\d+)",t); geo[g]=(m.group(1) if m else None, re.search(r"!Sample_title = (.*)",t).group(1))
ena_by_gsm=ena.groupby("sample_alias").agg(runs=("run_accession","count"),ena_run=("run_accession","first"),ena_srx=("experiment_accession","first"),ena_srs=("secondary_sample_accession","first"),ena_reads=("read_count","sum"),title=("sample_title","first"))
srs2gsm=ena.set_index("secondary_sample_accession").sample_alias.to_dict()
srs2reads=ena.set_index("secondary_sample_accession").read_count.to_dict()
rows=[]
for _,r in rs.iterrows():
    g=r["Sample Name"]; e=ena_by_gsm.loc[g]
    q=qc.loc[g]
    true_gsm_of_nasa_srs=srs2gsm.get(r.nasa_srs)
    rows.append(dict(GSM=g,group=f'{r["Factor Value[Sex]"]}|{r["Factor Value[Ionizing Radiation]"]}|{r["Factor Value[Time of Sample Collection After Treatment]"]}',source=r["Source Name"],geo_title=geo[g][1],
        nasa_srs=r.nasa_srs,ena_srs_of_gsm=e.ena_srs,srs_match=(r.nasa_srs==e.ena_srs),geo_srx=geo[g][0],ena_srx_of_gsm=e.ena_srx,srx_match=(geo[g][0]==e.ena_srx),
        gsm_that_owns_nasa_srs=true_gsm_of_nasa_srs,ena_reads_own=e.ena_reads,nasa_read_depth=q.read_depth,nasa_raw_total_f=q.raw_total_sequences_f,
        ena_reads_of_nasa_srs=srs2reads.get(r.nasa_srs),n_runs=e.runs))
o=pd.DataFrame(rows)
o["depth_eq_own"]=o.nasa_read_depth==o.ena_reads_own
o["depth_eq_nasa_srs"]=o.nasa_read_depth==o.ena_reads_of_nasa_srs
o.to_csv("fourth-batch-x8/checks/e3_rows.csv",index=False)
pd.set_option("display.width",300); pd.set_option("display.max_columns",40); pd.set_option("display.max_rows",100)
print("rows",len(o),"srs_match",o.srs_match.sum(),"srx_match",o.srx_match.sum(),"depth==ENA own",o.depth_eq_own.sum(),"depth==ENA of NASA srs",o.depth_eq_nasa_srs.sum(),"multi-run GSMs",(o.n_runs>1).sum())
print("NASA r1 srs == r2 srs all:",(rs.nasa_srs==rs.nasa_srs_r2).all())
bad=o[~o.srs_match]
print(bad[["GSM","group","geo_title","nasa_srs","ena_srs_of_gsm","gsm_that_owns_nasa_srs","nasa_read_depth","ena_reads_own","ena_reads_of_nasa_srs"]].to_string())
