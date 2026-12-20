import pandas as pd, csv, re, glob
for osd,glds,tag in [(720,699,"E3"),(871,720,"E4"),(825,701,"E5")]:
    D=f"data/OSD-{osd}/"
    a=list(csv.DictReader(open(glob.glob(D+f"OSD-{osd}_metadata_OSD-{osd}-ISA/a_*")[0]),delimiter="\t"))
    rs=pd.read_csv(D+f"GLDS-{glds}_rna_seq_bulkRNASeq_v2_runsheet.csv").set_index("Sample Name")
    rows=o=pd.read_csv(f"fourth-batch-x8/checks/{tag.lower()}_rows.csv").set_index("GSM") if tag!="E3" else pd.read_csv("fourth-batch-x8/checks/e3_rows.csv").set_index("GSM")
    ok=0; dep=0; n=0
    for x in a:
        g=x["Sample Name"]; n+=1
        srs=re.search(r"(SRS\d+)",x["Raw Data File"]).group(1)
        ok+= srs==re.search(r"(SRS\d+)",rs.loc[g,"read1_path"]).group(1)
        dep+= int(x["Parameter Value[Read Depth]"])==int(o.loc[g,"nasa_read_depth"])
    print(f"OSD-{osd}: assay rows {n}; ISA Raw Data File SRS == runsheet SRS: {ok}; ISA Read Depth == QC read_depth: {dep}")
