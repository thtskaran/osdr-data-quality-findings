# Test fixed before running: richness (ASVs with count>0, rarefied-free) per sample vs paper Table 1 OTU counts.
# Paper site order SP1..SP15 = table order. Prediction under NASA labels vs archive labels for SP7/SP8.
import csv
paper=[1744,1320,2457,2820,1995,2129,1456,4294,1036,1757,1349,1429,1678,2904,2380]  # table order, rows 1..15 (see PMC5827671 Table 1)
# NB: table row1 forward lab mic 1744 ... right foothold 2129; aft lab vent 1456; stbd crew vent 4294 ; stbd nomex 1036; port crew 1757; port nomex 1349; node2 1429; keyboard 1678; handrail 2904; fwd vent 2380
rows=list(csv.reader(open('data/OSD-276/GLDS-276_GAmplicon_counts.tsv'),delimiter='\t'))
h=rows[0][1:]
rich={s:0 for s in h}; tot={s:0 for s in h}
for r in rows[1:]:
    for s,v in zip(h,r[1:]):
        v=int(v)
        if v>0: rich[s]+=1
        tot[s]+=v
for i in range(1,16):
    s='SP%d'%i; print(s,rich[s],tot[s],paper[i-1])
import statistics as st
def corr(a,b):
    ma,mb=st.mean(a),st.mean(b); 
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/ (sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))**.5
r=[rich['SP%d'%i] for i in range(1,16)]
print('corr rich vs paper OTUs, NASA labels (SP7=stbd? NASA SP7=STBD crew -> paper position 8):')
# archive assignment: SP7=aft lab vent(paper pos7), SP8=stbd(pos8): identity
print(' archive/paper-order identity r=',corr(r,paper))
sw=r[:]; sw[6],sw[7]=sw[7],sw[6]
print(' NASA (SP7,SP8 exchanged) r=',corr(sw,paper))
