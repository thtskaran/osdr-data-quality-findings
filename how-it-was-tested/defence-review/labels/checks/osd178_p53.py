# Test for OSD-178 / GSM526647. Everything below is fixed BEFORE running.
# Marker set (independent of the earlier pass: chosen from the p53 target literature, includes genes not in the earlier list):
#   CDKN1A MDM2 GADD45A DDB2 ZMAT3 SESN1 BBC3 TNFRSF10B FDXR XPC POLH PHLDA3 RRM2B TP53INP1 PCNA(no) -> PCNA removed (not p53 induced). 14 genes.
# Score of a sample = mean over markers of (probe-collapsed log2 expr - mean of same-time controls). Probes for a gene averaged.
# Group truth for calibration = NASA groups for all samples except GSM526647 (labels not in dispute).
# Calibration: at each time in {2,4,6} (and also 1,24, reported separately) midpoint threshold between direct and bystander means,
#   leave-one-out; error rate = fraction of undisputed direct/bystander samples misclassified.
# Decision rule for GSM526647: closer (in score) to direct mean or bystander mean at 4 h (computed WITHOUT it).
import csv,re,statistics as st
f='data/OSD-178/GLDS-178_array_normalized_expression_GLmicroarray.csv'
S='data/OSD-178/GLDS-178_array_SampleTable_GLmicroarray.csv'
grp={}
for r in csv.reader(open(S)):
    if r[0].startswith('GSM'): grp[r[0]]=r[1]
M=set("CDKN1A MDM2 GADD45A DDB2 ZMAT3 SESN1 BBC3 TNFRSF10B FDXR XPC POLH PHLDA3 RRM2B TP53INP1".split())
rows=list(csv.reader(open(f)))
h=rows[0]; si=h.index('SYMBOL'); samp=[i for i,c in enumerate(h) if c.startswith('GSM')]
expr={}
for r in rows[1:]:
    if r[si] in M:
        for i in samp:
            expr.setdefault(r[si],{}).setdefault(h[i],[]).append(float(r[i]))
print("markers found:",sorted(expr))
g={m:{s:sum(v)/len(v) for s,v in d.items()} for m,d in expr.items()}
def parse(lbl):
    t=re.search(r'& ([\d.]+) hour',lbl); t=float(t.group(1)) if t else None
    k='direct' if 'directly' in lbl else 'bys' if 'bystander' in lbl else 'ctl' if 'sham' in lbl or 'control' in lbl else '?'
    return t,k
info={s:parse(l) for s,l in grp.items()}
score={}
for s,(t,k) in info.items():
    vals=[]
    for m in g:
        ctl=[g[m][c] for c,(tt,kk) in info.items() if tt==t and kk=='ctl' and c in g[m]]
        vals.append(g[m][s]-sum(ctl)/len(ctl))
    score[s]=sum(vals)/len(vals)
dis='GSM526647'
for t in (0.5,1,2,4,6,24):
    D=[score[s] for s,(tt,k) in info.items() if tt==t and k=='direct' and s!=dis]
    B=[score[s] for s,(tt,k) in info.items() if tt==t and k=='bys' and s!=dis]
    print('t=%s direct n=%d mean %.3f  bystander n=%d mean %.3f'%(t,len(D),st.mean(D),len(B),st.mean(B)), 'direct',[round(x,2) for x in D],'bys',[round(x,2) for x in B])
# LOO accuracy over times 1,2,4,6,24 (undisputed)
tot=0;ok=0
for t in (0.5,1,2,4,6,24):
    items=[(s,k) for s,(tt,k) in info.items() if tt==t and k in('direct','bys') and s!=dis]
    for s,k in items:
        D=[score[x] for x,kk in items if kk=='direct' and x!=s]; B=[score[x] for x,kk in items if kk=='bys' and x!=s]
        call='direct' if abs(score[s]-st.mean(D))<abs(score[s]-st.mean(B)) else 'bys'
        tot+=1; ok+= call==k
print('LOO accuracy undisputed, all times: %d/%d'%(ok,tot))
for t in (2,4,6):
    items=[(s,k) for s,(tt,k) in info.items() if tt==t and k in('direct','bys') and s!=dis]
    o=0
    for s,k in items:
        D=[score[x] for x,kk in items if kk=='direct' and x!=s]; B=[score[x] for x,kk in items if kk=='bys' and x!=s]
        o+= ('direct' if abs(score[s]-st.mean(D))<abs(score[s]-st.mean(B)) else 'bys')==k
    print(' t=%d LOO %d/%d'%(t,o,len(items)))
D=[score[s] for s,(tt,k) in info.items() if tt==4 and k=='direct' and s!=dis]
B=[score[s] for s,(tt,k) in info.items() if tt==4 and k=='bys' and s!=dis]
print('GSM526647 score %.3f ; 4h direct mean %.3f ; 4h bystander mean %.3f'%(score[dis],st.mean(D),st.mean(B)))
print('called', 'direct' if abs(score[dis]-st.mean(D))<abs(score[dis]-st.mean(B)) else 'bystander')
print('all 4h scores', {s:round(score[s],2) for s,(t,k) in info.items() if t==4})
