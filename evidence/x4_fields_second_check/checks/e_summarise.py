import csv,collections
r=list(csv.reader(open('<project>/research_notes/NASA record verification/x4_fields_second_check/checks/e_counts.tsv'),delimiter='\t'))
L=[340,203,230,218,88,89,188,146,196,234,161,180,160,82,119,116,959]
def s(c,ex): return sum(int(c[5+e]) for e in ex)   # ex 1-based -> c[6+e-1]
rows=[]
for x in r[1:]:
    if int(x[4])<1000: continue
    c=x[6:]; c=[int(v) for v in c]
    D=sum(c[e-1] for e in range(5,13)); Dl=sum(L[e-1] for e in range(5,13))
    F=sum(c[e-1] for e in list(range(1,5))+list(range(13,17))); Fl=sum(L[e-1] for e in list(range(1,5))+list(range(13,17)))
    ratio=(D/Dl)/((F+0.5)/Fl) if F+D>0 else float('nan')
    rows.append((x[0],x[1][:24],x[2],x[3],int(x[4]),D,F,round(ratio,3) if F+D else None))
    print(x[0],x[1][:24].ljust(24),x[2][:12].ljust(12),x[3].ljust(6),'reads',x[4].rjust(7),'exons5-12:',D,'flank(1-4,13-16):',F,'density ratio',round(ratio,3) if F+D else 'NA')
g=collections.defaultdict(lambda:[0,0,0])
for o,s_,grp,t,n,D,F,rt in rows:
    k=(grp,t); g[k][0]+=D; g[k][1]+=F; g[k][2]+=1
print('--- pooled by group')
Dl=sum(L[e-1] for e in range(5,13)); Fl=sum(L[e-1] for e in list(range(1,5))+list(range(13,17)))
for k,(D,F,n) in sorted(g.items()): print(k,'n=',n,'exons5-12:',D,'flank:',F,'density ratio',round((D/Dl)/((F+0.5)/Fl),3))
