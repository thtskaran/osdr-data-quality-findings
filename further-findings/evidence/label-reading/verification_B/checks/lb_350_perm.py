# OSD-350: is NASA's sample name -> BioSample/SRR link permuted? Independent evidence: the species named in the ENA experiment title of the attached run.
# Prediction if NASA's link is right: ENA species of the run attached to sample X == NASA's Organism for X.
# Prediction if the archive's strain names are right and NASA's link is permuted: ENA species == NASA's Organism for the sample whose NASA name equals the BioSample strain.
import csv,re
T='label-reading/tables/OSD-350.csv'
rows=list(csv.DictReader(open(T)))
norm=lambda s: re.sub(r'[_\s]','-',s.strip()).upper()
org_by_name={norm(r['sample_name']):r['Characteristics[Organism]'] for r in rows}
def sp(t):
    m=re.search(r'sequencing: ((?:Aspergillus|Penicillium) \w+)',t); return m.group(1) if m else ''
def bs_strain(r):
    m=re.search(r'strain: ([^|]+)',r['biosample_attributes']); return m.group(1).strip() if m else ''
out=[];a=b=0;n=0;perm=0;same=0
for i,r in enumerate(rows):
    ena=sp(r['ena_experiment_title']); nasa=r['Characteristics[Organism]']; arch=bs_strain(r)
    arch_org=org_by_name.get(norm(arch),'?')
    ok_nasa=(ena==nasa); ok_arch=(ena==arch_org)
    a+=ok_nasa; b+=ok_arch; n+=1
    ident = norm(r['sample_name'])==norm(arch); same+=ident
    out.append([i+1,r['sample_name'],nasa,r['nasa_archive_accessions'].split(' (')[0],arch,ena,arch_org,'Y' if ok_nasa else 'N','Y' if ok_arch else 'N','same' if ident else 'differs'])
w=csv.writer(open('label-reading/verification_B/checks/lb_350_perm.csv','w'))
w.writerow(['row','nasa_sample_name','nasa_organism','nasa_sample_SAMN','biosample_strain','ENA_species_of_attached_run','nasa_organism_of_sample_named_like_biosample_strain','ENA==NASA_organism','ENA==organism_by_biosample_strain','name_vs_strain'])
w.writerows(out)
print('rows',n,'| BioSample strain equals NASA sample name:',same)
print('ENA species of attached run equals NASA organism for the sample:',a,'of',n)
print('ENA species equals NASA organism of the sample named by the BioSample strain:',b,'of',n)
# how many distinct strain names
print('distinct NASA names',len(set(norm(r['sample_name']) for r in rows)),'distinct BioSample strains',len(set(norm(bs_strain(r)) for r in rows)),'sets equal',set(norm(r['sample_name']) for r in rows)==set(norm(bs_strain(r)) for r in rows))
for o in out:
    if o[7]=='N' or o[8]=='N': print(o)
