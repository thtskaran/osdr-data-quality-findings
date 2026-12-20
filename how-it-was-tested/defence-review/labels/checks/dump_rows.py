import csv,glob,os,sys
base="downloads/"
out="how-it-was-tested/defence-review/labels/checks/live_rows/"
for n in "289 702 561 562 532 14 15 280 936 178 192 276 128 426 901 279 916 295 794 278 54 183".split():
    fs=glob.glob(base+n+"/isa/s_*.txt")
    for f in fs:
        rows=list(csv.reader(open(f,encoding='utf-8',errors='replace'),delimiter='\t'))
        h=rows[0]
        keep=[i for i,c in enumerate(h) if c in('Source Name','Sample Name') or c.startswith('Factor Value') or c.startswith('Characteristics[') or c.startswith('Parameter Value') or c.startswith('Comment[')]
        with open(out+"OSD-%s.tsv"%n,'w') as o:
            w=csv.writer(o,delimiter='\t')
            w.writerow([h[i] for i in keep])
            for r in rows[1:]: w.writerow([r[i] if i<len(r) else '' for i in keep])
        print(n,len(rows)-1,"rows",len(keep),"cols")
