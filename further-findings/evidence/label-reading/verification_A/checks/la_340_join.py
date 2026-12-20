# Join X:A ratios with NASA's sex (for the animal NASA attaches the run to) and the archive's sex (ENA/BioSample animal of the run).
import csv,math
R='downloads/'
T='label-reading/tables/OSD-340.csv'
rat={r['run']:r for r in csv.DictReader(open(R+'osd340/xa_counts.tsv'),delimiter='\t')}
rows=[]
for x in csv.DictReader(open(T)):
    srr=x['nasa_archive_accessions'].split()[0]
    if srr not in rat: continue
    sa=x['Characteristics[Sex]'].lower(); sb=[t for t in x['biosample_attributes'].split(' | ') if t.startswith('sex')][0][5:]
    same=x['sample_name']==x['biosample_sample_name']
    r=rat[srr]; rows.append((srr,x['sample_name'][:26],x['biosample_sample_name'][:26],sa,sb,same,int(r['A_reads']),float(r['ratio_X_over_A'])))
ctrl=[r for r in rows if r[5]]
print('CONTROLS (NASA animal = archive animal):')
for r in sorted(ctrl,key=lambda r:r[7]): print('  ',r[0],r[2],'sex',r[4],'A_reads',r[6],'ratio',r[7])
m=[r[7] for r in ctrl if r[4]=='male' and r[6]>=300]; f=[r[7] for r in ctrl if r[4]=='female' and r[6]>=300]
print('control males',len(m),'range',min(m) if m else None,max(m) if m else None,'| control females',len(f),f)
print()
cal=[r for r in rows if r[3]==r[4] and r[6]>=300]
cm=sorted(r[7] for r in cal if r[3]=='male'); cf=sorted(r[7] for r in cal if r[3]=='female')
print('CALIBRATION (NASA sex = archive sex, A_reads>=300): males n',len(cm),'ratio range %.3f-%.3f'%(cm[0],cm[-1]),'| females n',len(cf),'range %.3f-%.3f'%(cf[0],cf[-1]))
thr=(cm[-1]+cf[0])/2
print('threshold (midpoint of the gap between the highest calibration male and lowest calibration female): %.3f'%thr)
print('TEST rows (NASA sex differs from archive sex):')
n_arch=n_nasa=n_unc=0
for r in sorted(rows,key=lambda r:r[7]):
    if r[3]!=r[4]:
        call='female' if r[7]>thr else 'male'
        if r[6]<300: verdict='too few reads'; n_unc+=1
        elif call==r[4]: verdict='supports ARCHIVE (animal %s, sex %s)'%(r[2],r[4]); n_arch+=1
        elif call==r[3]: verdict='supports NASA (animal %s, sex %s)'%(r[1],r[3]); n_nasa+=1
        print('  ',r[0],'NASA',r[1],r[3],'| archive',r[2],r[4],'| A_reads',r[6],'ratio',r[7],'-> call',call,'|',verdict)
print('summary: supports archive',n_arch,'supports NASA',n_nasa,'too few reads',n_unc)
