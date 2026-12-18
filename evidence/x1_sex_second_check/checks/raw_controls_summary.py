"""Positive/negative controls for the raw-read marker scan: files whose sex is certain from the processed table of a different, independent measure (both
markers in the processed counts agree) and are not the focal samples."""
import pandas as pd, json
C = "<project>/research_notes/NASA record verification/x1_sex_second_check/checks/"
a = pd.concat([pd.read_csv(C + "rescan_all.tsv", sep="\t"), pd.read_csv(C + "rescan_big.tsv", sep="\t")])
# 539n_* were scanned unblacklisted (Y only is used)
rows = []
for l in open(C + "raw_539n_scan.tsv"):
    if "{" not in l: continue
    lab, js = l.rstrip("\n").split("\t"); d = json.loads(js); y = sum(v for k, v in d["counts"].items() if k != "XIST")
    rows.append(dict(label=lab, species="human", reads=d["reads"], X_reads=d["counts"]["XIST"], Y_reads_sum=y, bl_source=False))
a = pd.concat([a, pd.DataFrame(rows)])
fem = ["516_s367474", "516_s367476", "539n_GSM6238906", "539n_GSM6238907", "539_ScADR6a_S46", "566_s2", "566_s3", "719_s10", "719_s11", "719_s12", "719_s18", "720_GSM8394989", "720b_Fctl", "881_GSM9055406", "881b_Fctl", "949_GSM7711928", "949_GSM7711943", "202b_M58"]
mal = ["516_s367471", "516_s367473", "539n_GSM6238894", "539n_GSM6238895", "539n_GSM6238900", "566_s4", "566_s9", "719_s22", "719_s23", "719_s24", "720_GSM8394922", "881_GSM9055343", "949_GSM7711942", "949_GSM7711945"]
f = a[a.label.isin(fem)]; m = a[a.label.isin(mal)]
print("female controls:", len(f), " Y-gene reads: all zero?", (f.Y_reads_sum == 0).all(), "max", f.Y_reads_sum.max())
print("male controls:", len(m), " Y reads min/max:", m.Y_reads_sum.min(), m.Y_reads_sum.max(), "; per 200k reads min", round((m.Y_reads_sum / m.reads * 2e5).min(), 1))
print("Xist reads per 100k reads in female controls (blacklisted scans; heart/muscle low):", (f[f.label.str.startswith(("566", "719", "949", "202b", "516", "539_"))].X_reads / f.reads * 1e5).round(1).tolist())
print(f[["label", "reads", "X_reads", "Y_reads_sum"]].to_string(index=False)); print(m[["label", "reads", "X_reads", "Y_reads_sum"]].to_string(index=False))
