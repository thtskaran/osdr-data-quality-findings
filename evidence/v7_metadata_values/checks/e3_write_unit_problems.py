import csv, re
D='<project>/research_notes/NASA record verification/v7_metadata_values/'
out=[]
for x in csv.DictReader(open(D+'checks/e2_unit_pairs_all_mixed.csv')):
    pairs=[p.split('|') for p in x['pairs'].split(' ; ') if p]
    units=set(x['real_units'].split(' | '))
    col=x['column'].lower()
    # nonzero values per unit
    nz=set()
    for v,u,n in [(p[0],p[1],p[2]) for p in pairs if len(p)>=3]:
        if re.sub(r'[^0-9.]','',v) not in ('','0','0.0'): nz.add(u)
    if 'energy' in col: h='different_quantity_total_vs_per_nucleon_or_case' 
    elif len(nz)<=1 and ('dose' in col): h='zero_control_only_in_other_unit(harmless_numerically)'
    elif len(nz)>=2: h='nonzero_values_in_two_units(bare_number_ambiguous)'
    else: h='other_mixed_units'
    out.append(dict(study=x['study'],file=x['file'],column=x['column'],issue='MIXED_UNITS_IN_ONE_COLUMN',hazard=h,units=x['real_units'],evidence=x['pairs'][:400]))
for x in csv.DictReader(open(D+'checks/e1_unit_scan_raw.csv')):
    if 'NUMERIC_NO_UNIT' in x['flags'] and any(k in x['column'].lower() for k in ('linear energy','dose rate','voltage','percent humidity')):
        out.append(dict(study=x['study'],file=x['file'],column=f"{x['kind']}[{x['column']}]",issue='NUMERIC_VALUE_BLANK_UNIT',hazard='unit_missing',units=x['units'],evidence=f"{x['n_numeric_blank_unit']} rows; e.g. {x['examples'][:150]}"))
    if 'EMBEDDED_UNIT_IN_VALUE' in x['flags'] and re.search('dose',x['column'],re.I):
        out.append(dict(study=x['study'],file=x['file'],column=f"{x['kind']}[{x['column']}]",issue='UNIT_OR_TEXT_INSIDE_VALUE',hazard='non_numeric_value',units=x['units'],evidence=x['examples'][:300]))
with open(D+'unit_problems.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
import collections; print(len(out),collections.Counter((o['issue'],o['hazard']) for o in out))
for o in out:
    if o['hazard'].startswith('nonzero') : print(o['study'],o['column'],o['units'])
