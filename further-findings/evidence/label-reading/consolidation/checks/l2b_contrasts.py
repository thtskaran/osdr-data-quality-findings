# Count NASA contrasts that involve the groups affected by OSD-178 (GSM526647) and OSD-936 (1 h laminin sample).
import csv
ROOT = 'data/'
h = next(csv.reader(open(ROOT + 'OSD-178/GLDS-178_array_contrasts_GLmicroarray.csv')))[1:]
d = '(He-4 ion radiation & directly irradiated (outer dish) & 4 hour)'
b = '(He-4 ion radiation & bystander (inner dish) & 4 hour)'
nd = sum(1 for c in h if d in c); nb = sum(1 for c in h if b in c); both = sum(1 for c in h if d in c and b in c)
print('OSD-178 contrasts', len(h), '| with 4 h direct group', nd, '| with 4 h bystander group', nb, '| both', both, '| any of the two', sum(1 for c in h if d in c or b in c))
import glob
for f in sorted(glob.glob(ROOT + 'OSD-936/GLDS-764_rna_seq_contrasts_*.csv')):
    hh = next(csv.reader(open(f)))[1:]
    key = '& uG by random positioning machine & 1 hour & Non-coated)'
    key2 = '& uG by random positioning machine & 1 hour & Laminin coated)'
    print(f.split('/')[-1], 'contrasts', len(hh), '| with 1 h RPM non-coated group', sum(1 for c in hh if key in c), '| with 1 h RPM laminin group', sum(1 for c in hh if key2 in c))
st = list(csv.reader(open(ROOT + 'OSD-936/GLDS-764_rna_seq_SampleTable_Ground_GLbulkRNAseq.csv')))
import collections
g = collections.defaultdict(list)
for r in st[1:]: g[r[1]].append(r[0])
for k, v in g.items():
    if '1 hour' in k and 'random' in k: print(k, len(v), v)
