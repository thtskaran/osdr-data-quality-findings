import pandas as pd, csv, re
D="data/OSD-391/GLDS-391_metadata_GLDS-391-ISA/"
X="downloads/ena.tsv"
s=list(csv.DictReader(open(D+"s_GLDS-391.txt"),delimiter="\t")); a=list(csv.DictReader(open(D+"a_GLDS-391_genome-sequencing_nucleotide-sequencing_illumina.txt"),delimiter="\t"))
ena=pd.read_csv(X,sep="\t"); print("ENA runs",len(ena),"distinct samples",ena.sample_alias.nunique())
byrun=ena.set_index("run_accession")
bio={r["Sample Name"]:r["Comment[BioSample accession ]"] for r in s}
org={r["Sample Name"]:r["Characteristics[Organism]"] for r in s}
rows=[]
for r in a:
    n=r["Sample Name"]; srr=re.findall(r"(SRR\d+)",r["Raw Data File"]); assert len(set(srr))==1; srr=srr[0]
    e=byrun.loc[srr]; own=ena[ena.sample_alias==n]
    ownsp=own.sample_title.iloc[0].replace("Microbe sample from ","") if len(own) else None
    rows.append(dict(isolate=n,nasa_organism=org[n],nasa_biosample=bio[n],nasa_srr=srr,archive_isolate_of_that_srr=e.sample_alias,archive_biosample_of_srr=e.sample_accession,archive_species_of_srr=e.sample_title.replace("Microbe sample from ",""),
        archive_srr_of_isolate=";".join(own.run_accession),archive_biosample_of_isolate=";".join(own.sample_accession),archive_species_of_isolate=ownsp,
        alias_ok=(e.sample_alias==n),biosample_ok=(e.sample_accession==bio[n]),species_of_srr_eq_nasa_org=(e.sample_title.replace("Microbe sample from ","")==org[n]),
        reads_srr=e.read_count if "read_count" in e else None))
o=pd.DataFrame(rows); o.to_csv("fourth-batch-x8/checks/e7_rows.csv",index=False)
pd.set_option("display.width",300); pd.set_option("display.max_rows",100)
print("rows",len(o),"isolate name matches archive's isolate of that SRR:",o.alias_ok.sum(),"| NASA BioSample == archive BioSample of the SRR:",o.biosample_ok.sum())
print("isolates without any ENA run under their own name:",(o.archive_srr_of_isolate=="").sum())
b=o[~o.alias_ok]
print(b[["isolate","nasa_organism","nasa_srr","archive_isolate_of_that_srr","archive_species_of_srr","archive_srr_of_isolate"]].to_string())
print("mismatched rows:",len(b)," of which SRR's archive species != NASA organism field:",(~b.species_of_srr_eq_nasa_org).sum())
# is it a permutation? every ENA run used once?
print("SRRs used by NASA unique:",o.nasa_srr.nunique(),"; archive runs not used by NASA:",sorted(set(ena.run_accession)-set(o.nasa_srr)))
print("NASA sample-table BioSample == archive BioSample of the isolate (by name):",(o.nasa_biosample==o.archive_biosample_of_isolate).sum(),"of",len(o))
print("matching isolates:",sorted(o[o.alias_ok].isolate))
# how many cycles / sizes: build permutation graph
import collections
nxt={r.isolate:r.archive_isolate_of_that_srr for r in o[~o.alias_ok].itertuples()}
seen=set(); cyc=[]
for k in nxt:
    if k in seen: continue
    c=[];x=k
    while x not in seen and x in nxt: seen.add(x); c.append(x); x=nxt[x]
    cyc.append(len(c))
print("closed chains among mismatched isolates (isolate -> owner of the run it carries):",sorted(cyc), "all targets inside the NASA 63:",all(v in set(o.isolate) for v in nxt.values()))
