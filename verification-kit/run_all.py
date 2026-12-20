"""Run the scripts of the kit one after another and print a summary table.

Usage:   python3 run_all.py                   every script
         python3 run_all.py 14 178            only the scripts for study OSD-14 and study OSD-178
         python3 run_all.py OSD-240           also accepted; 240 selects the script for OSD-240 and OSD-241
A study number selects exactly that study: "14" selects the OSD-14 script and not the OSD-147 script. A script that covers two
studies (for example OSD-240_241_...) is selected by either number.

Each script's printed output is written to outputs_rerun/<script name>.txt and the summary to outputs_rerun/_summary.csv.
The saved outputs in outputs/ are never touched by this program. Standard library only; needs internet access (see README.md).
The scripts wait between their requests; this program runs them one at a time.
Exit code: 0 if every selected script ended with FINDING REPRODUCED, 1 if any ended otherwise (not reproduced, failed or timed out).
"""
import csv, glob, os, re, subprocess, sys, time

here = os.path.dirname(os.path.abspath(__file__))
out_dir = os.path.join(here, "outputs_rerun")


def studies_of(script_name):
    """Study numbers named at the start of a script file name: OSD-240_241_animal... -> [240, 241]."""
    m = re.match(r"OSD-(\d+)((?:_\d+)*)_", script_name)
    if not m:
        return []
    return [int(m.group(1))] + [int(x) for x in m.group(2).split("_") if x]


def selected(paths, words):
    if not words:
        return paths
    nums, names = set(), set()
    for w in words:
        w = w.strip()
        m = re.fullmatch(r"(?:OSD-)?(\d+)", w)
        if m:
            nums.add(int(m.group(1)))
        else:
            names.add(w[:-3] if w.endswith(".py") else w)
    return [p for p in paths if os.path.basename(p)[:-3] in names or nums & set(studies_of(os.path.basename(p)))]


def last_line(text):
    lines = [l for l in text.splitlines() if l.strip()]
    return lines[-1].strip() if lines else "(no output)"


def result_of(text):
    last = last_line(text)
    if last == "FINDING REPRODUCED":
        return "reproduced"
    if last.startswith("FINDING NOT REPRODUCED"):
        return "NOT reproduced"
    return "ERROR: " + last[:80]


def merge_summary(rows):
    """Add or replace rows in outputs_rerun/_summary.csv (safe when two copies of this program run at once)."""
    path = os.path.join(out_dir, "_summary.csv")
    try:
        import fcntl
        lock = open(os.path.join(out_dir, ".lock"), "w")
        fcntl.flock(lock, fcntl.LOCK_EX)
    except ImportError:      # no file locking on this system: fine when one copy runs at a time
        lock = None
    old = {}
    if os.path.exists(path):
        for r in csv.DictReader(open(path)):
            old[r["script"]] = r
    for r in rows:
        old[r["script"]] = r
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["script", "result", "seconds", "started_utc", "last_line"])
        w.writeheader()
        for k in sorted(old):
            w.writerow(old[k])
    if lock:
        lock.close()


def main(words):
    os.makedirs(out_dir, exist_ok=True)
    paths = [p for p in sorted(glob.glob(os.path.join(here, "OSD-*.py")))]
    paths = selected(paths, words)
    if not paths:
        sys.exit("no script matches: %s" % " ".join(words))
    results = []
    for p in paths:
        name = os.path.basename(p)[:-3]
        started = time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())
        t0 = time.time()
        try:
            r = subprocess.run([sys.executable, "-I", p], capture_output=True, text=True, timeout=900, cwd=out_dir)
            text = r.stdout + (("\n[stderr]\n" + r.stderr) if r.stderr.strip() else "")
        except subprocess.TimeoutExpired:
            text = "TIMEOUT after 900 s\n"
        dt = time.time() - t0
        with open(os.path.join(out_dir, name + ".txt"), "w") as f:
            f.write(text)
        row = dict(script=name, result=result_of(text), seconds="%.0f" % dt, started_utc=started, last_line=last_line(text))
        results.append(row)
        merge_summary([row])
        print("%-66s %-15s %5s s" % (name, row["result"], row["seconds"]), flush=True)
    print("\nSummary of this run (outputs in %s)" % out_dir)
    print("%-66s %-15s %7s  %s" % ("script", "result", "seconds", "started (UTC)"))
    for r in results:
        print("%-66s %-15s %7s  %s" % (r["script"], r["result"], r["seconds"], r["started_utc"]))
    n_ok = sum(r["result"] == "reproduced" for r in results)
    print("\n%d of %d scripts ended with FINDING REPRODUCED." % (n_ok, len(results)))
    for r in results:
        if r["result"] != "reproduced":
            print("  not reproduced or failed:", r["script"], "-", r["result"])
    sys.exit(0 if n_ok == len(results) else 1)


if __name__ == "__main__":
    main(sys.argv[1:])
