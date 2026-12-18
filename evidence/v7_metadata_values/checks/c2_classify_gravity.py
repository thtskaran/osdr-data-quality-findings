"""Classify every gravity-type factor value (from c1 raw) into: real_gravity_level, ground_model_nominal_level, ground_control_1g,
placeholder, other. Rules are explicit regexes; output gravity_factor_values.csv with counts."""
import csv, re, collections
ROOT='<project>'
D=ROOT+'/research_notes/NASA record verification/v7_metadata_values/'
rows=list(csv.DictReader(open(D+'checks/c1_gravity_factor_values_raw.csv')))
REAL=r'(by|with) (centrifugation|parabolic flight|Magnetic Levitation|magnetic levitator|CBEF)|in centrifuge|^uG$|^uG In-flight|^1G with centrifugation|1/6G with centrifugation|In-flight|^1G$'
def cls(f,v):
    v0=v.strip()
    if f in('Altered Gravity Duration','Hypergravity Duration','Hindlimb Reloading Duration','Hindlimb Unloading Duration'): return 'duration_not_gravity_level'
    if f=='Payload': return 'other_not_gravity'
    if f=='Altered Gravity Simulator': return 'device_name'
    if v0 in('','Not Applicable','Not Applcable','Not Available'): return 'not_applicable_or_blank'
    if v0=='Gravity, Altered': return 'placeholder_ontology_term_no_level'
    if re.search(r'hindlimb unloading|Hindlimb Unloaded|Hindlimb Suspension|tail suspension|ULLS|by suspension|partial weight bearing|PWB|Hindlimb Loaded|Normally? Loaded|Normal Loading|Sham Hindlimb|training and',v0,re.I) or f in('Hindlimb Unloading','Hindlimb unloading','Partial Weight Bearing'):
        if re.search(r'^\d.*(hindlimb unloading|partial weight bearing|by suspension)',v0): return 'ground_model_with_nominal_g_level'
        return 'ground_model_unloading_state_no_g_level'
    if re.search(r'parabolic flight|uG In-flight',v0): return 'real_gravity_level_with_platform'
    if re.search(r'agnetic [Ll]evitat',v0): return 'ground_simulator_with_nominal_g_level'
    if re.search(r'(by|with|in) (RWV|HARV|clinostat|2D clinostat|3D clinostat|2D-clinostat|random positioning machine|RPM|rotary cell culture system|rotating wall vessel|static RWV|incubator|clinorotation|LDC)|Clinorotated|by random positioning|by clinostat|uG with random|uG with clinorotation|uG by centrifugation',v0): return 'ground_simulator_with_nominal_g_level'
    if re.search(r'^1G (on Earth|controls|Control|on Earth Baseline|on Earth for)|1G on Earth|^1g$|^ug$',v0,re.I) or v0 in('1G on Earth Baseline',): return 'ground_control_1g_or_simple_level'
    if re.search(r'^\d*\.?\d+(/\d)?G ',v0+' ') or v0=='uG' : return 'real_gravity_level_with_platform'
    if re.search(r'Control|control|Baseline|Level flight|Suborbital|Heat Stress|pool',v0): return 'control_or_flight_phase_label'
    return 'other'
out=collections.OrderedDict()
for r in rows:
    c=cls(r['factor'],r['value'])
    r['class']=c
    out[(r['factor'],r['value'],r['unit'])]=r
with open(D+'gravity_factor_values.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['factor','value','unit','n_studies','n_samples_rows','studies','class'])
    for r in out.values(): w.writerow([r['factor'],r['value'],r['unit'],r['n_studies'],r['n_samples'],r['studies'],r['class']])
agg=collections.defaultdict(lambda:[0,0])
for r in out.values(): agg[r['class']][0]+=1; agg[r['class']][1]+=int(r['n_samples'])
for k,v in sorted(agg.items(),key=lambda kv:-kv[1][1]): print(k,'distinct values',v[0],'sample rows',v[1])
print()
for r in out.values():
    if r['class'] in('other','ground_model_with_nominal_g_level','ground_simulator_with_nominal_g_level','ground_model_unloading_state_no_g_level','control_or_flight_phase_label'): print(r['class'],'|',r['factor'],'|',r['value'],'|',r['n_samples'],r['studies'][:40])
