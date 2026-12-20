import pandas as pd,csv,re
X='downloads/'
e=pd.concat([pd.read_csv(X+f'h5_{p}.tsv',sep='\t') for p in ['PRJNA659567','PRJNA667181']])
d='data/OSD-350/OSD-350_metadata_GLDS-350-ISA/'
s=list(csv.reader(open(d+'s_OSD-350.txt'),delimiter='\t')); sh=s[0]
org={r[0]:r[sh.index('Characteristics[Organism]')] for r in s[1:]}
a=list(csv.reader(open(d+'a_OSD-350_genome-sequencing_nucleotide-sequencing_Illumina.txt'),delimiter='\t')); ah=a[0]
nasa={}
for row in a[1:]:
    for m in re.findall(r'SRR\d+',row[ah.index('Raw Data File')]): nasa[m]=row[0]
e['nasa_name']=e.run_accession.map(nasa); e['nasa_org']=e.nasa_name.map(org)
e['alias_norm']=e.sample_alias.str.replace('_','-')
e['name_match']=e.alias_norm==e.nasa_name
e['species_match']=e.scientific_name==e.nasa_org
x=e[e.nasa_name.notna()]
print('NASA samples',len(org),'; runs mapped',len(x),'name matches ENA alias:',int(x.name_match.sum()),'species matches:',int(x.species_match.sum()))
print('NASA sample names not matched by any ENA alias:',sorted(set(org)-set(e.alias_norm)))
print('ENA aliases not in NASA samples:',sorted(set(e.alias_norm)-set(org)))
# alternative: if we map by ENA alias -> NASA sample name, does species match?
e['org_by_alias']=e.alias_norm.map(org)
y=e[e.org_by_alias.notna()]
print('by alias: ',len(y),'species match',int((y.scientific_name==y.org_by_alias).sum()))
print(x[~x.species_match][['run_accession','nasa_name','nasa_org','sample_alias','scientific_name']].to_string())
