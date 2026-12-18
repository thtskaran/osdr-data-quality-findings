"""Usage: paper_grep.py <xml> <regex> -- print sentences matching regex (case-insens)"""
import re,sys
t=open(sys.argv[1]).read()
t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'\s+',' ',t)
n=0
for m in re.finditer(r'[^.]*(?:'+sys.argv[2]+r')[^.]*\.',t,re.I):
    print('-',m.group(0).strip()[:500]); n+=1
    if n>30: break
print(len(t),'chars')
