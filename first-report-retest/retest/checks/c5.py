import sys; sys.path.insert(0,'first-report-retest/retest/checks')
from common import *
s=s_table(343); print(s.shape); x=s[s['Sample Name'].str.contains('_22')]; print(x[['Source Name','Sample Name']+col(s,'Factor Value[Spaceflight]')].to_string())
print(pd.crosstab(s['Source Name'].str.replace(r'\d+','',regex=True),s[col(s,'Factor Value[Spaceflight]')[0]]))
print('unique source names',s['Source Name'].nunique(), s.groupby(col(s,'Factor Value[Spaceflight]')[0])['Source Name'].nunique().to_dict())
# C6
s=s_table(478); print(s[s['Source Name']=='F4'][['Sample Name']+col(s,'RFID')].to_string())
s2=s_table(583); c=col(s2,'RFID'); print('583',c); 
if c: print(s2[s2['Source Name'].str.contains('F4')][['Source Name']+c].drop_duplicates().to_string())
# C7
s=s_table(416); sub=s[s['Sample Name'].str.contains('GSM33307(70|71|72|73)')]
print(sub[['Source Name','Sample Name']+col(s,'organism part')].to_string())
print(s[col(s,'organism part')[0]].value_counts().to_string()); print(s['Source Name'].str.split().str[0].value_counts().head(10).to_string())
# C9
s=s_table(297); print(pd.crosstab(s[col(s,'Altered Gravity')[0]],'n')); print(s[col(s,'Flight Program')].drop_duplicates().to_string() if col(s,'Flight Program') else col(s,'Program'))
# C10
for osd in [428,434,436,450]:
    s=s_table(osd); c=col(s,'Altered Gravity')[0]; print(osd,len(s),s[c].value_counts().to_dict())
