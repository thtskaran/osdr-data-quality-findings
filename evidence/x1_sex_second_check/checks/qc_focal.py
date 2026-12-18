"""QC context (RIN, 3'/5' coverage ratio, rRNA, duplicates) of focal samples vs the rest of their study, from NASA's qc_metrics table."""
import warnings; warnings.filterwarnings("ignore")
import pandas as pd, glob
R = "<project>/data/"
for osd, focal in [("OSD-720", "GSM8394999"), ("OSD-881", "GSM9055417"), ("OSD-202", "Mmus_C57-6J_BRN_HLU_IR_1mon_Rep2_M57"), ("OSD-719", "17"), ("OSD-516", "367477")]:
    f = glob.glob(R + f"{osd}/*qc_metrics*.csv")
    if not f: print(osd, "no qc table"); continue
    q = pd.read_csv(f[0]); q["sample"] = q["sample"].astype(str)
    cols = [c for c in ["rin", "ratio_genebody_cov_3_to_5", "mean_genebody_cov_5_20", "mean_genebody_cov_80_95", "rrna_contamination", "raw_percent_duplicates_f", "uniquely_mapped_percent", "gene_detected_gt10"] if c in q.columns]
    s = q.set_index("sample")[cols]
    print(f"\n{osd} focal {focal}: value | study median | study min-max")
    for c in cols:
        v = s.loc[focal, c] if focal in s.index else None
        print(f"  {c:28s} {v} | {s[c].median():.3g} | {s[c].min():.3g} - {s[c].max():.3g}  (rank {int((s[c] < v).sum()) + 1 if v==v else 'NA'} of {len(s)})")
