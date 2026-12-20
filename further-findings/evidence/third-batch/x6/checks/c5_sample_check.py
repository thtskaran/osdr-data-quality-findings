import hashlib,os,json,csv,glob
import pandas as pd
R='downloads/'
api={}
for s in [245,511,720,759]:
    d=json.load(open(f'downloads/files{s}.json')); k=list(d['studies'].keys())[0]
    for f in d['studies'][k]['study_files']: api[f['file_name']]=f['file_size']
lst={}
for s,g in [(245,'GLDS-245'),(511,'GLDS-511'),(720,'GLDS-699'),(759,'GLDS-665')]:
    for l in open(R+f'{g}_rna_seq_processed_md5sum_GLbulkRNAseq.tsv').read().splitlines()[1:]:
        n,m=l.split('\t'); lst[f'{g}_rna_seq_{n}']=m.strip()
rows=[]
for p in sorted(glob.glob(R+'samp/GLDS*')):
    n=os.path.basename(p); h=hashlib.md5(open(p,'rb').read()).hexdigest()
    rows.append((n,os.path.getsize(p),api.get(n),lst.get(n),h,'complete' if os.path.getsize(p)==api.get(n) else 'INCOMPLETE'))
df=pd.DataFrame(rows,columns=['file','bytes_downloaded','bytes_per_NASA_file_list','NASA_list_md5','md5_of_download','state'])
df['match']=df.NASA_list_md5==df.md5_of_download
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',90)
print(df[['file','state','match']].to_string())
print('complete files:',(df.state=='complete').sum(),'of',len(df),'; of complete, md5 match list:',df[df.state=='complete'].match.sum())
df.to_csv('third-batch/x6/checks/c5_sampled_per_sample_files.csv',index=False)
