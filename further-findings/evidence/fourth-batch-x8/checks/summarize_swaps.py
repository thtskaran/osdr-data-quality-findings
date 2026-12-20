import pandas as pd
K="fourth-batch-x8/checks/"
import sys
for tag,name in [("e3","OSD-720"),("e4","OSD-871"),("e5","OSD-825")]:
    o=pd.read_csv(K+f"{tag}_rows.csv")
    if "srs_ok" not in o: o=o.rename(columns={"srs_match":"srs_ok","ena_srs_of_gsm":"archive_srs_of_gsm","gsm_that_owns_nasa_srs":"gsm_that_archive_says_owns_nasa_srs","ena_reads_own":"ena_reads_own","ena_reads_of_nasa_srs":"ena_reads_nasa_srs"})
    if "source" not in o: pass
    grp=o.set_index("GSM").group.to_dict(); src=o.set_index("GSM").source.to_dict()
    key=lambda g:(grp[g],src[g])
    b=o[~o.srs_ok]
    print(f"\n{name}: {len(b)} of {len(o)} rows carry another animal's run")
    same=0;cross=0;out=0
    for r in b.itertuples():
        t=r.gsm_that_archive_says_owns_nasa_srs
        if t in grp:
            s=grp[t]==r.group; same+=s; cross+=not s
            print(f"  {r.GSM} [{r.group}] <- run of {t} [{grp[t]}]  {'SAME NASA group' if s else 'DIFFERENT NASA group'} | NASA SRS {r.nasa_srs} (own {r.archive_srs_of_gsm}); QC depth {int(r.nasa_read_depth)} = ENA reads of {t} {int(r.ena_reads_nasa_srs)} vs ENA reads of own {int(r.ena_reads_own)}")
        else:
            out+=1; print(f"  {r.GSM} [{r.group}] <- run of {t} (NOT in this NASA study) | NASA SRS {r.nasa_srs} (own {r.archive_srs_of_gsm}); QC depth {int(r.nasa_read_depth)}, ENA own {int(r.ena_reads_own)}")
    print(f"  same group: {same}; different group: {cross}; owner outside study: {out}")
