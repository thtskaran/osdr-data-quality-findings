import csv
runs={}
for r in csv.DictReader(open("downloads/ena_runs.tsv"),delimiter="\t"):
    for m in r["fastq_md5"].split(";"): runs[m]=(r["run_accession"],r["sample_accession"],r["sample_title"])
for line in open("data/OSD-289/GLDS-289_rna-seq_raw_md5sum_GLbulkRNAseq.tsv"):
    f,m=line.rstrip("\n").split("\t")
    if f.endswith("R1_raw.fastq.gz") or f.endswith("R2_raw.fastq.gz"):
        print(f"{f:60s} {runs.get(m.strip(),'NO MATCH')}")
