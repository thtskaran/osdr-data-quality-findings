"""OSD-152: sex markers in NASA's normalised table (human blood, Agilent), array by array, versus NASA's recorded sex."""
import warnings; warnings.filterwarnings("ignore")
import pandas as pd, numpy as np, glob
R = "<project>/data/OSD-152/"
d = pd.read_csv(R + "GLDS-152_array_normalized_expression_GLmicroarray.csv")
cols = [c for c in d.columns if c.startswith("GSM")]
isa = pd.read_csv(glob.glob(R + "*ISA*/s_*.txt")[0], sep="\t", dtype=str)
isa["array"] = isa["Source Name"].str.extract(r"(GSM\d+)")
sex = isa.set_index("array")["Characteristics[Sex]"]
Y = ["RPS4Y1", "DDX3Y", "KDM5D", "UTY", "EIF1AY", "ZFY", "USP9Y", "TXLNGY", "NLGN4Y", "TMSB4Y", "PRKY", "TTTY15", "CYORF15A", "CYORF15B", "LOC729641"]
x = d[d.SYMBOL == "XIST"]; y = d[d.SYMBOL.isin(Y)]
print("XIST probes:", x[["ProbeName"]].values.ravel().tolist()); print("Y probes:", y[["SYMBOL", "ProbeName"]].values.tolist())
tab = pd.DataFrame({"XIST": x[cols].mean(), "Y": y[cols].mean()})
tab.index = [i.split("_")[0] for i in tab.index]
tab["recorded"] = sex.reindex(tab.index)
tab["gap(Y-XIST)"] = tab.Y - tab.XIST
pd.set_option("display.width", 200); pd.set_option("display.max_rows", 100)
print(tab.sort_values("gap(Y-XIST)").round(2).to_string())
tab.round(3).to_csv("<project>/research_notes/NASA record verification/x1_sex_second_check/checks/osd152_nasa_processed.tsv", sep="\t")
