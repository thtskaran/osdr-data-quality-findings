"""N52: marker-gene test for foreign-tissue admixture in OSD-515 (thymus) and OSD-512 (adrenal) of RR-23.
Method (declared before looking): for each tissue marker set, share = sum(normalised counts of the set)/sum(all normalised counts);
fold = share / study median share; robust z = (log2 share - median)/(1.4826*MAD) over the study's samples.
Call 'indicative' if fold >= 5 and z >= 5 for a FOREIGN set.  Controls: positives = OSD-515 F7,F8,F9 (the three flight thymus samples already reported
as carrying muscle/heart); negatives = every other sample x every foreign set, plus the thymus/adrenal own-tissue sets (should NOT be flagged high)."""
import pandas as pd, numpy as np
SETS = {
 'muscle': 'Acta1 Ckm Myh4 Myh1 Myh2 Tnnt3 Tnni2 Mylpf Myl1 Des Actn3 Atp2a1 Mb Tnnc2',
 'heart': 'Myh6 Myl7 Nppa Tnni3 Myl2 Myl3 Actc1 Tnnt2 Myl4 Nppb Myl9',
 'liver': 'Alb Apoa1 Ttr Serpina1a Fgb Apoc3 Ahsg Fga Apoh Mup3',
 'adipose': 'Adipoq Cidec Plin1 Lep Cfd Retn Plin4 Car3 Fabp4 Cidea',
 'blood': 'Hba-a1 Hba-a2 Hbb-bs Hbb-bt Alas2 Slc4a1',
 'thymus_T': 'Cd3e Cd4 Cd8a Rag1 Rag2 Ptcra Dntt Cd3g Cd3d Tcf7',
 'adrenal': 'Star Cyp11b1 Cyp11b2 Cyp11a1 Cyp21a1 Nr5a1 Th Pnmt Dbh Chga Mc2r Scarb1',
 'lung': 'Sftpc Sftpb Sftpa1 Scgb1a1 Ager',
 'pancreas': 'Prss2 Cpa1 Cela3b Pnlip Ctrb1',
}
def run(osd, g, own, foreign, positives=()):
    N = pd.read_csv(f'data/OSD-{osd}/GLDS-{g}_rna_seq_Normalized_Counts_GLbulkRNAseq.csv', index_col=0)
    sym = pd.read_csv(f'data/OSD-{osd}/GLDS-{g}_rna_seq_differential_expression_GLbulkRNAseq.csv', usecols=['ENSEMBL', 'SYMBOL'], index_col=0)['SYMBOL']
    N = N.loc[N.index.intersection(sym.index)]; N['sym'] = sym.loc[N.index].values
    tot = N.drop(columns='sym').sum()
    rows = []
    for name, genes in SETS.items():
        gs = genes.split(); sub = N[N.sym.isin(gs)]
        share = sub.drop(columns='sym').sum() / tot
        med = share.median(); mad = np.median(np.abs(np.log2(share + 1e-7) - np.median(np.log2(share + 1e-7)))) * 1.4826
        z = (np.log2(share + 1e-7) - np.median(np.log2(share + 1e-7))) / max(mad, 0.1)
        fold = share / max(med, 1e-7)
        for s in N.columns[:-1]:
            rows.append((osd, name, s, len(sub), share[s], fold[s], z[s]))
    R = pd.DataFrame(rows, columns=['osd', 'set', 'sample', 'ngenes_found', 'share', 'fold', 'z'])
    R['flag'] = (R.fold >= 5) & (R.z >= 5)
    R['foreign'] = ~R['set'].isin(own)
    R.to_csv(f'second-batch/y3/checks/n52_scores_OSD-{osd}.csv', index=False)
    print(f'\n######## OSD-{osd}: {N.shape[1]-1} samples; genes found per set:', R.groupby('set').ngenes_found.first().to_dict())
    F = R[R.foreign & R.flag]
    print('FLAGGED (foreign set, fold>=5 & z>=5):')
    print(F.sort_values(['sample', 'set'])[['sample', 'set', 'share', 'fold', 'z']].to_string(index=False, float_format=lambda x: f'{x:.4g}'))
    print('own-tissue sets flagged HIGH (should be none):', int((R[~R.foreign].flag).sum()))
    nf = R[R.foreign]; print(f'foreign (sample,set) pairs: {len(nf)}, flagged {int(nf.flag.sum())} ({nf.flag.mean():.3%})')
    return R
R515 = run(515, 515, own=['thymus_T', 'blood'], foreign=None)
R512 = run(512, 512, own=['adrenal'], foreign=None)
# claimed samples
claim515 = ['G7', 'V7', 'V9']; claim512 = ['F5', 'F7', 'G1', 'G9', 'V1', 'V4', 'V5']
def show(R, claims, osd):
    print(f'\n--- claimed samples OSD-{osd}: scores by set (share x1000, fold vs median, z)')
    for c in claims:
        s = [x for x in R['sample'].unique() if x.endswith('_' + c) or x.endswith('_' + c + '_techrep1')]
        for ss in s:
            r = R[R['sample'] == ss].set_index('set')
            print(' ', ss, '  '.join(f"{k}:{r.loc[k,'share']*1000:.3g}/{r.loc[k,'fold']:.1f}/{r.loc[k,'z']:.1f}" for k in ['muscle', 'heart', 'liver', 'adipose', 'blood', 'lung', 'pancreas'] ))
show(R515, claim515 + ['F7', 'F8', 'F9'], 515)
show(R512, claim512, 512)
