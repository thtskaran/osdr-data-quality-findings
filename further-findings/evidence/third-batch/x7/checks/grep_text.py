"""Print sentences of a downloaded paper text (JSON from PubMed Central or XML from Europe PMC) that match a
regular expression. Usage: grep_text.py <file> <regex> [context_chars]"""
import sys
import re
import json
import html

path, pat = sys.argv[1], sys.argv[2]
raw = open(path, encoding='utf-8', errors='replace').read()
try:
    obj = json.loads(raw)
    parts = []
    for a in obj.get('articles', []):
        parts.append(a.get('abstract', '') or '')
        parts.append(a.get('full_text', '') or '')
    text = '\n'.join(parts)
except Exception:
    text = re.sub(r'<[^>]+>', ' ', raw)
    text = html.unescape(text)
text = re.sub(r'\s+', ' ', text)
sents = re.split(r'(?<=[.!?])\s+(?=[A-Z(])', text)
rx = re.compile(pat, re.I)
seen = set()
for i, s in enumerate(sents):
    if rx.search(s) and s not in seen:
        seen.add(s)
        print(f"[{i}] {s}")
