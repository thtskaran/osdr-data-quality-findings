import csv,json,re,random,os
V=""
S={r['study']:r for r in csv.DictReader(open("catalogue/studies.csv"))}
rng=random.Random(20261219)
examined={};
for f,col in [("second_batch","studies"),("third_batch","studies"),("fourth_batch","studies"),("label_reading","studies")]:
    for r in csv.DictReader(open(V+f+"/consolidated.csv")):
        for s in re.findall(r"OSD-\d+",r[col]): examined.setdefault(s,set()).add(r['id'])
sel=json.load(open("sel.json"))
withf={}
for r in sel:
    for s in re.findall(r"OSD-\d+",r['studies']): withf.setdefault(s,[]).append(r['id'])
PL=("Arabidopsis","Brassica","Lactuca")
def cls(o):
    if o.startswith(PL): return "plant"
    if o in("Mus musculus","Rattus norvegicus","Drosophila melanogaster","Danio rerio","Caenorhabditis elegans"): return "animal"
    if o=="Homo sapiens": return "human"
    return None
FIELDS={
 "animal":[("sex","the sex recorded for each sample","the sex stated in the paper's methods and, where GEO has it, the GEO sample characteristics"),
           ("strain","the strain recorded for each sample","the strain stated in the paper's methods and the GEO sample characteristics"),
           ("tissue","the tissue/material recorded for each sample","the tissue stated in the paper and in the GEO sample titles"),
           ("group sizes","the number of samples in each experimental group (from the sample table factors)","the group sizes stated in the paper"),
           ("age","the age recorded for the animals","the age stated in the paper's methods")],
 "human":[("tissue","the cell type or tissue recorded for each sample","the cell type or tissue stated in the paper and in the GEO sample titles"),
          ("group sizes","the number of samples in each experimental group (from the sample table factors)","the group sizes stated in the paper"),
          ("factor","the experimental factor value of each sample (condition/time)","the condition named in each sample's GEO title and in the paper")],
 "plant":[("genotype","the genotype recorded for each sample","the genotype stated in the paper's methods and in the GEO sample characteristics"),
          ("tissue","the tissue recorded for each sample","the tissue stated in the paper and in the GEO sample titles"),
          ("group sizes","the number of samples in each experimental group (from the sample table factors)","the group sizes stated in the paper"),
          ("growth duration","the plant age or growth duration recorded for the samples","the growth period stated in the paper's methods")],
}
def ok(s):
    r=S[s]
    try: n=int(r['n_samples'])
    except: return False
    return r['pubmed'] and 6<=n<=100 and cls(r['organism']) and os.path.isdir("data/"+s)
withpool=sorted(s for s in withf if s in S and ok(s))
nonepool=sorted(s for s in S if s not in examined and ok(s))
print(len(withpool),len(nonepool))
picks=[("with_findings",s) for s in rng.sample(withpool,12)]+[("no_findings",s) for s in rng.sample(nonepool,13)]
rng.shuffle(picks)
dec=[]
for kind,s in picks:
    r=S[s];c=cls(r['organism']);f=rng.choice(FIELDS[c])
    q=f"In {s} ({r['title'][:90]}), compare {f[1]} in NASA's sample table with {f[2]}. "
    dec.append(dict(study=s,kind=kind,field=f[0],q=q,is_plant=(c=="plant"),organism=r['organism'],other=withf.get(s,[])))
    print(kind,s,r['organism'],'|',r['n_samples'],'|',f[0],'| other findings:',withf.get(s),'|',r['title'][:70])
json.dump(dec,open("blind-check/questions/decoys_stage0.json","w"),indent=1)
