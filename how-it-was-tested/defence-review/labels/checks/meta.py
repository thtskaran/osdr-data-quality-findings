import json,sys,datetime
base="downloads/"
def ts(x):
    try: return datetime.datetime.utcfromtimestamp(float(x)).strftime("%Y-%m-%d")
    except: return x
for n in sys.argv[1:]:
    d=json.load(open(base+n+"/meta.json"))
    st=d.get('study',d)
    k=list(st.keys())[0]
    s=st[k] if isinstance(st[k],dict) else st
    print("=====",n,list(s.keys())[:30])
    st=s['studies'][0] if 'studies' in s else s
    for key in ['title','description','publications','submission_date','release_date','public_release_date','study_public_release_date']:
        if key in st: print(key,":",str(st[key])[:1200])
    for key in s:
        if 'date' in key.lower() or 'version' in key.lower(): print(key,s[key])
