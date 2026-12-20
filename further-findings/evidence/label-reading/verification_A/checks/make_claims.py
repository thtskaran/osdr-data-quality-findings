# Writes claims/LA*.md, register.csv, verdicts.csv from claims_data*.py.
import sys,csv,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import claims_data1
import claims_data2
try:
    import claims_data3
except ImportError:
    pass
C=claims_data1.C
V='label-reading/verification_A/'
order=sorted(C,key=lambda c:c['id'])
for c in order:
    t=f"""# {c['id']}: {c['study']}

Run: {c['reader']} (confidence given by the Run: {c['conf']}). Rows: {c['rows']}.

**The flag as the run gave it.** {c['flag']}

## What NASA's record says
{c['record']}

## What the archive says
{c['archive']}

## What it should say
{c['should']}

## How we know (evidence, files, checks)
{c['how']}

## Who is wrong
{c['who']}

## What it does to an analysis
{c['effect']}

## Five-minute check for a NASA curator
{c['five']}

## Verdict
**{c['verdict']}**; tier: {c['tier']}; status against earlier work: {c['status']}; confidence: {c['conf_note']}.

Verification date: 19 December 2026. NASA data: local copy of 17 December 2026 (not re-fetched unless stated in the evidence above); archive records as saved by the readers (downloads and fourth-batch/) plus live fetches noted above. Scripts and outputs: label-reading/verification_A/checks/.
"""
    open(V+'claims/'+c['id']+'.md','w').write(t)
with open(V+'register.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['id','study','reader','reader_confidence','rows','flag_as_given'])
    for c in order: w.writerow([c['id'],c['study'],c['reader'],c['conf'],c['rows'],c['flag']])
with open(V+'verdicts.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['id','study','verdict','tier','new_or_known','confidence','rows','one_line'])
    for c in order: w.writerow([c['id'],c['study'],c['verdict'],c['tier'],c['status'],c['conf_note'],c['rows'],c['effect'][:200].replace('\n',' ')])
print(len(order),'claims written')
