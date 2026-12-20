# OSD-276: Bray-Curtis distinctness. Prediction fixed before running (from the paper text): in Bray-Curtis NMDS (Fig 2A) the starboard crew vent
# is the one sample distinct from all others. Archive assignment: SP8 = starboard crew vent; NASA assignment: SP7 = starboard crew vent.
# Statistic: mean Bray-Curtis dissimilarity (relative abundances) of the sample to the other 14. Whichever of SP7/SP8 is larger is called the starboard vent.
import csv
rows=list(csv.reader(open('data/OSD-276/GLDS-276_GAmplicon_counts.tsv'),delimiter='\t'))
h=rows[0][1:]
M={s:[] for s in h}
for r in rows[1:]:
    for s,v in zip(h,r[1:]): M[s].append(float(v))
rel={s:[x/sum(v) for x in v] for s,v in M.items()}
def bc(a,b): return sum(abs(x-y) for x,y in zip(a,b))/2
mean={}
for s in h:
    d=[bc(rel[s],rel[t]) for t in h if t!=s]
    mean[s]=sum(d)/len(d)
for s in sorted(h,key=lambda x:int(x[2:])): print(s,'mean BC to others %.3f'%mean[s])
print('SP7 %.3f SP8 %.3f -> more distinct: %s'%(mean['SP7'],mean['SP8'],'SP7 (supports NASA)' if mean['SP7']>mean['SP8'] else 'SP8 (supports archive)'))
print('rank of SP7, SP8 among 15 (1=most distinct):',sorted(mean,key=lambda s:-mean[s]).index('SP7')+1,sorted(mean,key=lambda s:-mean[s]).index('SP8')+1)
