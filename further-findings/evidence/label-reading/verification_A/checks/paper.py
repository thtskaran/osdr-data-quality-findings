# usage: paper.py PMID kw1 kw2 ...  -> prints context around keywords from open PMC full text (cached in external/.../papers)
import sys,re,json,os,urllib.request,time
R='downloads/'
H={'User-Agent':'research-client/1.0'}
def get(u): 
    time.sleep(0.4); return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=60).read().decode('utf8','ignore')
pm=sys.argv[1]; kws=sys.argv[2:]
f=R+'pmid'+pm+'.txt'
if not os.path.exists(f):
    j=json.loads(get(f'https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:{pm}&format=json&resultType=core'))['resultList']['result'][0]
    pmc=j.get('pmcid'); txt=j.get('title','')+'\n'+j.get('abstractText','')+'\n'
    print('PMCID',pmc,'OA',j.get('isOpenAccess'),'title',j.get('title'))
    if pmc and j.get('isOpenAccess')=='Y':
        try:
            h=get(f'https://pmc.ncbi.nlm.nih.gov/articles/{pmc}/')
            h=re.sub(r'<script.*?</script>|<style.*?</style>','',h,flags=re.S); h=re.sub(r'<[^>]+>',' ',h); txt+=re.sub(r'\s+',' ',h)
        except Exception as e: print('fetch err',e)
    open(f,'w').write(txt)
t=open(f).read(); print('chars',len(t))
for k in kws:
    for m in list(re.finditer(k,t,re.I))[:4]:
        print(f'[{k}]',t[max(0,m.start()-250):m.start()+350].replace('\n',' ')); print()
