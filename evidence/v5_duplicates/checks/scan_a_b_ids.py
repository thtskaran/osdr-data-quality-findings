# Routes (a) and (b): shared original accessions / publications / sample identifiers across the 650 studies.
import json,re,glob,os,csv,collections,itertools,sys
OUT='research_notes/NASA record verification/v5_duplicates/checks/'
studies=[r['study'] for r in csv.DictReader(open('catalogue/studies.csv'))]
acc_re=re.compile(r'\b(GSE\d{3,7}|GSM\d{4,8}|E-[A-Z]{3,5}-\d+|PRJ[NEDA]{1,2}\d+|[SED]RP\d{5,}|[SED]RR\d{5,}|[SED]RS\d{5,}|[SED]RX\d{5,}|SAMN\d+|SAMEA\d+|SAMD\d+|PXD\d{5,}|MTBLS\d+|ST\d{6}|GSM\d+|MSV\d{7,}|EGAS\d+|PMC\d{5,})\b')
tok=collections.defaultdict(lambda: collections.defaultdict(set))   # token -> study -> sources
pub=collections.defaultdict(set)   # pmid/doi -> studies
meta={}
for s in studies:
    d=json.load(open(f'catalogue/dossiers/{s}.json'))
    meta[s]=d
    for a in d.get('source_accession') or []:
        a=a.strip()
        tok[a][s].add('source_accession')
        m=re.match(r'E-GEOD-(\d+)',a)
        if m: tok['GSE'+m.group(1)][s].add('source_accession(E-GEOD)')
    for p in d.get('publications') or []:
        if p.get('pmid'): pub['PMID:'+str(p['pmid'])].add(s)
        if p.get('doi'): pub['DOI:'+p['doi'].lower()].add(s)
    for t in acc_re.findall((d.get('description') or '')+' '+(d.get('title') or '')): tok[t][s].add('description')
    # ISA text
    isa=d.get('isa_dir')
    if isa and os.path.isdir(isa):
        for f in glob.glob(isa+'/*.txt'):
            kind=os.path.basename(f)[0]
            txt=open(f,errors='replace').read()
            for t in set(acc_re.findall(txt)): tok[t][s].add('ISA_'+kind)
    # file names in the manifest handled in route c
# map E-GEOD/GSE equivalence: tok keys of E-GEOD-n added GSEn already
rows=[]
for t,ss in tok.items():
    if len(ss)>1 and not t.startswith('PMC'):
        rows.append((t,sorted(ss,key=lambda x:int(x.split('-')[1])),{k:sorted(v) for k,v in ss.items()}))
rows.sort(key=lambda r:(-len(r[1]),r[0]))
with open(OUT+'scan_a_shared_tokens.tsv','w') as f:
    f.write('token\tn_studies\tstudies\tsources\n')
    for t,ss,src in rows: f.write(f"{t}\t{len(ss)}\t{';'.join(ss)}\t{json.dumps(src)}\n")
print("tokens shared by >1 study:",len(rows))
# group into study pairs, counting only strong identifiers
pairs=collections.defaultdict(lambda: collections.defaultdict(list))
for t,ss,src in rows:
    for a,b in itertools.combinations(ss,2): pairs[(a,b)][t[:4] if t[:3] in('GSM','SRR','ERR','DRR','SRX','SRS','ERS') else 'ID'].append(t)
print("study pairs sharing >=1 token:",len(pairs))
with open(OUT+'scan_a_pairs.tsv','w') as f:
    f.write('studyA\tstudyB\tn_GSM\tn_SRR_ERR_etc\tn_other\texamples\n')
    for (a,b),g in sorted(pairs.items(),key=lambda kv:-sum(len(v) for v in kv[1].values())):
        n_gsm=len(g.get('GSM8',[]))+sum(len(v) for k,v in g.items() if k.startswith('GSM') and k!='GSM8')
        allt=[t for v in g.values() for t in v]
        gsm=[t for t in allt if t.startswith('GSM')]; run=[t for t in allt if re.match(r'[SED]R[RSX]',t)]; oth=[t for t in allt if t not in gsm and t not in run]
        f.write(f"{a}\t{b}\t{len(gsm)}\t{len(run)}\t{len(oth)}\t{','.join(allt[:6])}\n")
# shared publications
prow=[(k,sorted(v,key=lambda x:int(x.split('-')[1]))) for k,v in pub.items() if len(v)>1]
prow.sort(key=lambda r:-len(r[1]))
with open(OUT+'scan_a_shared_publications.tsv','w') as f:
    f.write('publication\tn\tstudies\n')
    for k,v in prow: f.write(f"{k}\t{len(v)}\t{';'.join(v)}\n")
print("publications shared by >1 study:",len(prow))
