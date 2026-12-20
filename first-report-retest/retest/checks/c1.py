import sys; sys.path.insert(0,'first-report-retest/retest/checks')
from common import *
import re
def per_animal(osd):
    s=s_table(osd)
    rf=col(s,'RFID')[0]; bw=col(s,'Body Weight upon Euth')
    bw=bw[0] if bw else None
    s['animal']=s['Source Name']
    g=s.groupby('animal').agg(lambda x:x.iloc[0])
    return g[rf], (g[bw] if bw else None)
ref_t,ref_w=per_animal(463)
print('ref animals',len(ref_t))
for osd in [463,464,465,506,512,513,515,525,576,665,666,770]:
    try: t,w=per_animal(osd)
    except Exception as e: print(osd,'ERR',e); continue
    common=[a for a in ref_t.index if a in t.index]
    norm=lambda x:x.lstrip('0')
    ag=sum(1 for a in common if t[a]==ref_t[a]); agn=sum(1 for a in common if norm(t[a])==norm(ref_t[a]))
    agw=sum(1 for a in common if w is not None and w[a]==ref_w[a]) if w is not None else None
    print(osd,'animals',len(t),'common with 463',len(common),'tag exact',ag,'tag ignoring leading zeros',agn,'weight equal',agw)
t,w=per_animal(665)
print(pd.DataFrame({'ref463_tag':ref_t,'t665':t,'ref_w':ref_w,'w665':w}).loc[['RR-23_F1','RR-23_F2','RR-23_F3','RR-23_GC4','RR-23_V5','RR-23_V9']].to_string())
print('tags in 665 for last animals', t.tail(4).to_dict()); print('ref tags last', ref_t.tail(4).to_dict())
print('3205,4C29,6438 anywhere in 665 tags:',[x in set(t.values) for x in ['3205','4C29','6438']])
s=s_table(665); print(s[['Source Name']+col(s,'RFID')+col(s,'Euthanasia Date')+col(s,'Body Weight upon')].to_string())
