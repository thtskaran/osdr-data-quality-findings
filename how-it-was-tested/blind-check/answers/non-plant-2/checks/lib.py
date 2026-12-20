import sys, glob, os, csv, json
import pandas as pd
ROOT='.'
def isa(osd):
    d=glob.glob(f'{ROOT}/data/OSD-{osd}/OSD-{osd}_metadata_*ISA*')[0]
    return d
def s(osd):
    return pd.read_csv(glob.glob(isa(osd)+'/s_*.txt')[0],sep='\t',dtype=str)
def assays(osd):
    return {os.path.basename(f):pd.read_csv(f,sep='\t',dtype=str) for f in sorted(glob.glob(isa(osd)+'/a_*.txt'))}
def inv(osd):
    return open(isa(osd)+'/i_Investigation.txt').read()
def live(osd):
    return json.load(open(f'{ROOT}/downloads/m{osd}.json'))
def walk(o,path=''):
    if isinstance(o,dict):
        for k,v in o.items(): yield from walk(v,path+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from walk(v,path+f'[{i}]')
    else: yield path,o
