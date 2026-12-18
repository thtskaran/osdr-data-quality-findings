"""C10: file-to-sample assignment. NASA ISA assay table (raw files per sample) vs ENA run table (run -> GSM),
NASA's merged-file read totals (raw MultiQC) vs the sum of the archive's read counts, and file sizes.
Usage: scripts/pyrun.sh <this> <ISA assay txt> <ENA run tsv> <NASA multiqc_fastqc.txt> <NASA files json>
"""
import sys, re, json
import pandas as pd
isa = pd.read_csv(sys.argv[1], sep="\t")
ena = pd.read_csv(sys.argv[2], sep="\t")
mq = pd.read_csv(sys.argv[3], sep="\t")
fl = {f["file_name"]: f["file_size"] for f in json.load(open(sys.argv[4]))["studies"]["OSD-217"]["study_files"]}
ok_all = True
for _, r in isa.iterrows():
    s = r["Sample Name"]; gsm = r["Comment: Original Submitted Sample Name"]
    nasa_runs = sorted(set(re.findall(r"SRR\d+", r["Raw Data File"])))
    e = ena[ena.sample_alias == gsm]
    ena_runs = sorted(e.run_accession)
    rc = int(e.read_count.sum())
    tot = mq.loc[mq.Sample == f"{s}_{gsm}_R1_raw", "Total Sequences"].iloc[0]
    depth = r["Parameter Value[Read Depth]"]
    b1 = sum(int(x.split(";")[0]) for x in e.fastq_bytes); b2 = sum(int(x.split(";")[1]) for x in e.fastq_bytes)
    n1 = fl.get(f"GLDS-217_rna_seq_{s}_{gsm}_R1_raw.fastq.gz"); n2 = fl.get(f"GLDS-217_rna_seq_{s}_{gsm}_R2_raw.fastq.gz")
    same = nasa_runs == ena_runs and int(tot) == rc == int(depth)
    ok_all &= same
    print(f"{s:22s} {gsm}  NASA runs {','.join(nasa_runs)}  ENA runs {','.join(ena_runs)}  "
          f"ENA title '{e.sample_title.iloc[0]}'  reads: ENA sum {rc}  NASA MultiQC {int(tot)}  ISA depth {int(depth)}  "
          f"R1 bytes ENA sum {b1} NASA {n1} ({(n1-b1)/b1*100:+.2f}%)  R2 ENA {b2} NASA {n2} ({(n2-b2)/b2*100:+.2f}%)  {'MATCH' if same else 'MISMATCH'}")
print("\nAll 12 samples: run lists identical and read totals identical:", ok_all)
print("Runs in ENA project:", len(ena), " runs referenced by NASA:", len(set(re.findall(r'SRR\d+', ' '.join(isa['Raw Data File'])))))
