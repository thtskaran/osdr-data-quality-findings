# OSD-794: compare the collection date in (a) NASA's sample table (Comment[Collection Date]), (b) the BioSample record, (c) Table 1 of the paper (Front. Microbiol. 2021, PMC8358432: sample ID, set, sampling date).
import re,csv,datetime
R=''
t=open(R+'downloads/PMC8358432.html',errors='ignore').read()
t=re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>',' ',t); t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'\s+',' ',t)
paper={}
for m in re.finditer(r'(JC-\d+) (\d{1,2}/\d{1,2}/\d{4})',t):
    sets=re.findall(r'SET-\d',t[:m.start()])
    d=datetime.datetime.strptime(m.group(2),'%m/%d/%Y').date().isoformat(); paper[m.group(1)]=(sets[-1],d)
print('samples with a date in paper Table 1:',len(paper))
rows=list(csv.DictReader(open(R+'label-reading/tables/OSD-794.csv')))
n=0;same_bs=same_nasa=same_arch_nasa=0;miss=0;rowsout=[]
for r in rows:
    sid=r['source_name']
    bs=re.search(r'collection_date: ([^|]*)',r['biosample_attributes']).group(1).strip()
    na=re.search(r'Collection Date: (\d\d-\w+-\d{4})',r['nasa_comments']).group(1)
    na=datetime.datetime.strptime(na,'%d-%b-%Y').date().isoformat()
    p=paper.get(sid)
    if not p: miss+=1; rowsout.append([sid,na,bs,'',''] ); continue
    n+=1; same_bs+= p[1]==bs; same_nasa+= p[1]==na
    rowsout.append([sid,na,bs,p[1],p[0]])
print('rows matched to paper:',n,'| paper date == BioSample date:',same_bs,'| paper date == NASA date:',same_nasa,'| no paper entry:',miss)
for x in rowsout:
    if x[3] and x[3]!=x[2]: print('BioSample differs from paper:',x)
w=csv.writer(open(R+'label-reading/verification_B/checks/lb_794_dates.csv','w')); w.writerow(['sample','nasa_date','biosample_date','paper_table1_date','paper_set']); w.writerows(rowsout)
