import runpy, sys, traceback, time
D = 'how-it-was-tested/read-level-comparison/checks/'
stages = [('rna_rows.py', '720'), ('srr_rows.py', '86'), ('srr_rows.py', '391'), ('species.py', '391'), ('rna_rows.py', '825'), ('rna_rows.py', '871'),
          ('srr_rows.py', '350'), ('species.py', '350'), ('srr_rows.py', '340')]
for s, a in stages:
    t = time.time()
    print('=== START', s, a, flush=True)
    try:
        sys.argv = [D + s, a]
        runpy.run_path(D + s, run_name='__main__')
        print('=== DONE', s, a, round(time.time() - t), 's', flush=True)
    except BaseException:
        traceback.print_exc(); print('=== FAILED', s, a, flush=True)
        sys.stdout.flush()
