import re,sys
f,pat,w=sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 300
t=open(f,errors='ignore').read()
t=re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>',' ',t); t=re.sub(r'<[^>]+>',' ',t); t=re.sub(r'\s+',' ',t)
n=0
for m in re.finditer(pat,t):
    print(t[max(0,m.start()-w):m.end()+w]);print('==');n+=1
    if n>=int(sys.argv[4] if len(sys.argv)>4 else 6): break
print('hits shown',n,'len',len(t))
