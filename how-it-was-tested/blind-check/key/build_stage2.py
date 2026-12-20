import csv,json,re,random,os,sys,collections
sys.path.insert(0,"blind-check/questions/key")
from qdata import Q
OUT="blind-check/questions/"; D=OUT+"key/"
S={r['study']:r for r in csv.DictReader(open("catalogue/studies.csv"))}
rows=list(csv.DictReader(open(D+"all_single_check.csv")))
rows=[r for r in rows if r['id']!='A01']          # already second-checked via third_batch T01
dec=json.load(open(D+"decoys_stage0.json"))
FIELD_TXT={
 "strain":("the strain recorded for each sample","the strain stated in the paper's methods and the GEO sample characteristics"),
 "group sizes":("the number of samples in each experimental group (from the sample table factors)","the group sizes stated in the paper"),
}
OVER={"OSD-524":"strain","OSD-287":"strain","OSD-178":"group sizes"}
for d in dec:
    if d['study'] in OVER:
        f=OVER[d['study']];d['field']=f
        d['q']=f"In {d['study']} ({S[d['study']]['title'][:90]}), compare {FIELD_TXT[f][0]} in NASA's sample table with {FIELD_TXT[f][1]}. "
# tier group
def tg(r):
    if r['final_verdict'].startswith("CANNOT"): return "CD"
    return r['tier'].strip()[:1]
for r in rows: r['tier_g']=tg(r)
def paper(study):
    s=[x for x in re.findall(r"OSD-\d+",study) if x in S]
    if not s: return ""
    r=S[s[0]]
    return f" (NASA's catalogue links the paper PMID {r['pubmed']}, DOI {r['doi']}, to {s[0]}.)" if r['pubmed'] else ""
REPORT="For each row, sample or field you examine: the value in NASA's record, the value in the outside source, whether they agree, and the number of rows examined and the number that disagree. If any disagree, say which side is wrong and why, and give the value you think is right. If you find nothing wrong, say so and what you checked."
items=[]
for r in rows:
    q=Q[r['id']][1]+paper(r['study'])+" List any that do not agree, say which side is right and why."
    items.append(dict(src=r['id'],decoy=False,study=r['study'],is_plant=(r["is_plant"]=="True"),question=q,first=r['final_verdict'],tier=r['tier'],tier_g=r['tier_g'],kind=r['kind'],batch=r['batch']))
for i,d in enumerate(dec):
    q=d['q']+paper(d['study'])+" List any that do not agree, say which side is right and why."
    items.append(dict(src=f"DECOY{i+1:02d}",decoy=True,study=d['study'],is_plant=d['is_plant'],question=q,first="no error known",tier="",tier_g="D",kind=f"decoy ({d['kind']}; field {d['field']})",batch="decoy"))
rng=random.Random(20261219); rng.shuffle(items)
# corrected values
corr={}
import glob
V=""
for f,cv in [("second_batch","correct_value_if_known"),("third_batch","correct_value"),("fourth_batch","correct_value"),("label_reading","correct_value")]:
    for x in csv.DictReader(open(V+f+"/consolidated.csv")): corr[x['id']]=x[cv]
for n,it in enumerate(items,1): it['brief_id']=f"B{n:03d}"
w=csv.writer(open(OUT+"briefs.csv","w",newline=""));w.writerow(["brief_id","study","is_plant","question","what_to_report"])
for it in items: w.writerow([it['brief_id'],it['study'],it['is_plant'],it['question'],REPORT])
k=csv.writer(open(D+"key.csv","w",newline=""));k.writerow(["brief_id","source_id","batch_of_source","is_decoy","first_verdict","tier","corrected_value","kind_of_fault"])
for it in items: k.writerow([it['brief_id'],it['src'],it['batch'],it['decoy'],it['first'],it['tier'],corr.get(it['src'],""),it['kind']])
# batches: stratified by (plant, decoy, tier_g) round robin
def split(sub,names):
    sub=sorted(sub,key=lambda x:(x['decoy'],x['tier_g'],x['brief_id']))
    bs=[[] for _ in names]
    for i,it in enumerate(sub): bs[i%len(names)].append(it)
    for nm,b in zip(names,bs):
        b.sort(key=lambda x:x['brief_id'])
        with open(OUT+f"briefs_{nm}.csv","w",newline="") as fh:
            ww=csv.writer(fh);ww.writerow(["brief_id","study","is_plant","question","what_to_report"])
            for it in b: ww.writerow([it['brief_id'],it['study'],it['is_plant'],it['question'],REPORT])
        c=collections.Counter(("decoy" if x['decoy'] else "T"+x['tier_g']) for x in b)
        print(nm,len(b),dict(c))
np_=[i for i in items if not i['is_plant']];pl=[i for i in items if i['is_plant']]
split(np_,["NP1","NP2","NP3","NP4"]);split(pl,["P1","P2"])
print(len(items),sum(i['decoy'] for i in items))
c=collections.Counter((i['batch'],i['tier_g']) for i in items if not i['decoy']);print(sorted(c.items()))
print(collections.Counter(i['tier_g'] for i in items if not i['decoy']))
