# Does any ISA file (investigation, study, assay) or dossier description of the 13 studies mention another OSD/GLDS/GSE accession?
import glob, re, json
own={193:['GSE95582'],218:['GSE95373'],219:['GSE95373'],281:['GSE95620'],55:['E-GEOD-57400'],128:['GSE20120'],56:['E-GEOD-57408'],129:['GSE20173'],147:['GSE81442'],205:['GSE95388'],14:['E-GEOD-16970'],15:['E-GEOD-22684'],313:[],314:[]}
for s,o in own.items():
    txt=''
    for f in glob.glob(f'data/OSD-{s}/*ISA*/i_*.txt'): txt+=open(f,encoding='utf-8',errors='replace').read()
    d=json.load(open(f'catalogue/dossiers/OSD-{s}.json')); txt+=' '+str(d.get('description',''))
    toks=set(re.findall(r'\b(?:OSD|GLDS)-\d+\b|\bGSE\d+\b|\bE-[A-Z]+-\d+\b|\bPRJNA\d+\b',txt))
    toks-=set(o)|{f'OSD-{s}',f'GLDS-{s}'}
    print(s,'other accessions mentioned in investigation file / description:',sorted(toks) or 'none')
