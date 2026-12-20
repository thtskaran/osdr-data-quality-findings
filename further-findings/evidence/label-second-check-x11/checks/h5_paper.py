import re,csv
t=open('downloads/p350.txt').read()
tab={}
cur=None
lines=[l.strip() for l in t.split('\n') if l.strip()]
for i,l in enumerate(lines):
    if re.fullmatch(r'SRR\d+',l):
        # strain = nearest preceding line that looks like strain name: walk back to line matching strain pattern
        j=i-1
        while j>0 and not re.fullmatch(r'(I{1,2}F\d\*?[A-Z]{2}-[FB]\d|F3-\d[A-Z]\d-F)',lines[j]): j-=1
        tab[lines[j]]=l
print(len(tab),'strain->SRR from paper Table 1')
d='data/OSD-350/OSD-350_metadata_GLDS-350-ISA/'
a=list(csv.reader(open(d+'a_OSD-350_genome-sequencing_nucleotide-sequencing_Illumina.txt'),delimiter='\t')); ah=a[0]
nasa={row[0]:re.findall(r'SRR\d+',row[ah.index('Raw Data File')])[0] for row in a[1:]}
agree=[k for k in nasa if tab.get(k)==nasa[k]]
print('NASA assay run == paper run for',len(agree),'of',len(nasa),':',agree)
print('strains in NASA missing from paper table:',set(nasa)-set(tab))
bad=[(k,nasa[k],tab.get(k)) for k in nasa if tab.get(k)!=nasa[k]]
for b in sorted(bad): print(b)
print('NASA runs set == paper runs set:',set(nasa.values())==set(tab.values()))
