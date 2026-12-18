"""OSD-160 (GSE61208, Affymetrix Mouse430_2): read the ORIGINAL CEL files (binary v4) of the 12 arrays, extract probe-level (PM) intensities of the sex-marker
probesets using the Bioconductor mouse4302probe x/y annotation, and compare with NASA's processed table. No R needed."""
import warnings; warnings.filterwarnings("ignore")
import gzip, struct, glob, numpy as np, pandas as pd, sys
ROOT = "<project>/"; X = ROOT + "external/verification/x1_sex_second_check/"
def read_cel(path):
    b = gzip.open(path, "rb").read()
    magic, ver, cols, rows, ncell = struct.unpack("<iiiii", b[:20]); assert magic == 64 and ver == 4, (magic, ver)
    p = 20
    for _ in range(3):                                  # header, algorithm, parameters strings
        (n,) = struct.unpack("<i", b[p:p + 4]); p += 4 + n
    p += 4 + 4 + 4 + 4                                  # margin, noutliers, nmasked, nsubgrids
    dt = np.dtype([("mean", "<f4"), ("sd", "<f4"), ("n", "<i2")])
    cells = np.frombuffer(b, dtype=dt, count=ncell, offset=p)
    return cells["mean"].reshape(rows, cols)
ORIENT = sys.argv[1] if len(sys.argv) > 1 else "yx"
pr = pd.read_csv(X + "annot/mouse4302probe.csv")
nasa = pd.read_csv(ROOT + "data/OSD-160/GLDS-160_array_normalized_expression_probeset_GLmicroarray.csv")
sym = nasa.set_index("ProbesetID").SYMBOL
mk = ["Xist", "Kdm5d", "Eif2s3y", "Ddx3y", "Uty", "Zfy1", "Zfy2", "Tsix"]
sets = [s for s in sym.index if sym[s] in mk and s in set(pr["Probe.Set.Name"])]
files = sorted(glob.glob(X + "cel160/*.CEL.gz"), key=lambda f: int(f.split("GSM")[1][:7]))
isa = {"GSM1499565": "shamIR_IsoCTRL_Rep1", "GSM1499566": "shamIR_IsoCTRL_Rep2", "GSM1499567": "shamIR_IsoCTRL_Rep3", "GSM1499568": "shamIR_1D11_Rep1", "GSM1499569": "shamIR_1D11_Rep2", "GSM1499570": "shamIR_1D11_Rep3", "GSM1499571": "YR_IsoCTRL_Rep1", "GSM1499572": "YR_IsoCTRL_Rep2", "GSM1499573": "YR_IsoCTRL_Rep3", "GSM1499574": "YR_1D11_Rep1", "GSM1499575": "YR_1D11_Rep2", "GSM1499576": "YR_1D11_Rep3"}
res = {}; allmed = {}
sub = pr[pr["Probe.Set.Name"].isin(sets)]
for f in files:
    g = f.split("/")[-1][:10]; A = read_cel(f)
    allmed[g] = np.median(np.log2(A))
    v = A[sub.y.values, sub.x.values] if ORIENT == "yx" else A[sub.x.values, sub.y.values]
    d = pd.DataFrame({"ps": sub["Probe.Set.Name"].values, "lv": np.log2(v)})
    res[g] = d.groupby("ps").lv.median() - allmed[g]
R = pd.DataFrame(res)
R.insert(0, "gene", sym.reindex(R.index))
R = R.sort_values(["gene"])
R.columns = ["gene"] + [f"{c}:{isa[c][:-5]}{isa[c][-4:]}" for c in R.columns[1:]]
pd.set_option("display.width", 300); pd.set_option("display.max_columns", 30)
print("log2 median PM intensity minus array median (RAW CEL). Columns: GSM:group")
print(R.round(1).to_string())
# comparison with NASA table for the strongest probesets
for ps in ["1436936_s_at", "1426438_at", "1417210_at", "1452077_at"]:
    nv = nasa[nasa.ProbesetID == ps].iloc[:, -12:].values.ravel()
    rv = R.loc[ps].iloc[1:].astype(float).values
    print(ps, sym[ps], "corr(raw CEL, NASA processed) over 12 arrays:", round(float(np.corrcoef(nv, rv)[0, 1]), 3))
R.round(3).to_csv(ROOT + "research_notes/NASA record verification/x1_sex_second_check/checks/osd160_cel_probesets.tsv", sep="\t")
