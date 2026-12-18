"""Is GSM1499565 (array 1) a 4T1-like tumour expression profile apart from sex genes? Pearson r of all-probeset log2 between arrays; and r after removing sex genes."""
import warnings; warnings.filterwarnings("ignore")
import pandas as pd, numpy as np
d = pd.read_csv("<project>/data/OSD-160/GLDS-160_array_normalized_expression_probeset_GLmicroarray.csv")
cols = [c for c in d.columns if c.startswith("Mmus")]
sex = d.SYMBOL.isin(["Xist", "Tsix", "Kdm5d", "Eif2s3y", "Ddx3y", "Uty", "Zfy1", "Zfy2", "Sry"])
E = d.loc[~sex, cols]
C = E.corr()
print("mean r of array 1 vs the other 11:", round(C.iloc[0, 1:].mean(), 4), " (min %.4f max %.4f)" % (C.iloc[0, 1:].min(), C.iloc[0, 1:].max()))
o = C.iloc[1:, 1:].values; print("mean r among the other 11:", round(o[np.triu_indices(11, 1)].mean(), 4), " (min %.4f)" % o[np.triu_indices(11, 1)].min())
# distance from the group centre
Z = E.sub(E.mean(axis=1), axis=0)
from numpy.linalg import svd
U, S, Vt = svd(Z.values, full_matrices=False)
print("PC1/PC2 scores of the 12 arrays:"); print(pd.DataFrame({"PC1": Vt[0] * S[0], "PC2": Vt[1] * S[1], "PC3": Vt[2] * S[2]}, index=[c.split("Tumor_")[1] for c in cols]).round(1).to_string())
# immune / stromal / tumour markers for 'array 1' vs rest (log2 diff) - top 15 up and down
diff = E.iloc[:, 0] - E.iloc[:, 1:].mean(axis=1)
t = pd.DataFrame({"sym": d.loc[~sex, "SYMBOL"], "diff": diff}).dropna()
print("most up in array 1:", t.sort_values("diff", ascending=False).drop_duplicates("sym").head(12).values.tolist())
print("most down in array 1:", t.sort_values("diff").drop_duplicates("sym").head(12).values.tolist())
