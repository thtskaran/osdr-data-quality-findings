"""Run several J2 check scripts in one Python process , each with its own output file.
python3 run_all.py j2_authors_match j3_within_organ j4_218_281"""
import contextlib
import os
import runpy
import sys
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
for name in sys.argv[1:]:
    with open(os.path.join(HERE, name + ".out"), "w") as fh, contextlib.redirect_stdout(fh), contextlib.redirect_stderr(fh):
        try:
            runpy.run_path(os.path.join(HERE, name + ".py"), run_name="__main__")
        except Exception:
            traceback.print_exc()
    print("done", name, flush=True)
