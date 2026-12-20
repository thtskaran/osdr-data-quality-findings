# usage: runlevel.py OSD GLDS ENA_TSV GSM_DIR OUT_PREFIX  (compares NASA runsheet SRS with archive records)
import sys, pandas as pd, re, glob, os
osd,glds,enaf,gdir,outp=sys.argv[1:6]
D=f"data/OSD-{osd}/"
rs=pd.read_csv(D+f"GLDS-{glds}_rna_seq_bulkRNASeq_v2_runsheet.csv")
rs["nasa_srs"]=rs.read1_path.str.extract(r"(SRS\d+)"); rs["nasa_srs2"]=rs.read2_path.str.extract(r"(SRS\d+)")
assert (rs.nasa_srs==rs.nasa_srs2).all()
qc=pd.read_csv(D+f"GLDS-{glds}_rna_seq_qc_metrics_GLbulkRNAseq.csv",usecols=["sample","read_depth"]).set_index("sample")
ena=pd.read_csv(enaf,sep="\t")
geo={}
for f in glob.glob(gdir+"/GSM*.txt"):
    g=os.path.basename(f)[:-4]; t=open(f).read()
    m=re.search(r"term=(SRX\d+)",t); geo[g]=(m.group(1) if m else None, re.search(r"!Sample_title = (.*)",t).group(1))
byg=ena.groupby("sample_alias").agg(n=("run_accession","count"),run=("run_accession","first"),srx=("experiment_accession","first"),srs=("secondary_sample_accession","first"),reads=("read_count","sum"),title=("sample_title","first"))
srs2=ena.set_index("secondary_sample_accession")
fv=[c for c in rs.columns if c.startswith("Factor Value")]
rows=[]
for _,r in rs.iterrows():
    g=r["Sample Name"]; e=byg.loc[g]
    own_of_nasa=srs2.sample_alias.get(r.nasa_srs)
    rows.append(dict(GSM=g,source=r["Source Name"],group="|".join(str(r[c]) for c in fv),geo_title=geo[g][1],nasa_srs=r.nasa_srs,archive_srs_of_gsm=e.srs,srs_ok=r.nasa_srs==e.srs,
        geo_srx=geo[g][0],ena_srx=e.srx,geo_vs_ena_srx_ok=geo[g][0]==e.srx,gsm_that_archive_says_owns_nasa_srs=own_of_nasa,run_of_nasa_srs=srs2.run_accession.get(r.nasa_srs),
        own_run=e.run,nasa_read_depth=qc.read_depth.get(g),ena_reads_own=e.reads,ena_reads_nasa_srs=srs2.read_count.get(r.nasa_srs)))
o=pd.DataFrame(rows); o.to_csv(outp+"_rows.csv",index=False)
print(f"OSD-{osd}: rows {len(o)}; NASA SRS == archive SRS of that GSM: {o.srs_ok.sum()}; GEO SRX == ENA SRX: {o.geo_vs_ena_srx_ok.sum()}")
print("QC read_depth == ENA reads of own run:",(o.nasa_read_depth==o.ena_reads_own).sum()," == ENA reads of NASA's SRS run:",(o.nasa_read_depth==o.ena_reads_nasa_srs).sum())
print("GSMs with >1 run:",(byg.n.loc[o.GSM]>1).sum()," GSMs in archive project not in NASA runsheet:",sorted(set(byg.index)-set(o.GSM)))
pd.set_option("display.width",300); pd.set_option("display.max_columns",40)
b=o[~o.srs_ok]
print(b.drop(columns=["geo_srx","ena_srx","run_of_nasa_srs","own_run"]).to_string())
