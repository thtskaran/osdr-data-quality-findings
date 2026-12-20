import sys; sys.path.insert(0,'first-report-retest/retest/checks')
from common import *
# C2
for osd in [463,576,525,665]:
    s=s_table(osd)
    ed=col(s,'Euthanasia Date'); dd=col(s,'Dissection Date')
    grp=col(s,'Factor Value[Spaceflight]')
    print('OSD',osd,'cols',ed,dd,grp)
    g=grp[0]
    for c in ed+dd:
        print('  ',c); print(pd.crosstab(s[g],s[c]).to_string())
s=s_table(665); print(s[['Source Name']+col(s,'Spaceflight')+col(s,'Euthanasia Date')].to_string())
i=open(glob.glob(D+'OSD-576/OSD-576_metadata*/i_Investigation.txt')[0]).read()
import re
print([m for m in re.findall(r'[^.]*Jan[^.]*\.',i)][:3])
# C3
for osd in [667,563,564,612,899,900]:
    s=s_table(osd)
    a=col(s,'Age at Euthanasia')[0]; g=col(s,'Factor Value[Spaceflight]')[0]; al=col(s,'Age at Launch')
    print('OSD',osd,len(s)); print(pd.crosstab(s[g],s[a]).to_string()); 
    if al: print(pd.crosstab(s[g],s[al[0]]).to_string())
# C4
for osd in [162,137,161,163,270,352]:
    s=s_table(osd); c=col(s,'Biospecimen Subject')
    g=col(s,'Factor Value[Spaceflight]')
    print('OSD',osd,c,g)
    if c and g: print(pd.crosstab(s[g[0]],s[c[0]]).to_string())
s=s_table(162); print(s[['Source Name']+col(s,'Spaceflight')+col(s,'Biospecimen Subject')].drop_duplicates().to_string())
