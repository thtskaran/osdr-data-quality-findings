import pandas as pd,csv,re
X='downloads/'
e=pd.concat([pd.read_csv(X+f'h5_{p}.tsv',sep='\t').assign(proj=p) for p in ['PRJNA659567','PRJNA667181']])
print(len(e)); 
r=list(csv.reader(open('data/OSD-350/OSD-350_metadata_GLDS-350-ISA/a_OSD-350_genome-sequencing_nucleotide-sequencing_Illumina.txt'),delimiter='\t')); h=r[0]
nasa={}
for row in r[1:]:
    for m in re.findall(r'SRR\d+',row[h.index('Raw Data File')]): nasa[m]=row[0]
e['in_NASA']=e.run_accession.isin(nasa); e['NASA_name']=e.run_accession.map(nasa)
pd.set_option('display.width',250); pd.set_option('display.max_columns',30); pd.set_option('display.max_colwidth',60)
print(e[['proj','run_accession','sample_accession','sample_alias','sample_title','scientific_name','library_strategy','read_count','first_public','in_NASA','NASA_name']].sort_values('run_accession').to_string())
print('NASA runs not in ENA:',set(nasa)-set(e.run_accession))
print('unique NASA runs',len(nasa),'ENA runs',e.run_accession.nunique(),'extra',sorted(set(e.run_accession)-set(nasa)))
