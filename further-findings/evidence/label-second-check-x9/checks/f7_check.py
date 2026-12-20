import csv,re,collections
R=''; X=R+'downloads/'
OUT=R+'label-second-check-x9/checks/'
s=list(csv.reader(open(R+'data/OSD-340/OSD-340_metadata_OSD-340-ISA/s_OSD-340.txt'),delimiter='\t')); h=s[0]
a=list(csv.reader(open(R+'data/OSD-340/OSD-340_metadata_OSD-340-ISA/a_OSD-340_genome-sequencing_nucleotide-sequencing_Illumina.txt'),delimiter='\t'))
srr={r[0]:re.findall(r'(SRR\d+)',r[-1]) for r in a[1:]}
ena={d['run_accession']:d for d in csv.DictReader(open(X+'f7_ena.tsv'),delimiter='\t')}
nasa={}
for r in s[1:]:
    d=dict(zip(h,r)); nasa[d['Sample Name']]=dict(src=d['Source Name'],sex=d['Characteristics[Sex]'],gt=d['Factor Value[Genotype]'],ir=d['Factor Value[Ionizing Radiation]'],dose=d['Factor Value[Absorbed Radiation Dose]'],run=srr[d['Sample Name']][0],nruns=len(set(srr[d['Sample Name']])))
print('NASA samples',len(nasa),'runs with >1 SRR',sum(v['nruns']>1 for v in nasa.values()),'ENA runs',len(ena),'NASA runs in ENA',sum(v['run'] in ena for v in nasa.values()))
animal=lambda x: re.match(r'\s*(\d+)',x).group(1)
# map archive alias -> NASA sample row
alias2nasa={k:v for k,v in nasa.items()}
rows=[];ok=0
for name,v in nasa.items():
    e=ena[v['run']]
    arch_alias=e['sample_alias']; arch_animal=animal(arch_alias); lib_animal=re.match(r'(\d+)',e['library_name']).group(1)
    nasa_animal=animal(name)
    same_alias=(arch_alias.strip()==name.strip()); same_animal=(arch_animal==nasa_animal)
    o=dict(nasa_sample=name,nasa_animal=nasa_animal,nasa_sex=v['sex'],nasa_geno=v['gt'],nasa_rad=v['ir'],nasa_dose=v['dose'],run=v['run'],ena_alias=arch_alias,ena_title=e['sample_title'],ena_library=e['library_name'],ena_biosample=e['sample_accession'],same_alias=same_alias,same_animal=same_animal,lib_animal_eq_nasa=(lib_animal==nasa_animal))
    other=(arch_alias if arch_alias in nasa else None) or next((n for n in nasa if animal(n)==arch_animal),None)
    if other and not same_animal:
        w=nasa[other]; o.update(other_sample=other,other_sex=w['sex'],other_geno=w['gt'],other_rad=w['ir'],other_dose=w['dose'])
        o['other_diff']=';'.join(k for k,a_,b_ in [('sex',v['sex'],w['sex']),('genotype',v['gt'],w['gt']),('radiation',v['ir'],w['ir']),('dose',v['dose'],w['dose'])] if a_!=b_)
    rows.append(o)
keys=sorted({k for o in rows for k in o}); w=csv.DictWriter(open(OUT+'F7_rows.csv','w'),fieldnames=keys); w.writeheader(); w.writerows(rows)
bad=[o for o in rows if not o['same_animal']]
print('alias identical:',sum(o['same_alias'] for o in rows),'animal id equal:',sum(o['same_animal'] for o in rows),'animal differs:',len(bad))
print('library animal differs from NASA animal:',sum(not o['lib_animal_eq_nasa'] for o in rows))
for o in bad: print(o['nasa_sample'],'|',o['run'],'-> ENA',o['ena_alias'],'lib',o['ena_library'],'| other animal differs in:',o.get('other_diff'),'| sex NASA',o['nasa_sex'],'other',o.get('other_sex'))
print('differ in sex',sum('sex' in (o.get('other_diff') or '') for o in bad),'genotype',sum('genotype' in (o.get('other_diff') or '') for o in bad),'radiation',sum('radiation' in (o.get('other_diff') or '') for o in bad),'dose',sum('dose' in (o.get('other_diff') or '') for o in bad),'any',sum(bool(o.get('other_diff')) for o in bad))
# ENA internal consistency: alias vs title vs library
inc=[(r,d['sample_alias'],d['sample_title'],d['library_name']) for r,d in ena.items() if animal(d['sample_alias'])!=d['sample_title'] or re.match(r'(\d+)',d['library_name']).group(1)!=d['sample_title']]
print('ENA rows where alias/title/library animal ids disagree among themselves:',len(inc),inc[:5])
# duplicates: animals sequenced twice?
print('animals with >1 NASA row',[k for k,c in collections.Counter(o['nasa_animal'] for o in rows).items() if c>1])
print('ENA runs per animal duplicates',[k for k,c in collections.Counter(animal(d['sample_alias']) for d in ena.values()).items() if c>1])
# BioSample sex check (archive's own attribute for the run's sample)
import json,os
sexbs={}
for r,d in ena.items():
    f=X+'f7_bs/'+d['sample_accession']+'.json'
    if os.path.exists(f):
        b=json.load(open(f)); sexbs[r]=(b['characteristics'].get('sex',[{'text':''}])[0]['text'].lower(),b['characteristics'].get('isolate',[{'text':''}])[0]['text'])
print('BioSamples read',len(sexbs))
mm=0;chk=0;iso_ok=0
for o in rows:
    if o['run'] in sexbs:
        chk+=1; sx,iso=sexbs[o['run']]
        iso_ok+= iso==o['ena_title']
        if sx!=o['nasa_sex'].lower(): mm+=1
print('rows checked',chk,'BioSample isolate == ENA sample_title (animal id)',iso_ok,'; BioSample sex differs from NASA row sex:',mm)
# animal's own sex per BioSample vs NASA sex of the animal id
own=0;n=0
for o in rows:
    # the BioSample whose isolate equals NASA animal id
    for r,(sx,iso) in sexbs.items():
        if iso==o['nasa_animal']: n+=1; own+= sx==o['nasa_sex'].lower()
print('NASA sex for animal id equals BioSample sex of that animal id:',own,'of',n)
