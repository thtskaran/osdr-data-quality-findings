# Independent check of the developmental stage of each CEL, using stage-specific genes (no use of any label):
# larval-high: larval serum proteins Lsp1alpha/beta/gamma, Lsp2, larval cuticle Lcp1-4; adult(female)-high: yolk proteins Yp1-3.
import pandas as pd, numpy as np
OUT='third-batch/checks/'
E=pd.read_csv(OUT+'l1_b_raw_probeset_log2_by_gsm.csv',index_col=0); E.columns=[int(c) for c in E.columns]
de=pd.read_csv('data/OSD-3/GLDS-3_array_differential_expression_GLmicroarray.csv',usecols=['ProbesetID','SYMBOL','GENENAME'])
sy=de.drop_duplicates('ProbesetID').set_index('ProbesetID')
sy['SYMBOL']=sy.SYMBOL.astype(str)
larv=['Lsp1alpha','Lsp1beta','Lsp1gamma','Lsp2','Lcp1','Lcp2','Lcp3','Lcp4','Lcp65Ag1']; adult=['Yp1','Yp2','Yp3']
def probes(names): return [p for p,s in sy.SYMBOL.items() if s in names and p in E.index]
pl=probes(larv); pa=probes(adult)
print('larval probesets',[(p,sy.SYMBOL[p]) for p in pl]); print('adult probesets',[(p,sy.SYMBOL[p]) for p in pa])
Z=E.sub(E.mean(axis=1),axis=0).div(E.std(axis=1),axis=0)
score=Z.loc[pl].mean()-Z.loc[pa].mean()
geo={g:('larva' if g<=588936 or 588940<=g<=588945 else 'adult') for g in E.columns}
rs=pd.read_csv('data/OSD-3/GLDS-3_array_microarray_v0_runsheet.csv'); rs['gsm']=rs['Array Data File Name'].str.extract(r'GSM(\d+)')[0].astype(int)
nasa=dict(zip(rs.gsm,rs['Factor Value[Developmental Stage]'].map({'third instar larva stage':'larva','adult':'adult'})))
t=pd.DataFrame({'larval_minus_adult_score':score.round(2),'GEO_stage':pd.Series(geo),'NASA_runsheet_stage_for_this_CEL':pd.Series(nasa)})
t['marker_call']=np.where(t.larval_minus_adult_score>0,'larva','adult')
t['agrees_with_GEO']=t.marker_call==t.GEO_stage; t['agrees_with_NASA']=t.marker_call==t.NASA_runsheet_stage_for_this_CEL
print(t.to_string()); print('markers agree with GEO stage:',t.agrees_with_GEO.sum(),'of 18; with NASA runsheet stage:',t.agrees_with_NASA.sum(),'of 18')
t.to_csv(OUT+'l1_c_stage_markers.csv')
