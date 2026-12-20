# Study 2a: OSD-61 from the depositors' raw CEL files (E-MTAB-2871). Method: log2 PM intensities of the probes in NASA's probe table,
# quantile normalisation over the 6 arrays, probe set = mean of probes, gene = mean of its probe sets; Welch t for counts.
import sys, json, itertools, numpy as np, pandas as pd
sys.path.insert(0,'how-it-was-tested/reprocessing-predictions/checks')
from calvin import read_calvin_intensity
from scipy import stats
R='how-it-was-tested/reprocessing-predictions/checks/'
files=['Flight_t1','Flight_t2','Flight_t3','Ground_t1','Ground_t2','Ground_t3']
pr=pd.read_csv('data/OSD-61/GLDS-61_array_normalized_intensities_probe_GLmicroarray.csv',usecols=lambda c: c in('SYMBOL','ProbesetID','ProbeID') or c.startswith('Mmus'))
idx=pr.ProbeID.values.astype(int); ncols=[c for c in pr.columns if c.startswith('Mmus')]
raw={f:read_calvin_intensity(f'downloads/{f}_tail.CEL')[0] for f in files}
best=None
for sh in (-1,0):
    r=stats.spearmanr(np.log2(raw['Flight_t1'][idx+sh]+1),pr[ncols[3]].values)[0]; print('shift',sh,'rho',round(r,4))
    if best is None or r>best[1]: best=(sh,r)
sh=best[0]
M=np.vstack([np.log2(raw[f][idx+sh]+1) for f in files]).T
# 1 mapping of NASA columns to files
rs=pd.read_csv('data/OSD-61/GLDS-61_array_microarray_v0_runsheet.csv'); rs['file']=rs['Array Data File Name'].str.replace('GLDS-61_microarray_','').str.replace('_tail.CEL','')
m=[]
for c in ncols:
    rho=[stats.spearmanr(M[:,i],pr[c].values)[0] for i in range(6)]; m.append((c,files[int(np.argmax(rho))],round(max(rho),4),round(sorted(rho)[-2],4),rs.set_index('Sample Name').loc[c,'file']))
mp=pd.DataFrame(m,columns=['nasa_column','best_raw_file','rho','second','runsheet_file']); print(mp.to_string()); mp.to_csv(R+'c1_osd61_column_to_file.csv',index=False)
# normalise
rk=np.argsort(np.argsort(M,axis=0),axis=0); Q=np.sort(M,axis=0).mean(axis=1)[rk]
Eps=pd.DataFrame(Q,columns=files).groupby(pr.ProbesetID.values).mean()
sym=pr.drop_duplicates('ProbesetID').set_index('ProbesetID').SYMBOL.reindex(Eps.index)
Eg=Eps.groupby(sym.values).mean()
# mouse identity
dep={'Flight Tg1':'Flight_t1','Flight Tg2':'Flight_t2','Flight WT3':'Flight_t3','Ground Tg1':'Ground_t1','Ground Tg2':'Ground_t2','Ground WT3':'Ground_t3'}  # depositors' SDRF
nasa={r['Source Name']:r['file'] for _,r in rs.iterrows()}
print('NASA source->file:',nasa)
pv=json.load(open(R+'paper61_values.json'))
hair=pv['hair_genes']; tb=pv['table3']
pm=['Space_Tg1','Space_Tg2','Space_WT','Ground_Tg1','Ground_Tg2','Ground_WT']; src=['Flight Tg1','Flight Tg2','Flight WT3','Ground Tg1','Ground Tg2','Ground WT3']
paper_prof=np.array([np.log2(np.array(tb[k])+1).mean() for k in pm])
hk=Eg.loc[[g for g in hair if g in Eg.index]]; print('hair genes found',len(hk),'of',len(hair))
prof={f:hk[f].mean() for f in files}; print('mean log2 hair-keratin signal per array:',{k:round(v,2) for k,v in prof.items()})
def rho_assign(mapping): v=np.array([prof[mapping[s]] for s in src]); return stats.spearmanr(paper_prof,v)[0],stats.pearsonr(paper_prof,v)[0]
rd=rho_assign(dep); rn=rho_assign(nasa); print('Table 3 profile vs raw arrays: depositors identity rho=%.3f r=%.3f ; NASA identity rho=%.3f r=%.3f'%(rd+rn))
allr=[]; 
for perm in itertools.permutations(files):
    mapping=dict(zip(src,perm)); allr.append(rho_assign(mapping)[1])
allr=np.array(allr); print('exact permutation over 720 assignments (Pearson r): depositor rank %d, NASA rank %d; P(r>=depositor)=%.4f P(r>=NASA)=%.4f'%((allr>rho_assign(dep)[1]+1e-12).sum()+1,(allr>rho_assign(nasa)[1]+1e-12).sum()+1,(allr>=rho_assign(dep)[1]-1e-12).mean(),(allr>=rho_assign(nasa)[1]-1e-12).mean()))
# 2 fold changes
def fc(flt,gnd): return Eg[flt].mean(axis=1)-Eg[gnd].mean(axis=1)
alias={'Ctgf':'Ccn2','Cyr61':'Ccn1','Ankrd23':'Ankrd23','Myh2':'Myh2','Serpine1':'Serpine1','Itgb1bp2':'Itgb1bp2'}
genes=[g for g in pv['fc_S_over_G']]
gmap={g:(g if g in Eg.index else alias.get(g,g)) for g in genes}; found=[g for g in genes if gmap[g] in Eg.index]; print('paper genes found in array annotation: %d of %d; missing %s'%(len(found),len(genes),[g for g in genes if g not in found]))
pl=np.array([np.log2(abs(pv['fc_S_over_G'][g]))*np.sign(pv['fc_S_over_G'][g]) for g in found])
assign={'depositor (corrected)':([dep[s] for s in src[:3]],[dep[s] for s in src[3:]]),'NASA':([nasa[s] for s in src[:3]],[nasa[s] for s in src[3:]])}
# NASA groups by NASA's SampleTable (sample names FLT -> flight)
st=pd.read_csv('data/OSD-61/GLDS-61_array_SampleTable_GLmicroarray.csv'); print(st.to_string())
nf=[rs.set_index('Sample Name').loc[s,'file'] for s in st['sample'] if '_FLT_' in s]; ng=[rs.set_index('Sample Name').loc[s,'file'] for s in st['sample'] if '_GC_' in s]
assign['NASA']=(nf,ng); print('NASA flight files',nf,'ground files',ng)
res=[]
for k,(f,g) in assign.items():
    d=fc(f,g); x=np.array([d[gmap[q]] for q in found])
    print(k,'paper genes (%d): Pearson r=%.3f Spearman=%.3f sign agree %d/%d'%(len(found),stats.pearsonr(pl,x)[0],stats.spearmanr(pl,x)[0],(np.sign(pl)==np.sign(x)).sum(),len(found)))
    # genome-wide counts using probeset level, paper rule fold>=2 & p<=0.05
    t=stats.ttest_ind(Eps[f],Eps[g],axis=1,equal_var=False); dd=Eps[f].mean(axis=1)-Eps[g].mean(axis=1); sel=(np.abs(dd)>=1)&(t.pvalue<=0.05)
    print('   probe sets with |log2FC|>=1 and p<=0.05: %d (up %d, down %d) of %d'%(sel.sum(),(sel&(dd>0)).sum(),(sel&(dd<0)).sum(),len(dd)))
    res.append((k,stats.pearsonr(pl,x)[0],stats.spearmanr(pl,x)[0],int((np.sign(pl)==np.sign(x)).sum()),len(found),int(sel.sum())))
# null: all 20 splits
nul=[]
for f in itertools.combinations(files,3):
    g=[x for x in files if x not in f]; d=fc(list(f),g); x=np.array([d[gmap[q]] for q in found]); nul.append(stats.pearsonr(pl,x)[0])
nul=np.array(nul); print('all 20 splits r with paper:',np.round(sorted(nul),3))
pc=res[0][1]; pn=res[1][1]
print('corrected rank among 20: %d ; NASA rank: %d'%((nul>pc+1e-9).sum()+1,(nul>pn+1e-9).sum()+1))
pd.DataFrame(res,columns=['assignment','pearson','spearman','sign_agree','n_genes','n_probesets_fc2_p05']).to_csv(R+'c1_osd61_results.csv',index=False)
# muscle genes up with corrected: also show hair-follicle and muscle score per array
