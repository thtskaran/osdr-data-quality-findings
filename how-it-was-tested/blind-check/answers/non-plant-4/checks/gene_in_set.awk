# usage: awk -F, -v GENES="Alb,Ttr,..." -f gene_in_set.awk DE NormCounts  -> per gene: counts per sample listed for selected samples (SAMPLES comma list) and median over all
BEGIN{n=split(GENES,g," "); for(i=1;i<=n;i++)want[g[i]]=1; ns=split(SAMPLES,sm,","); }
FNR==1{fn++}
fn==1&&FNR>1{e=$1;s=$2;gsub(/"/,"",e);gsub(/"/,"",s);sym[e]=s;next}
fn==2&&FNR==1{N=NF;for(i=2;i<=NF;i++){h=$i;gsub(/"/,"",h);H[i]=h}next}
fn==2{e=$1;gsub(/"/,"",e);s=sym[e]; if(!(s in want))next; m=0; for(i=2;i<=N;i++){v[++m]=$i+0; for(j=1;j<=ns;j++) if(H[i]==sm[j]) pick[j]=$i} asort(v,w); printf "%s median=%.1f",s,w[int((m+1)/2)]; for(j=1;j<=ns;j++) printf " %s=%.1f",sm[j],pick[j]; printf "\n"; delete v}
