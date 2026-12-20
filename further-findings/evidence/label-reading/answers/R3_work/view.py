import csv,sys,re,collections
L="label-reading/tables/"
s=sys.argv[1];a=int(sys.argv[2]);b=int(sys.argv[3])
rows=list(csv.reader(open(L+s+".csv",newline="")))
h=rows[0];R=rows[1:];N=len(R)
skip={"nasa_parameters","study","nasa_sample_file","archive_records_found","nasa_accessions_without_record","geo_organism","biosample_organism","biosample_found_via","biosample_admin_fields","ena_sample_accession","ena_sample_alias","ena_experiment_alias","ena_library_name","ena_organism","ena_accessions","biosample_accession","geo_accession","ena_sample_title","biosample_sample_name"}
ab={"geo_title":"gT","geo_source_name":"gS","geo_characteristics":"gC","geo_description":"gD","biosample_title":"bT","biosample_attributes":"bA","biosample_description":"bD","ena_experiment_title":"eT","ena_description":"eD","nasa_archive_accessions":"acc","nasa_comments":"NC"}
arch=lambda n:n.startswith(("geo_","biosample_","ena_"))
def pieces(v): return [x.strip() for x in re.split(r" \| | / | \|\| ",v.replace("\n"," / ")) if x.strip()]
# frequency of archive pieces
nz=lambda x:re.sub(r"(GSM|SRR|SRS|SRX|SAMN|SAMD|SAMEA|DRR|DRS|ERR|ERS|Rep|rep|repeat\s+|rep|Subject-)\s*\d+",lambda m:m.group(1)+"#",x)
cnt=collections.Counter()
for r in R:
    st=set()
    for j,n in enumerate(h):
        if arch(n) and n not in skip: st|={x.lower() for x in pieces(r[j])}
    cnt.update(st)
common=[p for p,c in cnt.items() if c>=0.8*N and N>4]
nasacols=[j for j,n in enumerate(h) if not arch(n) and n not in skip and n not in("sample_name","source_name","nasa_comments","nasa_archive_accessions")]
nconst={j for j in nasacols if len({r[j] for r in R})==1}
if a==0:
    print("NASA const:",{h[j]:R[0][j] for j in nconst if R[0][j]})
    print("ARCH common:",common)
    print("NASA cols:",[h[j].replace("Characteristics","C").replace("Factor Value","F") for j in nasacols if j not in nconst])
prev=[]
for i,r in enumerate(R,1):
    if not(a<=i<=b): continue
    arc=" ".join(r[j] for j,n in enumerate(h) if arch(n)).lower()
    out=[r[1].replace(" extract 1",""),r[2]]
    out.append("[" + "|".join(r[j] for j in nasacols if j not in nconst) + "]")
    nc=[x for x in r[h.index("nasa_comments")].replace("\n"," / ").split("; ") if not x.startswith("Original Submitted") and x.split(": ",1)[-1].strip().lower() not in arc]
    if nc: out.append("NC="+"; ".join(nc))
    ac=r[h.index("nasa_archive_accessions")]
    if not re.fullmatch(r"\S+ \((sample_table|name)\)",ac): out.append("acc="+ac)
    seen=set(common)
    for j,n in enumerate(h):
        if not arch(n) or n in skip or not r[j].strip(): continue
        new=[]
        for x in pieces(r[j]):
            if n in ("ena_experiment_title","ena_description","biosample_description"):
                y=x
                for q in sorted(seen,key=len,reverse=True):
                    if len(q)>8 and q in y.lower(): y=re.sub(re.escape(q),"~",y,flags=re.I)
                if y!=x: x=y
            xl=x.lower()
            if xl in seen: continue
            seen.add(xl)
            for q in common:
                if len(q)>12 and q in xl: xl=xl.replace(q,"")
            if xl.strip(" :;|")=="" : continue
            # drop if contained in already-shown text
            new.append(x)
        if new:
            vv=" | ".join(new)
            if len(vv)>260: vv=vv[:260]+"..."
            out.append(ab.get(n,n)+"="+vv)
    res=[]
    for k,x in enumerate(out):
        key=nz(x)
        if k<len(prev) and prev[k]==key and k>1: res.append("~")
        else: res.append(x)
    prev=[nz(x) for x in out]
    print(i,"; ".join(res))
