"""Step 20: admixture estimates for mixed samples. For sample s in tissue T: f_Y = mean over Y genes of CPM_s / median male CPM(T) (male RNA share);
f_X = 1 - Xist_s / median female Xist(T)  (male share seen from the female marker; for male samples with female contamination: g = Xist_s/median_female_Xist).
Reference sets are samples of the same tissue (study first, else all studies) with clear calls."""
import pandas as pd, numpy as np
R=pd.read_csv('external/verification/v3_sex_labels/mouse_rnaseq_detail2.csv')
Yc=['Ddx3y','Eif2s3y','Kdm5d','Uty']
cands=[('OSD-240','Mmus_BAL-TAL_DSKN_FLT_Rep8_F8','female'),('OSD-759','MHU-8_ON_HGC_HGC07','male'),('OSD-576','RR23_R-TA_VIV_V1','male'),('OSD-566','1','none'),('OSD-566','8','none'),('OSD-949','GSM7711944','none'),('OSD-273','Mmus_C57-6J_LVR_I_GF_FirstSet_Rep2_M3','female'),('OSD-274','Mmus_C57-6J_SLS_WCar_CryoC_ThirdSet_Rep2_M41','female')]
for st,smp,rec in cands:
    r=R[(R.study==st)&(R['sample']==smp)]
    if r.empty: print('missing',st,smp); continue
    for _,x in r.iterrows():
        T=x.material
        male=R[(R.material==T)&R.ypos&(R['sample']!=smp)&(R.xlog<2.0)]
        fem=R[(R.material==T)&(~R.ypos)&(R.xlog>=4.28)&(R['sample']!=smp)]
        malexs=male.Xist.median() if len(male) else np.nan
        fy=[x[g]/male[g].median() for g in Yc if len(male) and male[g].median()>0]
        out=dict(study=st,sample=smp,file=x.file[-45:],tissue=T,libM=round(x.libsize/1e6,1),Xist=round(x.Xist,1),Y=[round(x[g],1) for g in Yc],
          n_male_ref=len(male),male_Y_med=[round(male[g].median(),1) for g in Yc] if len(male) else None,male_Xist_med=round(malexs,2) if len(male) else None,
          n_fem_ref=len(fem),fem_Xist_med=round(fem.Xist.median(),1) if len(fem) else None,
          male_share_from_Y=round(float(np.mean(fy)),3) if fy else None,
          fem_share_from_Xist=round(float(x.Xist/fem.Xist.median()),3) if len(fem) else None)
        print(out)
