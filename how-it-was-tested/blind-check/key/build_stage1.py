import csv,json,re,random,os,sys
sys.path.insert(0,"blind-check/questions/key")
from qdata import Q
OUT="blind-check/questions/"; D=OUT+"key/"
V=""
S={r['study']:r for r in csv.DictReader(open("catalogue/studies.csv"))}
sel=json.load(open("sel.json"))
PL=("Arabidopsis","Brassica","Lactuca","Oryza","Zea","Solanum","Triticum","Physcomitrella","Pisum")
def plant(r):
    for s in re.findall(r"OSD-\d+",r['studies']):
        if s in S and S[s]['organism'].startswith(PL): return True
    return False
def sheet(r):
    ev=r.get('evidence_files_relative_to_second_batch') or r.get('evidence_files')
    base=V+r['_f']+"/"
    first=[e.strip() for e in ev.split(';') if '/claims/' in e or e.strip().startswith('claims')]
    for e in first+[r['id']]:
        for pre in [base,V,base+"plants/"]:
            p=os.path.normpath(pre+e)
            if os.path.exists(p) and p.endswith('.md'): return p
    return "NOT FOUND: "+ev[:80]
rows=[];miss=[]
for r in sel:
    if r['id'] not in Q: miss.append(r['id']);continue
    fv=r.get('FINAL_verdict') or r['final_verdict']
    rows.append(dict(batch=r['_b'],id=r['id'],study=r['studies'],tier=r['tier'],final_verdict=fv,kind=Q[r['id']][0],is_plant=plant(r),claim_sheet=sheet(r)))
print("missing Q:",miss)
w=csv.DictWriter(open(D+"all_single_check.csv","w",newline=""),fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
import collections
print(len(rows));print(collections.Counter(r['batch'] for r in rows))
print(collections.Counter((r['tier'][:6]) for r in rows))
print(collections.Counter(r['is_plant'] for r in rows))
print([r['id'] for r in rows if r['claim_sheet'].startswith("NOT")])
