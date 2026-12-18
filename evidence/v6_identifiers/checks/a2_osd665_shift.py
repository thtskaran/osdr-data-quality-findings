# Compare OSD-665 tag/weight/alsda/euth-date per ROW against the consensus of the other ten RR-23 studies, per animal.
import pandas as pd, re
o=pd.read_csv('<scratch>/rr23_long.csv',dtype=str)
def norm_tag(t): return None if pd.isna(t) else t.strip().upper().lstrip('0')
o['tagn']=o.rfid.map(norm_tag); o['wtn']=o.wt.astype(float)
others=o[o.osd!='665']
# consensus per animal
order=[f'RR-23_F{i}' for i in range(1,10)]+[f'RR-23_GC{i}' for i in range(1,10)]+[f'RR-23_V{i}' for i in range(1,10)]
cons={}
for a in order:
    s=others[others.source==a]
    tags=s.tagn.value_counts(); w=s.wtn.value_counts(); al=s.alsda.value_counts(); e=s.eud.value_counts()
    cons[a]=dict(tag=tags.index[0],ntag=len(tags),nstudies=s.osd.nunique(),wt=w.index[0],nwt=len(w),alsda=al.index[0],eud=e.index[0],group=s.group.iloc[0],sex=s.sex.unique().tolist(),strain=s.strain.unique().tolist())
c=pd.DataFrame(cons).T
print("Consensus (10 studies) per animal; ntag/nwt=number of distinct values among the 10 studies (after stripping leading zeros)")
print(c.to_string())
c.to_csv('<project>/research_notes/NASA record verification/v6_identifiers/checks/a2_consensus_rr23.csv')
tag2animal={v['tag']:k for k,v in cons.items()}
wt2animals={}
for k,v in cons.items(): wt2animals.setdefault(v['wt'],[]).append(k)
p=o[o.osd=='665'].copy()
rows=[]
for _,r in p.iterrows():
    a=r.source
    exp=cons[a]
    tag_match_animal=tag2animal.get(r.tagn)
    rows.append(dict(sample=r['sample'],animal=a,group=r.group,tag665=r.rfid,tag_consensus=exp['tag'],tag_ok=(r.tagn==exp['tag']),tag665_belongs_to=tag_match_animal,
        wt665=r.wt,wt_consensus=exp['wt'],wt_ok=(float(r.wt)==float(exp['wt'])),wt665_belongs_to=wt2animals.get(float(r.wt)),
        alsda665=r.alsda,alsda_cons=exp['alsda'],alsda_ok=r.alsda==exp['alsda'],eud665=r.eud,eud_cons=exp['eud'],eud_ok=r.eud==exp['eud'],
        sex_ok=r.sex in exp['sex'],strain_ok=r.strain in exp['strain'],group_ok=r.group==exp['group']))
d=pd.DataFrame(rows)
pd.set_option('display.width',300)
print(d.to_string())
d.to_csv('<project>/research_notes/NASA record verification/v6_identifiers/checks/a2_osd665_rowwise.csv',index=False)
# animal-level
print('\nrows (30): tag ok',d.tag_ok.sum(),'wt ok',d.wt_ok.sum(),'alsda ok',d.alsda_ok.sum(),'eud ok',d.eud_ok.sum(),'sex ok',d.sex_ok.sum(),'strain ok',d.strain_ok.sum(),'group ok',d.group_ok.sum())
# per animal (27): animal counted ok if ALL its rows ok / any row ok
g=d.groupby('animal',sort=False).agg(n_rows=('tag_ok','size'),tag_any=('tag_ok','any'),tag_all=('tag_ok','all'),wt_any=('wt_ok','any'),wt_all=('wt_ok','all'))
print(g.to_string()); print('animals:',len(g),'tag any ok',g.tag_any.sum(),'tag all ok',g.tag_all.sum(),'wt any ok',g.wt_any.sum(),'wt all ok',g.wt_all.sum())
