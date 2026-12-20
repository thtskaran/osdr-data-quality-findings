"""List the files NASA's live service shows for each study (name, category, date_updated), from the saved
JSON responses in downloads Reads JSON only; prints a table.
python3 p01_live_filelists.py <live_dir> [study numbers...]"""
import json, os, sys

live = sys.argv[1]
studies = sys.argv[2:]
for s in studies:
    p = os.path.join(live, f"files_{s}.json")
    if not os.path.exists(p):
        print(f"== OSD-{s}: no saved response")
        continue
    try:
        d = json.load(open(p))
    except Exception as e:
        print(f"== OSD-{s}: unreadable ({e})")
        continue
    studies_d = d.get("studies", {})
    for k, v in studies_d.items():
        files = v.get("study_files", [])
        print(f"== {k}: {len(files)} files")
        for f in files:
            name = f.get("file_name", "")
            # skip per-sample reports and raw reads, keep processed, ISA, runsheets, tables
            low = name.lower()
            if any(t in low for t in ("trimming_report", "fastqc", "_raw.fastq", ".fastq.gz", "_r1_", "_r2_",
                                      "bam", "readspergene", "rseqc", "genes.results", "isoforms.results",
                                      "infer_expt", "inner_dist", "read_dist", "geneBody", "junction_sat",
                                      "align_summary", "_log.", ".bai", "sj.out", "cel", "_raw")):
                continue
            print(f"  {f.get('category','')[:28]:28s} | {f.get('date_updated','')} | {name}")
