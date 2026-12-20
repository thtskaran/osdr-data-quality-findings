import pandas as pd,glob,os,csv
D='data/OSD-936/'
for f in sorted(glob.glob(D+'*Ground*GLbulkRNAseq*.csv')+glob.glob(D+'*rna_seq_*_Ground*')+glob.glob(D+'*bulkRNASeq_v2_runsheet_Ground.csv')):
    f=os.path.abspath(f)
    try:
        h=pd.read_csv(f,nrows=0).columns.tolist() if 'SampleTable' not in f and 'qc_metrics' not in f else None
    except Exception as e: h=None
    df=pd.read_csv(f)
    cols=list(df.columns)
    first=df.iloc[:,0].astype(str).tolist()
    has=[('1g_2' in cols) or ('1g_2' in first), ('1g_1' in cols) or ('1g_1' in first)]
    print(os.path.basename(f),df.shape,'has 1g_2 / 1g_1:',has)
