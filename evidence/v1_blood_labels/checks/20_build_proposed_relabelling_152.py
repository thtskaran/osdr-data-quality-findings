import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from scipy.stats import rankdata
OUT='research_notes/NASA record verification/v1_blood_labels/checks/'
A=pd.read_csv(OUT+'18_rank_dose_152.csv',index_col=0)
T11=pd.read_csv(OUT+'11_reconstruct_152.csv',index_col=0); T12=pd.read_csv(OUT+'12_time_robust_152.csv',index_col=0)
D=A.copy()
for c in ['phys_set','dose_score']: D[c]=T11[c]
D['time_score_robust']=T12.time_score_robust
dv=np.array([0,0.5,2,5,8.0])
D['dose_prior_order']=np.nan
for s,g in D.groupby('expr_donor'):
    r=rankdata(g.dose_score.values).astype(int)-1; D.loc[g.index,'dose_prior_order']=dv[r]
# time groups: A = sets that cluster with the deposit's early-position arrays, B = the rest (grouping is certain; which is 6 h is not)
grpA=['P1','P2','P3','P4','P9']
D['time_group']=np.where(D.phys_set.isin(grpA),'A','B')
first=D.groupby('expr_donor').barcode.min()
names={}
for gname in ('A','B'):
    sets=sorted([s for s in first.index if D[D.expr_donor==s].time_group.iloc[0]==gname],key=lambda s:first[s])
    for i,s in enumerate(sets): names[s]=f'{gname}{i+1}'
D['proposed_donor_set']=D.expr_donor.map(names)
D['time_h_if_A_is_6h']=np.where(D.time_group=='A',6,24); D['time_h_if_B_is_6h']=np.where(D.time_group=='B',6,24)
# dose consensus
def consensus(g):
    out=[]
    for i,r in g.iterrows():
        a,b,c=r.dose_rank,r.dose_profile,r.dose_prior_order
        if a==b==c: out.append((a,'high','three independent estimators agree'))
        elif {a,b,c}<= {5.0,8.0}: out.append(('5 or 8','medium','5 Gy vs 8 Gy order not resolved (dose response saturates)'))
        elif a==b: out.append((a,'medium','two of three estimators agree'))
        else: out.append((a,'low','estimators disagree'))
    return pd.DataFrame(out,index=g.index,columns=['proposed_dose_gy','dose_conf','dose_note'])
C=pd.concat([consensus(g) for _,g in D.groupby('expr_donor')]).reindex(D.index); D=D.join(C)
# candidate deposit donors by (sex,time) class under each hypothesis
ages=D.groupby(['sex_label','time_label']).age_label.agg(lambda x:[str(v) for v in sorted(set(x),key=int)]).to_dict()
def cand(sex,t): return '/'.join(ages.get(('male' if sex=='male' else 'female',t),[]))
D['candidate_ages_if_A_is_6h']=[cand(s,t) for s,t in zip(D.sex_by_genes,D.time_h_if_A_is_6h)]
D['candidate_ages_if_B_is_6h']=[cand(s,t) for s,t in zip(D.sex_by_genes,D.time_h_if_B_is_6h)]
def dose_ok(r): return (str(r.proposed_dose_gy)==str(r.dose_label)) or (r.proposed_dose_gy=='5 or 8' and r.dose_label in (5.0,8.0))
D['label_dose_ok']=D.apply(dose_ok,axis=1); D['label_sex_ok']=D.sex_label==D.sex_by_genes
D['label_time_ok_if_A6']=D.time_label==D.time_h_if_A_is_6h; D['label_time_ok_if_B6']=D.time_label==D.time_h_if_B_is_6h
blk=D.time_label.astype(str)+'_'+D.rep.astype(str)
maj=D.groupby('expr_donor').apply(lambda g:(g.time_label.astype(str)+'_'+g.rep.astype(str)).value_counts().index[0],include_groups=False)
D['label_block']=blk; D['label_grouping_ok']=D.apply(lambda r:r.label_block==maj[r.expr_donor],axis=1)
D['evidence']=D.apply(lambda r:(f"RPS4Y1 {r.RPS4Y1_log2} / XIST {r.XIST_log2} log2 (raw FE ProcessedSignal, quantile-normalised) => {r.sex_by_genes}; hybridised in set {r.phys_set} (barcode {r.barcode}, scanned {r.scan_date[:10]}); "
   f"23-gene dose score (z) {r.dose_score}; dose estimators rank/profile/prior = {r.dose_rank}/{r.dose_profile}/{r.dose_prior_order}"),axis=1)
out=pd.DataFrame({'array_GSM':D.index,'raw_file_in_GSE8917':[f'{i}.txt.gz' for i in D.index],'barcode':D.barcode.values,'scan_date':D.scan_date.values,
 'label_on_record':[f"{r.sex_label}, age {r.age_label}, {r.time_label} h, {r.dose_label:g} Gy (deposit block {r.label_block.replace('_',' h rep')})" for _,r in D.iterrows()],
 'proposed_donor_set':D.proposed_donor_set.values,'proposed_sex':D.sex_by_genes.values,'proposed_dose_gy':D.proposed_dose_gy.values,
 'time_group':D.time_group.values,'time_h_if_A_is_6h':D.time_h_if_A_is_6h.values,'time_h_if_B_is_6h':D.time_h_if_B_is_6h.values,
 'candidate_donor_ages_if_A_is_6h':D.candidate_ages_if_A_is_6h.values,'candidate_donor_ages_if_B_is_6h':D.candidate_ages_if_B_is_6h.values,
 'sex_confidence':'high','donor_set_confidence':'high','dose_confidence':D.dose_conf.values,'time_orientation_confidence':'unresolved (A=6h vs B=6h)',
 'label_sex_ok':D.label_sex_ok.values,'label_dose_ok':D.label_dose_ok.values,'label_grouping_ok':D.label_grouping_ok.values,
 'label_time_ok_if_A_is_6h':D.label_time_ok_if_A6.values,'label_time_ok_if_B_is_6h':D.label_time_ok_if_B6.values,'evidence':D.evidence.values}).sort_values('array_GSM')
out.to_csv('research_notes/NASA record verification/v1_blood_labels/proposed_relabelling.csv',index=False)
D.to_csv(OUT+'20_merged_152.csv')
pd.set_option('display.width',250)
print(out[['array_GSM','label_on_record','proposed_donor_set','proposed_sex','proposed_dose_gy','dose_confidence','time_group']].to_string())
print('\nSUMMARY (50 arrays)')
print('sex label contradicts gene sex:',(~out.label_sex_ok).sum())
print('dose label wrong:',(~out.label_dose_ok).sum(),'| of which labelled 0 Gy but irradiated or labelled irradiated but control-like:',((D.dose_label==0)&(D.proposed_dose_gy.astype(str)!='0.0')).sum(),((D.dose_label>0)&(D.proposed_dose_gy.astype(str)=='0.0')).sum())
print('donor grouping wrong (array not with the other arrays of its proposed set under the deposit block):',(~out.label_grouping_ok).sum())
print('time label wrong if A=6h:',(~out.label_time_ok_if_A_is_6h).sum(),' if B=6h:',(~out.label_time_ok_if_B_is_6h).sum())
print('arrays with at least one wrong label (sex, dose or grouping):',(~(out.label_sex_ok&out.label_dose_ok&out.label_grouping_ok)).sum())
print('arrays whose sex, dose and grouping labels are all right:',(out.label_sex_ok&out.label_dose_ok&out.label_grouping_ok).sum(),list(out.array_GSM[out.label_sex_ok&out.label_dose_ok&out.label_grouping_ok]))
print('dose confidence:',out.dose_confidence.value_counts().to_dict())
