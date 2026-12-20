import pandas as pd, numpy as np
ROOT="."; CK=ROOT+"/fifth-batch/checks/"
e=pd.read_csv(CK+"h5_ena_runs.tsv",sep="\t")
G=pd.read_csv(ROOT+"/downloads/GSE272168_lv_raw_counts_matrix.tsv.gz",sep="\t",index_col=0)
tot=G.sum()
e["geo_assigned"]=e.sample_title.map(tot); e["rate_title_pairing"]=e.geo_assigned/e.read_count
print("GEO matrix assigned counts / ENA read count, pairing by ENA sample title (80 samples): mean %.3f sd %.3f min %.3f max %.3f"%(e.rate_title_pairing.mean(),e.rate_title_pairing.std(),e.rate_title_pairing.min(),e.rate_title_pairing.max()))
m=pd.read_csv(CK+"h6_srs_mapping.csv"); bad=m[~m.srs_alias_equals_name]
# for the 8 rows: NASA's row name -> GEO title of NASA's name; read count of the data NASA holds (= ENA count of its SRS)
rows=[]
for _,r in bad.iterrows():
    t_name=r["Source Name"]; t_srs=r.sample_title      # GEO column named by the NASA label vs the GEO column named by the SRS's own GSM
    rows.append(dict(nasa_sample=r["Sample Name"],nasa_label=t_name,reads_held_by_nasa=r.read_count,reads_belong_to=t_srs,
        rate_if_reads_belong_to_nasa_label=round(tot[t_name]/r.read_count,3),rate_if_reads_belong_to_srs_owner=round(tot[t_srs]/r.read_count,3)))
o=pd.DataFrame(rows); print(o.to_string()); o.to_csv(CK+"h7_assigned_rate.csv",index=False)
