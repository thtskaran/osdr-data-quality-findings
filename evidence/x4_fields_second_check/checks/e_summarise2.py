import csv,collections
L=[340,203,230,218,88,89,188,146,196,234,161,180,160,82,119,116,959]
def load(f):
    return [x for x in list(csv.reader(open('<project>/research_notes/NASA record verification/x4_fields_second_check/checks/'+f),delimiter='\t'))[1:] if int(x[4])>1000]
A=load('e_counts2.tsv')
def dens(c,ex):
    return sum(c[e-1] for e in ex), sum(L[e-1] for e in ex)
rows=[]
for x in A:
    c=[int(v) for v in x[6:]]
    d,dl=dens(c,range(7,12)); f,fl=dens(c,list(range(1,5))+[12,13,14,15,16])
    rows.append((x[2],x[1],int(x[4]),d,f,(d/dl)/((f+0.5)/fl)))
    print(x[2].ljust(26),x[1],str(x[4]).rjust(7),'exons7-11:',d,'flank:',f,'ratio',round((d/dl)/((f+0.5)/fl),2))
g=collections.defaultdict(lambda:[0,0,0])
for grp,_,n,d,f,_r in rows: g[grp][0]+=d; g[grp][1]+=f; g[grp][2]+=1
print('--- pooled 457 liver by group (exons 7-11 vs flank)')
dl=sum(L[e-1] for e in range(7,12)); fl=sum(L[e-1] for e in list(range(1,5))+[12,13,14,15,16])
for k,(d,f,n) in g.items(): print(k,'n=',n,d,f,round((d/dl)/((f+0.5)/fl),2))
# controls, same metric
C=[x for x in csv.reader(open('<project>/research_notes/NASA record verification/x4_fields_second_check/checks/e_counts.tsv'),delimiter='\t')][1:]
gc=collections.defaultdict(lambda:[0,0,0])
for x in C:
    if x[2].startswith('CTRL') and int(x[4])>1000:
        c=[int(v) for v in x[6:]]; d,_=dens(c,range(7,12)); f,_=dens(c,list(range(1,5))+[12,13,14,15,16])
        k=(x[2],x[3]); gc[k][0]+=d; gc[k][1]+=f; gc[k][2]+=1
print('--- controls pooled (exons 7-11 vs flank)')
for k,(d,f,n) in sorted(gc.items()): print(k,'n=',n,d,f,round((d/dl)/((f+0.5)/fl),2))
