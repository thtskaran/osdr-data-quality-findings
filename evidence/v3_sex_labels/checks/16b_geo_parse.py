"""Step 16b (memory-lean): parse downloaded GEO series matrices, annotate probes with the GPL table (fetched from GEO text view),
compute marker percentile ranks like step 07, and extract sample metadata (title, characteristics incl. any sex/gender) per GSM."""
import os, re, gzip, io, glob, time, sys, urllib.request, pandas as pd, numpy as np
UA={'User-Agent':'research-client/1.0 (research@example.org)'}
GEO='external/verification/v3_sex_labels/geo'; os.makedirs(GEO+'/GPL',exist_ok=True)
MK={'mus':['Xist','Tsix','Ddx3y','Eif2s3y','Kdm5d','Uty','Zfy1','Zfy2','Usp9y','Uba1y','Sry'],
    'rat':['Xist','Ddx3y','Eif2s3y','Kdm5d','Uty','Zfy1','Sry'],
    'hom':['XIST','TSIX','RPS4Y1','RPS4Y2','DDX3Y','KDM5D','UTY','ZFY','EIF1AY','USP9Y','NLGN4Y','TXLNGY','TBL1Y','PRKY','SRY']}
def getgpl(g):
    p=f'{GEO}/GPL/{g}.txt'
    if os.path.exists(p): return p
    url=f'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={g}&targ=self&form=text&view=data'
    b=urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=600).read()
    open(p,'wb').write(b); time.sleep(1.5); return p
def load_ann(gp):
    # find line of table begin
    skip=0; found=False
    with open(gp,errors='ignore') as fh:
        for i,l in enumerate(fh):
            if l.startswith('!platform_table_begin'): skip=i+1; found=True; break
    hdr=pd.read_csv(gp,sep='\t',skiprows=skip,nrows=0,dtype=str).columns.tolist() if found else None
    if hdr is None: return None,None,None
    cand=None;kind=None
    for want in ('symbol','gene_symbol','genesymbol','gene_symbols','ilmn_gene','gene_name'):
        for c in hdr:
            if c.lower().replace(' ','_')==want: cand=c;kind='plain';break
        if cand: break
    if cand is None:
        for c in hdr:
            if c.lower() in ('gene_assignment','gene assignment'): cand=c;kind='assign';break
    if cand is None:
        for c in hdr:
            if 'symbol' in c.lower(): cand=c;kind='plain';break
    if cand is None: return hdr,None,None
    a=pd.concat(pd.read_csv(gp,sep='\t',skiprows=skip,usecols=[hdr[0],cand],dtype=str,on_bad_lines='skip',comment='!',chunksize=100000))
    a.columns=['id','sym']
    if kind=='assign': a['sym']=a.sym.astype(str).str.findall(r'// ([A-Za-z0-9\-\.]+) //').str[0]
    return hdr,a.drop_duplicates('id').set_index('id').sym,kind
out=[]; meta=[]; log=[]
only=sys.argv[1:]
for f in sorted(glob.glob(f'{GEO}/GSE*/*series_matrix.txt.gz')):
    gse=os.path.basename(os.path.dirname(f))
    if only and gse not in only: continue
    if gse in ('GSE108187','GSE155933') or os.path.getsize(f)>150e6: log.append((gse,f,'skipped (methylation 450k / too large)')); continue
    hdr={}; chars=[]; nskip=0; orgl=''
    with gzip.open(f,'rt',errors='ignore') as fh:
        for i,l in enumerate(fh):
            if l.startswith('!series_matrix_table_begin'): nskip=i+1; break
            if l.startswith('!Sample_'):
                k,*v=l.rstrip('\n').split('\t'); v=[x.strip('"') for x in v]
                if k=='!Sample_characteristics_ch1': chars.append(v)
                else:
                    hdr[k]=v
                    if k=='!Sample_organism_ch1' and not orgl: orgl=v[0].lower()
    gsms=hdr.get('!Sample_geo_accession',[]); titles=hdr.get('!Sample_title',[]); plat=hdr.get('!Sample_platform_id',[''])[0]
    ch=['; '.join(c[i] for c in chars if i<len(c)) for i in range(len(gsms))]
    for g,t,c in zip(gsms,titles,ch): meta.append((gse,os.path.basename(f),g,t,c,plat))
    if nskip==0: log.append((gse,f,'no table')); continue
    df=pd.read_csv(f,sep='\t',skiprows=nskip,index_col=0,comment='!',na_values=['null','NA',''],dtype=str)
    df.index=df.index.astype(str); df=df.apply(pd.to_numeric,errors='coerce').astype('float32')
    try: gp=getgpl(plat)
    except Exception as e: log.append((gse,f,'GPL fail '+plat+str(e)[:60])); continue
    h,s,kind=load_ann(gp)
    if s is None: log.append((gse,f,'no symbol col '+plat+str(h[:12] if h else h))); continue
    sym=df.index.map(lambda i:s.get(i,np.nan))
    sp='mus' if 'mus musculus' in orgl else ('rat' if 'rattus' in orgl else ('hom' if 'homo' in orgl else 'mus'))
    markers=[m.upper() for m in MK[sp]]; mapback={m.upper():m for m in MK[sp]}
    X=df.values; n=X.shape[0]
    sel=[i for i,sy in enumerate(sym) if isinstance(sy,str) and any(m in [x.strip().upper() for x in sy.replace('///','//').split('//')] for m in markers)]
    log.append((gse,os.path.basename(f),plat,sp,df.shape,len(sel)))
    if sel:
        srt=np.sort(np.where(np.isnan(X),-1e9,X),axis=0)
        med=np.nanmedian(X,axis=0)
        for i in sel:
            syms=[x.strip().upper() for x in sym[i].replace('///','//').split('//')]
            m=mapback[[x for x in syms if x in markers][0]]
            for j,smp in enumerate(df.columns):
                v=X[i,j]
                if np.isnan(v): continue
                out.append((gse,plat,smp,m,df.index[i],float(v),np.searchsorted(srt[:,j],v)/n,float(med[j]),n))
        del srt
    del df,X
r=pd.DataFrame(out,columns=['gse','gpl','gsm','symbol','probe','value','prank','arr_median','nprobes'])
tag='_'.join(only) if only else 'all'
r.to_csv(f'external/verification/v3_sex_labels/geo_marker_values_{tag}.csv',index=False)
pd.DataFrame(meta,columns=['gse','file','gsm','title','chars','gpl']).to_csv(f'external/verification/v3_sex_labels/geo_sample_meta_{tag}.csv',index=False)
for l in log: print(l)
