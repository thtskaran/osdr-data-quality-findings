"""How closely does the 'all samples' pydeseq2 run match NASA's own table in the studies of interest?"""
import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from de_lib import *
rows=[]
for osd,cns in [(244,{"F30_vs_G30":("Space.Flight....30.day...On.Earth...Upon.euthanasia","Ground.Control....30.day...On.Earth...Upon.euthanasia"),"F60_vs_G60":("Space.Flight....60.day...On.ISS...Carcass","Ground.Control....60.day...On.Earth...Carcass")}),
                (515,{"F_vs_G":("Space.Flight","Ground.Control")}),
                (576,{"F_vs_G":("Space.Flight","Ground.Control"),"F_vs_V":("Space.Flight","Vivarium.Control"),"G_vs_V":("Ground.Control","Vivarium.Control")})]:
    for cn,(num,den) in cns.items():
        mine=pd.read_csv(f"{EXT}/de/{osd}_all_{cn}.csv.gz",index_col=0)
        nasa,name=nasa_contrast(osd,num,den)
        r,j=compare(nasa,mine); r.update(osd=osd,contrast=cn); rows.append(r)
D=pd.DataFrame(rows); D.to_csv(f"{OUT}/out/repro_affected_all_vs_nasa.csv",index=False)
pd.set_option("display.width",250); print(D.round(3).to_string(index=False))
