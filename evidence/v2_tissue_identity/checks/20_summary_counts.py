import pandas as pd, re
OUT='<project>/research_notes/NASA record verification/v2_tissue_identity/'
F=pd.read_csv(OUT+'all_flags.csv')
F['t']=F.tier.str[0]; F['g']=F.grade.str[0]
print('flagged total',len(F))
print(pd.crosstab(F.t,F.g))
print('\nTier 1 by study and grade:')
print(pd.crosstab([F[F.t=='1'].study],F[F.t=='1'].g))
# dedupe technical replicates / prep duplicates
F['base']=F['sample'].str.replace(r'_techrep\d+$','',regex=True).str.replace(r'_(no|w)ERCC','',regex=True)
print('\nunique biological samples flagged (tier 1):',F[F.t=='1'].drop_duplicates(['study','base']).shape[0],' A:',F[(F.t=='1')&(F.g=='A')].drop_duplicates(['study','base']).shape[0],' A+B:',F[(F.t=='1')&(F.g.isin(['A','B']))].drop_duplicates(['study','base']).shape[0])
print('claimed-ids present:',F.claim_id.value_counts().to_dict())
