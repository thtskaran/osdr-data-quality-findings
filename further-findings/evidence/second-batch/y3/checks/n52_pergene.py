"""N52 follow-up: per-gene normalised counts (not sets) for liver markers in OSD-512 and for muscle/heart/T-cell markers in OSD-515,
to make sure a set signal is not one gene."""
import pandas as pd, numpy as np
def load(osd):
    N = pd.read_csv(f'data/OSD-{osd}/GLDS-{osd}_rna_seq_Normalized_Counts_GLbulkRNAseq.csv', index_col=0)
    sym = pd.read_csv(f'data/OSD-{osd}/GLDS-{osd}_rna_seq_differential_expression_GLbulkRNAseq.csv', usecols=['ENSEMBL', 'SYMBOL'], index_col=0)['SYMBOL']
    N = N.loc[N.index.intersection(sym.index)]; N.index = sym.loc[N.index].values
    N = N[~N.index.duplicated()]
    return N
pd.set_option('display.width', 300); pd.set_option('display.max_columns', 50)
N = load(512)
genes = ['Alb', 'Apoa1', 'Apoa2', 'Ttr', 'Serpina1a', 'Serpina1b', 'Fgb', 'Apoc3', 'Ahsg', 'Cyp2e1', 'Cyp3a11', 'Fabp1', 'Hpx', 'Mup3', 'Star', 'Cyp11b1', 'Adipoq', 'Plin1', 'Cidec', 'Lep']
G = N.loc[[g for g in genes if g in N.index]]
print('OSD-512 adrenal: normalised counts, genes x samples (short names)'); G.columns = [c.replace('RR23_ADR_', '') for c in G.columns]
print(G.round(0).astype(int).T.to_string())
med = G.median(axis=1); print('\nmedian per gene:', med.round(1).to_dict())
N = load(515)
genes = ['Acta1', 'Ckm', 'Myh4', 'Tnnt3', 'Mylpf', 'Myh6', 'Myl7', 'Nppa', 'Tnni3', 'Myl2', 'Sftpc', 'Sftpb', 'Cd3e', 'Cd8a', 'Rag1', 'Dntt', 'Ptcra', 'Hbb-bs', 'Adipoq', 'Plin1']
G = N.loc[[g for g in genes if g in N.index]]; G.columns = [c.replace('RR23_TMS_', '') for c in G.columns]
print('\nOSD-515 thymus: normalised counts, genes x samples'); print(G.round(0).astype(int).T.to_string())
