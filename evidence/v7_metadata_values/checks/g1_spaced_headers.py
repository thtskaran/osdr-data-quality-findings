import csv,glob,re,collections
sp=set(); rows=collections.Counter()
for f in glob.glob('<project>/data/OSD-*/OSD-*ISA*/s_*.txt'):
    osd=f.split('/')[-3]
    r=list(csv.reader(open(f,newline='',encoding='utf-8',errors='replace'),delimiter='\t'))
    if not r: continue
    for x in r[0]:
        if re.match(r'^(Characteristics|Factor Value|Comment|Parameter Value) \[',x): sp.add((osd,x))
print(len({o for o,_ in sp}),'studies with a space before [ in some header');
print(sorted({o for o,x in sp if x.startswith('Characteristics')},key=lambda s:int(s[4:])))
r=list(csv.DictReader(open('<project>/catalogue/samples.csv')))
print([ (x['sample'],x['group']) for x in r if x['study']=='OSD-161' and not x['organism'].strip()])
# organism blank rows per study in ISA 'Characteristics[Organism]' variants
