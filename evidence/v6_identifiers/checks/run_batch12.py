import runpy, sys, io, contextlib
R='research_notes/NASA record verification/v6_identifiers/'
for j in ['checks/c3d_nnt_kmer_kidney.py','checks/h2_nnt_kidney_stats.py']:
    buf=io.StringIO()
    try:
        with contextlib.redirect_stdout(buf): runpy.run_path(R+j,run_name='__main__')
    except Exception as e: buf.write('\nERROR %r\n'%e)
    open(R+j.replace('.py','.out'),'w').write(buf.getvalue()); print('finished',j,flush=True)
