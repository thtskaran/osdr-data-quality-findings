# Compare the first reads (sequence+quality lines, ignoring the header line) of NASA-held raw R1 files between study pairs.
import gzip, io, sys, glob, os
d='external/verification/x3_samples_second_check/x218/'
def reads(f,n=10**9):
    out=[]
    raw=open(f,'rb').read()
    try:
        g=gzip.GzipFile(fileobj=io.BytesIO(raw)); data=g.read()
    except Exception as e:
        # truncated gzip: decompress what exists
        import zlib
        dobj=zlib.decompressobj(16+zlib.MAX_WBITS); data=dobj.decompress(raw)
    L=data.decode('ascii','replace').split('\n')
    nrec=len(L)//4
    return [(L[4*i],L[4*i+1],L[4*i+3]) for i in range(nrec-1)]
pairs=[('GLDS-193_rna_seq_GSM2516735','GLDS-218_rna_seq_SAMN06465201'),('GLDS-193_rna_seq_GSM2516751','GLDS-218_rna_seq_SAMN06465157'),
       ('GLDS-218_rna_seq_SAMN06465160','GLDS-281_rna_seq_SAMN06468829'),('GLDS-218_rna_seq_SAMN06465172','GLDS-281_rna_seq_SAMN06468836')]
for a,b in pairs:
    A=reads(d+a+'_R1_raw.fastq.gz.part'); B=reads(d+b+'_R1_raw.fastq.gz.part')
    n=min(len(A),len(B)); same_seq=sum(A[i][1]==B[i][1] for i in range(n)); same_q=sum(A[i][2]==B[i][2] for i in range(n)); same_h=sum(A[i][0]==B[i][0] for i in range(n))
    print(f'{a} vs {b}: reads compared {n}; identical sequence {same_seq}; identical quality {same_q}; identical header line {same_h}')
    print('   header A:',A[0][0][:80]); print('   header B:',B[0][0][:80])
