import runpy, sys, os, io, contextlib
R='research_notes/NASA record verification/v6_identifiers/'
jobs=[('checks/a6_osd665_corrected.py',[]),('checks/e1_missing_samples.py',[]),('checks/c4_nnt_gene_level.py',[]),('checks/b3_scan.py',[R+'identifier_conflicts_raw.csv'])]
for j,args in jobs:
    out=R+j.replace('.py','.out')
    sys.argv=[R+j]+args
    buf=io.StringIO()
    try:
        with contextlib.redirect_stdout(buf): runpy.run_path(R+j,run_name='__main__')
    except Exception as e:
        buf.write('\nERROR %r\n'%e)
    open(out,'w').write(buf.getvalue()); print('finished',j,flush=True)
