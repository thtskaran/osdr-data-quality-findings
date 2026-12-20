#!/bin/bash
# usage: markers_awk.sh <study number>  -> prints sample, total, liver, muscle, pancreas, eye shares (fraction of total RSEM counts)
# same marker sets as markers.py
n=$1
D=data/OSD-$n
C=$(ls $D/*RSEM_Unnormalized_Counts_GLbulkRNAseq.csv | head -1)
DE=$(ls $D/*differential_expression_GLbulkRNAseq.csv | head -1)
awk -F, '
BEGIN{
 split("Alb Apoa1 Apoa2 Apoc3 Apoh Fga Fgb Fgg Ahsg Serpina1a Serpina1b Serpina1c Serpina1e Hp Cyp2e1 Mup3",a," "); for(i in a) set[a[i]]="liver";
 split("Acta1 Ckm Myh1 Myh2 Myh4 Myl1 Mylpf Tnnt3 Tnni2 Tnnc2 Actn3 Atp2a1",a," "); for(i in a) set[a[i]]="muscle";
 split("Cela1 Cela2a Cela3b Cpa1 Cpa2 Ctrb1 Prss2 Pnlip Pnliprp1 Cel Try4 Try5 Ctrl Cpb1 Pla2g1b Reg1",a," "); for(i in a) set[a[i]]="pancreas";
 split("Cryaa Crybb2 Crybb1 Crygs Cryba1 Cryba4 Rho Sag Gnat1 Pde6b Rcvrn",a," "); for(i in a) set[a[i]]="eye";
}
FNR==NR{ if (FNR>1){id=$1; sy=$2; gsub(/"/,"",id); gsub(/"/,"",sy); if (sy in set) idset[id]=set[sy]} next }
FNR==1{ ns=NF-1; for(i=2;i<=NF;i++){s=$i; gsub(/"/,"",s); name[i]=s}; next }
{ id=$1; gsub(/"/,"",id); for(i=2;i<=NF;i++){ tot[i]+=$i; if (id in idset) sum[i","idset[id]]+=$i } }
END{ printf "sample\ttotal\tliver\tmuscle\tpancreas\teye\n"; for(i=2;i<=NF+0||i<=ns+1;i++){ printf "%s\t%d\t%.6f\t%.6f\t%.6f\t%.6f\n", name[i], tot[i], sum[i",liver"]/tot[i], sum[i",muscle"]/tot[i], sum[i",pancreas"]/tot[i], sum[i",eye"]/tot[i] } }
' <(tr -d '\r' < $DE) <(tr -d '\r' < $C)
