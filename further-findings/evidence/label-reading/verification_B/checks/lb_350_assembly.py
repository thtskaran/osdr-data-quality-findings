# OSD-350: compare NASA's assay table (assembly accession, derived file, genus) and sample table (SAMN, organism, strain name)
# with NCBI's own assembly records (organism, strain, BioSample) downloaded 19 Dec 2026 (datasets API, file ncbi_assembly_350.json).
import csv,glob,json,re
R=''
rep={x['accession']:x for x in json.load(open(R+'downloads/ncbi_assembly_350.json'))['reports']}
a=list(csv.reader(open(glob.glob(R+'data/OSD-350/*ISA*/a_*.txt')[0]),delimiter='\t')); h=a[0]
s=list(csv.reader(open(glob.glob(R+'data/OSD-350/*ISA*/s_*.txt')[0]),delimiter='\t')); sh=s[0]
sn=sh.index('Sample Name'); org=sh.index('Characteristics[Organism]')
samn={}; 
for r in s[1:]:
    for c in r:
        if re.match(r'SAMN\d+$',c): samn[r[sn]]=c
gi=h.index('Parameter Value[NCBI Assembly Accession]'); ge=h.index('Parameter Value[Genus]'); di=h.index('Derived Data File'); ri=h.index('Raw Data File')
norm=lambda x: re.sub(r'[_\s]','-',x.strip()).upper()
orgn={r[sn]:r[org] for r in s[1:]}
out=[];c_assay_strain=c_der_strain=c_bs=c_sp=c_genus=c_dergca=0
for r in a[1:]:
    name=r[0]; g=r[gi]; dg=re.search(r'(GCA_\d+\.\d)',r[di]).group(1)
    x=rep[g]; xs=x['organism']['infraspecific_names'].get('strain',''); sp=x['organism']['organism_name']; bsm=x['assembly_info']['biosample']['accession']
    dx=rep[dg]; dxs=dx['organism']['infraspecific_names'].get('strain','')
    c_assay_strain+= norm(xs)==norm(name); c_der_strain+= norm(dxs)==norm(name); c_bs+= bsm==samn[name]; c_sp+= sp==orgn[name]
    c_genus+= sp.split()[0]==r[ge]; c_dergca+= (g==dg)
    out.append([name,orgn[name],samn[name],g,xs,sp,bsm,r[ge],dg,dxs,dx['organism']['organism_name']])
n=len(out)
print('rows',n)
print('assembly accession in assay table: NCBI strain equals NASA sample name:',c_assay_strain,'of',n)
print('derived-file assembly accession: NCBI strain equals NASA sample name:',c_der_strain,'of',n)
print('assembly accession == derived-file accession within NASA assay row:',c_dergca,'of',n)
print('assembly BioSample equals sample-table SAMN:',c_bs,'of',n)
print('assembly species equals NASA organism:',c_sp,'of',n)
print('assay-table Genus equals genus of its own assembly record:',c_genus,'of',n)
w=csv.writer(open(R+'label-reading/verification_B/checks/lb_350_assembly.csv','w'))
w.writerow(['nasa_sample','nasa_organism','nasa_SAMN','assay_GCA','NCBI_strain_of_assay_GCA','NCBI_species_of_assay_GCA','NCBI_biosample_of_assay_GCA','assay_genus','derived_file_GCA','NCBI_strain_of_derived_GCA','NCBI_species_of_derived_GCA']); w.writerows(out)
