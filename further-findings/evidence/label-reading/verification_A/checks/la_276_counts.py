# OSD-276: compare per-sample read counts (ENA raw, NASA starting_reads) with the paper's Table 1 counts by site,
# under (A) the NASA sample-location labels and (B) the archive's labels (SP7/SP8 locations exchanged).
import numpy as np
from scipy.stats import spearmanr,pearsonr
paper={'lab fwd ATU hand held mic':45902,'lab scc 8 laptop keyboard':31612,'lab aft ATU hand held mic':63958,'lab RWS THC':76198,'lab RWS left foothold':77843,'lab RWS right foothold':74023,'lab aft air vent':64782,'STBD crew quarters air vent':63280,'STBD crew quarters interior nomex':26831,'pot crew quarters air vent':50418,'pot crew quarter interior nomex':61306,'node 2 STBD ATU hand held mic':50416,'lab RWS PCS keyboard':62567,'lab express right rack 6 handrail':70418,'lab fwd air vent':57715}
# note: the paper lists 'Lab robotic workstation keyboard' = 31,612 and 'Lab main keyboard' = 62,567; mapping: SP2 = RWS PCS keyboard, SP13 = scc 8 laptop keyboard (Lab main keyboard)
paper['lab RWS PCS keyboard']=31612; paper['lab scc 8 laptop keyboard']=62567
nasa={'SP1':'lab fwd ATU hand held mic','SP2':'lab RWS PCS keyboard','SP3':'lab aft ATU hand held mic','SP4':'lab RWS THC','SP5':'lab RWS left foothold','SP6':'lab RWS right foothold','SP7':'STBD crew quarters air vent','SP8':'lab aft air vent','SP9':'STBD crew quarters interior nomex','SP10':'pot crew quarters air vent','SP11':'pot crew quarter interior nomex','SP12':'node 2 STBD ATU hand held mic','SP13':'lab scc 8 laptop keyboard','SP14':'lab express right rack 6 handrail','SP15':'lab fwd air vent'}
start={'SP15':71153,'SP14':87105,'SP13':73417,'SP12':61996,'SP11':75786,'SP10':63679,'SP9':35489,'SP8':105423,'SP7':77391,'SP6':88266,'SP5':90176,'SP4':95298,'SP3':91872,'SP2':47900,'SP1':76624}
filt={'SP15':50462,'SP14':58758,'SP13':52305,'SP12':44373,'SP11':53164,'SP10':42306,'SP9':24161,'SP8':75999,'SP7':54087,'SP6':62392,'SP5':66038,'SP4':66235,'SP3':54708,'SP2':27673,'SP1':41380}
arch=dict(nasa); arch['SP7'],arch['SP8']=nasa['SP8'],nasa['SP7']
for nm,m in(('NASA labels',nasa),('archive labels (SP7/SP8 exchanged)',arch)):
    sp=list(m); p=[paper[m[s]] for s in sp]
    for cname,c in(('starting_reads',start),('dada2_filtered',filt)):
        v=[c[s] for s in sp]
        print(nm,cname,'pearson r=%.3f spearman=%.3f'%(pearsonr(p,v)[0],spearmanr(p,v)[0]))
