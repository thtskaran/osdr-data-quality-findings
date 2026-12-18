import csv,glob,re
ok=bad=0
for f in glob.glob('<project>/data/OSD-*/*contrasts*.csv'):
    r=list(csv.reader(open(f,encoding='utf-8',errors='replace')))
    if len(r)<3: continue
    for h,x,y in zip(r[0][1:],r[1][1:],r[2][1:]):
        m=re.match(r'^\((.*)\)v\((.*)\)$',h)
        if not m: continue
        for raw,proc in ((m.group(1),x),(m.group(2),y)):
            if re.sub(r'[^\w.]','.',raw)==proc: ok+=1
            else: bad+=1
print('all contrast-column groups: emulation matches',ok,'mismatch',bad)
