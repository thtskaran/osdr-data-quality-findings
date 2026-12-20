import csv,json,re,collections
R=''
X=R+'downloads/'
s=list(csv.reader(open(R+'data/OSD-350/OSD-350_metadata_GLDS-350-ISA/s_OSD-350.txt'),delimiter='\t'))
a=list(csv.reader(open(R+'data/OSD-350/OSD-350_metadata_GLDS-350-ISA/a_OSD-350_genome-sequencing_nucleotide-sequencing_Illumina.txt'),delimiter='\t'))
sh,ah=s[0],a[0]
nasa={}
for row in s[1:]:
    d=dict(zip(sh,row)); nasa[d['Sample Name']]=dict(org=d['Characteristics[Organism]'],bs=d['Comment[BioSample accession]'])
for row in a[1:]:
    d=dict(zip(ah,row)); n=nasa[d['Sample Name']]
    n['run']=re.search(r'(SRR\d+)',d['Raw Data File']).group(1); n['gca']=d['Parameter Value[NCBI Assembly Accession]']
ena={}
for f in ['f3_ena_PRJNA659567.tsv','f3_ena_PRJNA667181.tsv']:
    for d in csv.DictReader(open(X+f),delimiter='\t'): ena[d['run_accession']]=d
asm={r['accession']:r for r in json.load(open(X+'f3_asm.json'))['reports']}
norm=lambda x:re.sub(r'[^A-Za-z0-9]','',x).upper()
bs_alias={d['sample_accession']:d for d in ena.values()}
out=[];cnt=collections.Counter()
for name,n in nasa.items():
    e=ena.get(n['run']); A=asm[n['gca']]
    o=dict(nasa_strain=name,nasa_species=n['org'],nasa_biosample=n['bs'],nasa_run=n['run'],nasa_gca=n['gca'])
    o['ena_run_strain']=e['strain'] if e else 'RUN_NOT_IN_ENA_PROJECTS'
    o['ena_run_biosample']=e['sample_accession'] if e else ''
    o['ena_run_species']=e['scientific_name'] if e else ''
    b=bs_alias.get(n['bs']); o['ena_biosample_strain']=b['strain'] if b else 'BIOSAMPLE_NOT_IN_ENA_RUNS'
    o['ena_biosample_species']=b['scientific_name'] if b else ''
    o['asm_strain']=A['organism'].get('infraspecific_names',{}).get('strain',''); o['asm_species']=A['organism']['organism_name']; o['asm_biosample']=A.get('biosample',{}).get('accession','')
    o['run_ok']=norm(o['ena_run_strain'])==norm(name)
    o['bs_ok']=norm(o['ena_biosample_strain'])==norm(name)
    o['asm_ok']=norm(o['asm_strain'])==norm(name)
    o['asm_species_same']=o['asm_species']==n['org']
    o['run_species_same']=o['ena_run_species']==n['org']
    o['bs_of_run_eq_nasa_bs']=o['ena_run_biosample']==n['bs']
    o['asm_bs_eq_nasa_bs']=o['asm_biosample']==n['bs']
    out.append(o)
    for k in ['run_ok','bs_ok','asm_ok','asm_species_same','run_species_same','bs_of_run_eq_nasa_bs','asm_bs_eq_nasa_bs']: cnt[(k,o[k])]+=1
w=csv.DictWriter(open(R+'label-second-check-x9/checks/F3_rows.csv','w'),fieldnames=list(out[0]));w.writeheader();w.writerows(out)
for k,v in sorted(cnt.items()): print(k,v)
# whole-project consistency in the archive itself
print('ENA runs',len(ena), 'NASA runs not in ENA', [n['run'] for n in nasa.values() if n['run'] not in ena])
print('ENA runs not in NASA', [r for r in ena if r not in {n['run'] for n in nasa.values()}])
# archive internal: does assembly strain's BioSample agree with ENA biosample alias strain?
bad=0
for A in asm.values():
    b=A.get('biosample',{}).get('accession',''); st=A['organism'].get('infraspecific_names',{}).get('strain','')
    al=bs_alias.get(b)
    if al and norm(al['strain'])!=norm(st): bad+=1; print('archive internal disagreement',A['accession'],b,st,al['strain'])
print('assembly vs ENA biosample strain disagreements',bad)

# ---- paper Table 1 (Microbiol Resour Announc 2021, PMC8104057) strain -> species(ITS), SRR
t=open(X+'f3_paper.xml').read(); t=re.sub(r'<[^>]+>','|',t); t=re.sub(r'\|+','|',t)
i=t.find('Summary of the draft WGS'); tb=[z.strip() for z in t[i:].split('|')]
paper={}
for k,x in enumerate(tb):
    if re.fullmatch(r'SRR\d+',x):
        paper[tb[k-5+0-0]] = None
rows=[]
for k,x in enumerate(tb):
    if re.fullmatch(r'SRR\d+',x): rows.append((tb[k-5],tb[k-4],tb[k-3],tb[k-2],x))
print('paper table rows',len(rows))
pap={r[0]:dict(its=r[1],srr=r[4]) for r in rows}
c=collections.Counter(); lines=[]
for o in out:
    p=pap.get(o['nasa_strain'])
    srr_p=p['srr'] if p else None
    c['nasa_run_eq_paper_run_for_NASA_strain',srr_p==o['nasa_run']]+=1
    # archive: which strain does the paper put on NASA's run?
    ps=[k for k,v in pap.items() if v['srr']==o['nasa_run']]
    c['archive_run_strain_eq_paper_strain_for_run', bool(ps) and norm(ps[0])==norm(o['ena_run_strain'])]+=1
    c['nasa_species_eq_paper_ITS_species_of_NASA_strain', bool(p) and p['its']==o['nasa_species']]+=1
    c['archive_asm_species_eq_paper_ITS_species_for_run', bool(ps) and pap[ps[0]]['its']==o['asm_species']]+=1
    lines.append((o['nasa_strain'],srr_p,o['nasa_run'],ps))
for k,v in sorted(c.items()): print(k,v)
for l in lines:
    if l[1]!=l[2]: print('NASA strain',l[0],'paper run',l[1],'NASA run',l[2],'paper strain of NASA run',l[3])
