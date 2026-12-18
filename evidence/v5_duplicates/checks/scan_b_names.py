# Route (b): identical sample names across studies (catalogue/samples.csv)
import csv,collections,itertools,re
OUT='research_notes/NASA record verification/v5_duplicates/checks/'
by=collections.defaultdict(set); n_per=collections.Counter()
name_studies=collections.defaultdict(set)
for r in csv.DictReader(open('catalogue/samples.csv')):
    s=r['sample'].strip(); 
    by[r['study']].add(s); name_studies[s].add(r['study'])
nstud={s:len(v) for s,v in by.items()}
def norm(s): return re.sub(r'[\s_\-\.]+','',s.lower())
# name specificity: number of studies using a name
spread=collections.Counter(len(v) for v in name_studies.values())
print("distinct names:",len(name_studies),"; names in >=2 studies:",sum(1 for v in name_studies.values() if len(v)>=2))
pairs=collections.defaultdict(set)
for n,ss in name_studies.items():
    if len(ss)<2 or len(ss)>8: continue   # names used in >8 studies are generic (Control_1 etc.)
    for a,b in itertools.combinations(sorted(ss,key=lambda x:int(x.split('-')[1])),2): pairs[(a,b)].add(n)
rows=[]
for (a,b),ns in pairs.items():
    rows.append((a,b,len(ns),nstud[a],nstud[b],len(ns)/min(nstud[a],nstud[b]),sorted(ns)[:5]))
rows.sort(key=lambda r:(-r[5],-r[2]))
with open(OUT+'scan_b_name_pairs.tsv','w') as f:
    f.write('studyA\tstudyB\tshared_names\tnA\tnB\tfrac_of_smaller\texamples\n')
    for r in rows: f.write('\t'.join(map(str,r[:6]))+'\t'+'|'.join(r[6])+'\n')
print("pairs (names used in <=8 studies):",len(rows))
for r in rows[:60]: print(r[0],r[1],r[2],r[3],r[4],round(r[5],2),r[6][:3])
