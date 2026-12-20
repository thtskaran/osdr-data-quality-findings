# Pre-registered (before running): OSD-3 developmental stage from expression, with a marker set different from the earlier check.
# Adult-female markers: Cp36 Cp38 Cp19 Cp18 Cp16 Cp15 Vm26Aa Vm26Ab Vm34Ca (chorion and vitelline-membrane genes of the ovary).
# Larval markers: Sgs3 Sgs4 Sgs5 Sgs7 Sgs8 (salivary glue genes).  Yolk-protein genes and larval serum proteins are NOT used (they were used before).
# Score = mean log2 of adult markers minus mean log2 of larval markers, per column of NASA's normalised probeset table (GLmicroarray).
# Call adult if score > 0 (midpoint chosen in advance; no threshold tuning). Compare with the stage in the column name.
import csv, statistics as st
f='data/OSD-3/GLDS-3_array_normalized_expression_probeset_GLmicroarray.csv'
A={'Cp36','Cp38','Cp19','Cp18','Cp16','Cp15','Vm26Aa','Vm26Ab','Vm34Ca'}; L={'Sgs3','Sgs4','Sgs5','Sgs7','Sgs8'}
rows={}
with open(f,newline='') as fh:
    r=csv.reader(fh); h=next(r); iS=h.index('SYMBOL'); cols=h[9:]
    for row in r:
        s=row[iS]
        if s in A or s in L:
            rows.setdefault(s,[]).append([float(x) for x in row[9:]])
print('found adult markers',sorted(k for k in rows if k in A),'larval',sorted(k for k in rows if k in L))
def gene(s): # mean over probesets
    v=rows[s]; return [st.mean(x[i] for x in v) for i in range(len(cols))]
ad=[gene(s) for s in rows if s in A]; la=[gene(s) for s in rows if s in L]
for i,c in enumerate(cols):
    sa=st.mean(g[i] for g in ad); sl=st.mean(g[i] for g in la) if la else float('nan')
    score=sa-sl
    lab='Adult' if '_Adult_' in c else 'Larva'
    call='Adult' if score>0 else 'Larva'
    print('%-62s adult %.2f larval %.2f score %.2f call %s label %s %s'%(c[-40:],sa,sl,score,call,lab,'' if call==lab else 'DIFFERS'))
