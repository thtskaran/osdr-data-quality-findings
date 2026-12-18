# Build the proposed corrected tag/weight/ALSDA/euth-date columns for each OSD-665 sample row, from the 10 other RR-23 studies.
import pandas as pd, glob, collections
rows=[]
for n in [463,464,506,512,513,515,525,576,666,770]:
    f=glob.glob(f'data/OSD-{n}/*/s_OSD-{n}.txt')[0]; d=pd.read_csv(f,sep='\t',dtype=str)
    tc=[c for c in d.columns if 'RFID' in c][0]; wc=[c for c in d.columns if 'Body Weight upon' in c][0]
    ac=[c for c in d.columns if 'ALSDA Subject ID' in c][0]
    ec=[c for c in d.columns if 'Euthanasia Date' in c][0]
    for _,r in d.iterrows(): rows.append((n,r['Source Name'],r[tc],r[wc],r[ac],r[ec]))
o=pd.DataFrame(rows,columns='osd source tag wt alsda eud'.split())
def pad(t): t=t.strip().upper(); return t.zfill(4)
o['tag4']=o.tag.map(pad)
cons={}
for a,g in o.groupby('source'):
    cons[a]=dict(tag=g.tag4.value_counts().index[0],n_tag=g.tag4.nunique(),wt=g.wt.value_counts().index[0],n_wt=g.wt.nunique(),
                 alsda=g.alsda.value_counts().index[0],eud=g.eud.value_counts().index[0],n_studies=g.osd.nunique(),n_formats_tag=g.tag.nunique())
p=pd.read_csv(glob.glob('data/OSD-665/*/s_OSD-665.txt')[0],sep='\t',dtype=str)
tc=[c for c in p.columns if 'RFID' in c][0]; wc=[c for c in p.columns if 'Body Weight upon' in c][0]; ac=[c for c in p.columns if 'ALSDA Subject ID' in c][0]; ec=[c for c in p.columns if 'Euthanasia Date' in c][0]
ev=pd.read_csv('research_notes/NASA record verification/v6_identifiers/checks/a4_EDL_vs_muscles_S.csv',index_col=0)
out=[]
for _,r in p.iterrows():
    c=cons[r['Source Name']]
    out.append({'sample_name':r['Sample Name'],'source_name':r['Source Name'],
      'RFID_current':r[tc],'RFID_proposed':c['tag'],'RFID_changes':pad(r[tc])!=c['tag'],
      'body_weight_g_current':r[wc],'body_weight_g_proposed':c['wt'],'weight_changes':float(r[wc])!=float(c['wt']),
      'ALSDA_subject_id_current':r[ac],'ALSDA_subject_id_proposed':c['alsda'],'ALSDA_changes':r[ac]!=c['alsda'],
      'euthanasia_date_current':r[ec],'euthanasia_date_proposed':c['eud'],'date_changes':r[ec]!=c['eud'],
      'n_other_studies_agreeing':c['n_studies'],'distinct_values_among_them(tag,weight)':f"{c['n_tag']},{c['n_wt']}"})
O=pd.DataFrame(out)
O.to_csv('research_notes/NASA record verification/v6_identifiers/osd665_corrected_columns.csv',index=False)
print(O[['sample_name','RFID_current','RFID_proposed','body_weight_g_current','body_weight_g_proposed','ALSDA_subject_id_current','ALSDA_subject_id_proposed','euthanasia_date_current','euthanasia_date_proposed']].to_string())
print('rows',len(O),'RFID changes',O.RFID_changes.sum(),'weight changes',O.weight_changes.sum(),'ALSDA changes',O.ALSDA_changes.sum(),'date changes',O.date_changes.sum())
a=O.groupby('source_name',sort=False)[['RFID_changes','weight_changes']].any(); print('animals with any RFID change',a.RFID_changes.sum(),'of',len(a),'; any weight change',a.weight_changes.sum())
