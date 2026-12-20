import sys; sys.path.insert(0,'first-report-retest/retest/checks')
from common import *
import re
# C11
for osd in [457,690]:
    s=s_table(osd); c=col(s,'Strain'); print(osd,len(s),c,s[c[0]].value_counts().to_dict())
i=open(glob.glob(D+'OSD-457/OSD-457_metadata*/i_Investigation.txt')[0]).read()
print([m[:200] for m in re.findall(r'[^.\t]*C57BL/6[^.\t]*',i)][:4])
# C12 dates from investigation files
def inv(osd):
    t=open(glob.glob(D+f'OSD-{osd}/OSD-{osd}_metadata*/i_Investigation.txt')[0],errors='ignore').read().split('\n')
    keys=['Study Submission Date','Study Public Release Date','Project Title','Comment[Flight Program]','Comment[Mission Name]','Comment[Mission Start]','Comment[Mission End]','Study Title']
    out={}
    for l in t:
        p=l.split('\t')
        if p[0] in keys or any(p[0].startswith(k) for k in ['Comment[Mission','Study Submission','Study Public']): out[p[0]]=p[1:3]
    return out
for osd in [26,193,195,542,263,296,751]: print(osd,inv(osd))
# C13
a=a_tables(970)
for k,v in a.items():
    print(k,v.shape); en=col(v,'Extract Name')
    if en: print(' extract!=sample',int((v['Sample Name']!=v[en[0]]).sum()),'of',len(v))
print(sorted(set(f.split('/')[-1] for f in glob.glob(D+'OSD-970/*'))))
# C14
s=s_table(952); print(s.shape); t=col(s,'Recording Light Cycle'); print(t); 
tc=[c for c in s.columns if 'time' in c.lower() or 'Recording' in c]; print(tc)
# F2
for osd in [616,617,652,653]:
    s=s_table(osd); c=col(s,'Altered Gravity')[0]; print(osd,len(s),s[c].value_counts().to_dict())
# F3
for osd in [758,759,1003]:
    s=s_table(osd); c=col(s,'Altered Gravity')[0]; print(osd,len(s),s[c].value_counts().to_dict())
# F4
s=s_table(92); c=col(s,'absorbed radiation dose'); print(92,c,s[c[0]].value_counts().to_dict(), s[c[1]].value_counts().to_dict() if len(c)>1 else s[[x for x in s.columns if 'Unit' in x]].head())
print(list(s.columns))
