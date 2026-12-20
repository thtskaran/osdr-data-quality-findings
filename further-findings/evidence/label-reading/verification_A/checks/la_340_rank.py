# OSD-340: is NASA's sample-to-run pairing a rank pairing inside each group (sorted animal numbers against sorted run numbers)?
# And does the archive's (ENA) run-to-animal mapping break that pattern? Groups = (genotype, radiation, dose) from NASA's factors.
import csv,re,collections
r=list(csv.DictReader(open('label-reading/tables/OSD-340.csv')))
g=collections.defaultdict(list)
for x in r:
    srr=x['nasa_archive_accessions'].split()[0]
    nasa_id=int(re.match(r'(\d+)',x['sample_name']).group(1)); ena_id=int(re.match(r'(\d+)',x['biosample_sample_name']).group(1))
    grp=(x['Factor Value[Genotype]'],x['Factor Value[Ionizing Radiation]'],x['Factor Value[Absorbed Radiation Dose]'])
    g[grp].append((nasa_id,int(srr[3:]),ena_id,srr,x['Characteristics[Sex]'].lower(),[t for t in x['biosample_attributes'].split(' | ') if t.startswith('sex')][0][5:]))
tot=0;rank_ok=0;arch_ok=0;diff_group=0
for k,v in sorted(g.items()):
    by_name=sorted(v); by_srr=sorted(v,key=lambda t:t[1])
    # NASA pairing: name -> srr. Rank pairing: i-th smallest name with i-th smallest srr
    rk={n[0]:s[1] for n,s in zip(by_name,by_srr)}
    ok=sum(1 for t in v if rk[t[0]]==t[1]); tot+=len(v); rank_ok+=ok
    # archive pairing: ena animal id for each srr; is the set of animals in the group the same as NASA's set?
    same_set=sorted(t[0] for t in v)==sorted(t[2] for t in v)
    arch_rank=sum(1 for t in v if rk.get(t[2])==t[1])
    arch_ok+=arch_rank
    print(k,'n',len(v),'NASA pairing = rank pairing:',ok,'of',len(v),'| ENA pairing = rank pairing:',arch_rank,'| same animals in group by both:',same_set)
print('TOTAL rows',tot,'NASA = rank pairing',rank_ok,'ENA = rank pairing',arch_ok)
shift=[t for v in g.values() for t in v if t[0]!=t[2]]
print('rows where ENA animal differs from NASA animal:',len(shift),' of which sex differs:',sum(1 for t in shift if t[4]!=t[5]))
