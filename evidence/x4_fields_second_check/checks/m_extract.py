# Stream every sheet of a processed workbook into a compact pickle: preamble notes, 3 header rows, data table.
import sys,openpyxl,pickle,time
ROOT='<project>'
OUT=ROOT+'/external/verification/x4_fields_second_check/m569/'
fn,tag=sys.argv[1],sys.argv[2]
wb=openpyxl.load_workbook(f'{ROOT}/data/OSD-569/{fn}',read_only=True,data_only=True)
for ws in wb.worksheets:
    t0=time.time()
    pre={}; hdr=[]; ids=[]; rows=[]
    for i,r in enumerate(ws.iter_rows(values_only=True)):
        if i<6:
            v=[x for x in r if x is not None]
            if len(v)>=2: pre[v[0]]=v[1]
        elif i<10:
            hdr.append(list(r))
        else:
            ids.append(r[0]); rows.append(r[1:])
    pickle.dump({'pre':pre,'hdr':hdr,'ids':ids,'rows':rows},open(OUT+tag+'_'+ws.title+'.pkl','wb'))
    print(ws.title,len(ids),pre.get('### Comparison'),round(time.time()-t0),'s',flush=True)
