import sys; sys.argv=["x","yx"]
import numpy as np, pandas as pd, gzip, struct
exec(open("<project>/research_notes/NASA record verification/x1_sex_second_check/checks/osd160_cel.py").read().split("pr = pd.read_csv")[0].split("ORIENT")[0])
X = "<project>/external/verification/x1_sex_second_check/"
pr = pd.read_csv(X + "annot/mouse4302probe.csv"); print(pr.x.min(), pr.x.max(), pr.y.min(), pr.y.max(), len(pr))
A = read_cel(X + "cel160/GSM1499565_Isotype_control_mouse_1.CEL.gz"); B = read_cel(X + "cel160/GSM1499566_Isotype_control_mouse_2.CEL.gz")
print(A.shape, np.percentile(A, [1, 50, 99]), np.isnan(A).sum())
s = pr[pr["Probe.Set.Name"] == "1436936_s_at"]; print(len(s))
for o in ("yx", "xy"):
    for off in (0, 1):
        f = (lambda M: M[s.y.values - off, s.x.values - off]) if o == "yx" else (lambda M: M[s.x.values - off, s.y.values - off])
        print(o, off, np.median(f(A)), np.median(f(B)))
