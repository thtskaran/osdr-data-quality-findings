"""Leads found by the all-study screen that were not in the brief (processed tables only; NOT verified with raw reads)."""
import pandas as pd
d = pd.read_csv("<project>/research_notes/NASA record verification/x1_sex_second_check/checks/all_rnaseq_sex_called.tsv", sep="\t")
leads = [("OSD-240", "Mmus_BAL-TAL_DSKN_FLT_Rep8_F8"), ("OSD-576", "RR23_R-TA_VIV_V1"), ("OSD-759", "MHU-8_ON_HGC_HGC07"), ("OSD-783", "GSM8380509"), ("OSD-784", "GSM8380510"), ("OSD-784", "GSM8380512")]
for st, s in leads:
    t = d[d.study == st]; r = t[t["sample"] == s].iloc[0]
    f = t[(t.rec == "F") & (t["sample"] != s)]; m = t[(t.rec == "M") & (t["sample"] != s)]
    print(f"{st} {s} rec={r.rec} Xist={r.xist_cpm:.1f} Y={r.y_cpm:.1f} Ydet={r.y_det} | same-study F Xist median {f.xist_cpm.median():.0f} (min {f.xist_cpm.min():.0f}), F Y max {f.y_cpm.max():.1f} | M Y median {m.y_cpm.median():.0f}, M Xist max {m.xist_cpm.max():.1f}")
