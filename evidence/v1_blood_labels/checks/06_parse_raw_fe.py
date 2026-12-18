"""Parse Agilent Feature Extraction text files (raw array files from the original GEO deposit).
usage: 06_parse_raw_fe.py <input_dir> <out_prefix>
Writes <out_prefix>_signal.parquet-like npz (probe x array gProcessedSignal), <out_prefix>_probes.tsv, <out_prefix>_arrays.tsv
"""
import sys, gzip, os, glob, re
import numpy as np, pandas as pd
indir, outp = sys.argv[1], sys.argv[2]
files = sorted(glob.glob(os.path.join(indir,'*.txt.gz')))
meta=[]; sigs={}; flags={}; probes=None
for f in files:
    gsm=os.path.basename(f).split('.')[0]
    with gzip.open(f,'rt',errors='replace') as fh:
        lines=fh.read().split('\n')
    # FEPARAMS block
    ihs=[i for i,l in enumerate(lines) if l.startswith('FEPARAMS')]
    if ihs:
        ih=ihs[0]; hdr=lines[ih].split('\t'); dat=lines[ih+1].split('\t'); fe=dict(zip(hdr,dat))
    else:
        fe={}   # file contains FEATURES block only (no FEPARAMS/STATS): barcode and scan date not available
    iF=[i for i,l in enumerate(lines) if l.startswith('FEATURES')][0]
    cols=lines[iF].split('\t')
    rows=[l.split('\t') for l in lines[iF+1:] if l.startswith('DATA')]
    df=pd.DataFrame(rows,columns=cols)
    for c in ['gProcessedSignal','gIsWellAboveBG','gIsSaturated','ControlType','gMedianSignal','gBGMedianSignal']:
        df[c]=pd.to_numeric(df[c])
    pr=df[['FeatureNum','Row','Col','ProbeUID','ControlType','ProbeName','GeneName','SystematicName','Description']]
    if probes is None: probes=pr.copy()
    else:
        assert (probes.ProbeName.values==pr.ProbeName.values).all(), 'probe order differs '+f
    sigs[gsm]=df.gProcessedSignal.values
    flags[gsm]=df.gIsWellAboveBG.values
    # STATS: median raw / bg
    meta.append(dict(file=os.path.basename(f),gsm=gsm,barcode=fe.get('FeatureExtractor_Barcode'),scan_date=fe.get('Scan_Date'),
        extraction_time=fe.get('FeatureExtractor_ExtractionTime'),scanner=fe.get('Scan_ScannerName'),protocol=fe.get('Protocol_Name'),
        grid=fe.get('Grid_Name'),scan_file=fe.get('FeatureExtractor_ScanFileName'),array_name=fe.get('FeatureExtractor_ArrayName'),
        n_features=len(df),median_signal=float(np.median(df.gProcessedSignal[df.ControlType==0])),
        pct_above_bg=float(100*(df.gIsWellAboveBG[df.ControlType==0]==1).mean())))
    print(gsm,fe.get('FeatureExtractor_Barcode'),fe.get('Scan_Date'),fe.get('FeatureExtractor_ExtractionTime'),len(df),flush=True)
S=pd.DataFrame(sigs); S.insert(0,'ProbeName',probes.ProbeName.values)
np.savez_compressed(outp+'_signal.npz',signal=np.array([sigs[g] for g in sigs],dtype=np.float32).T,gsm=np.array(list(sigs)),wab=np.array([flags[g] for g in flags],dtype=np.int8).T)
probes.to_csv(outp+'_probes.tsv',sep='\t',index=False)
pd.DataFrame(meta).to_csv(outp+'_arrays.tsv',sep='\t',index=False)
print('done',len(files))
