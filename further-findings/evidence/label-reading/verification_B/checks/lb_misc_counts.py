import csv,re,json,glob,collections
R=''
T=R+'label-reading/tables/'
# OSD-178: NASA comment says "0.5 hr" for how many rows whose time factor is not 0.5 hour
rows=list(csv.DictReader(open(T+'OSD-178.csv')))
n=0;m=0;bad=[]
for r in rows:
    c=r['nasa_comments']+' '+r['nasa_parameters']
    mm=re.search(r'Gene expression after ([\d.]+) hr',c)
    if mm:
        m+=1
        t=r['Factor Value[Time of Sample Collection After Treatment]']
        if float(mm.group(1))!=float(t.split()[0]): bad.append((r['sample_name'],t,mm.group(1)))
print('OSD-178 rows with a "Gene expression after X hr" comment:',m,'of',len(rows),'; of these X differs from the time factor in',len(bad))
print(collections.Counter((b[1],b[2]) for b in bad))
# OSD-350 correction table: for each NASA sample name, the BioSample (listed by NASA for some sample) whose strain equals the name
a=list(csv.DictReader(open(R+'label-reading/verification_B/checks/lb_350_assembly.csv')))
norm=lambda x: re.sub(r'[_\s]','-',x.strip()).upper()
by_strain={norm(r['NCBI_strain_of_assay_GCA']):r for r in a}
out=[];ok=0
for r in a:
    c=by_strain[norm(r['nasa_sample'])]
    same=(c['nasa_SAMN']==r['nasa_SAMN'])
    ok+=same
    out.append([r['nasa_sample'],r['nasa_organism'],r['nasa_SAMN'],c['nasa_SAMN'],c['assay_GCA'],c['NCBI_species_of_assay_GCA'],'unchanged' if same else 'CHANGE','species of the listed accession is %s, NASA organism for the name is %s'%(r['NCBI_species_of_assay_GCA'],r['nasa_organism']) if r['NCBI_species_of_assay_GCA']!=r['nasa_organism'] else ''])
w=csv.writer(open(R+'label-reading/verification_B/checks/lb_350_correction_table.csv','w'))
w.writerow(['nasa_sample_name','nasa_organism_for_name','SAMN_nasa_lists_today','SAMN_whose_NCBI_strain_equals_name','GCA_of_that_assembly','species_of_that_assembly','status','species_mismatch_today']); w.writerows(out)
print('OSD-350: names whose listed SAMN is the strain-matching one:',ok,'of',len(a),'; species changes',sum(1 for o in out if o[7]))
