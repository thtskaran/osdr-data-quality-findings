import glob,csv,collections,os
out=[]
for f in glob.glob('data/OSD-*/*ISA*/s_*.txt'):
    osd=f.split('/')[-3]
    try: rows=list(csv.reader(open(f,encoding='utf-8',errors='ignore'),delimiter='\t'))
    except: continue
    h=rows[0]
    def col(n):
        return [i for i,c in enumerate(h) if c==n]
    si=col('Characteristics[Strain]'); mi=col('Characteristics[Material Type]'); oi=col('Characteristics[Organism]')
    if not si or not mi or not oi: continue
    c=collections.Counter((r[oi[0]],r[si[0]],r[mi[0]]) for r in rows[1:] if len(r)>mi[0])
    for (o,s,m),n in c.items():
        if o=='Mus musculus' and any(k in m.lower() for k in ['soleus','quadriceps','gastrocnemius','muscle','tibialis','edl','extensor']):
            has=glob.glob(f'data/{osd}/*Normalized_Counts_GLbulkRNAseq.csv')
            out.append((osd,s,m,n,bool(has)))
for o in sorted(out,key=lambda x:int(x[0].split('-')[1])): print(o)
