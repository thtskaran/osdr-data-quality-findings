# usage: awk -F, -v SETS=file -f tissue_frac.awk DEtable NormCounts ; DE table has ENSEMBL,SYMBOL first two columns
# SETS file lines: setname<TAB>sym1,sym2,...
BEGIN{ while((getline line < SETS)>0){split(line,a,"\t"); n=split(a[2],b,","); for(i=1;i<=n;i++){S[b[i]]=S[b[i]]" "a[1]}; sets[a[1]]=1; cnt[a[1]]=n} }
FNR==1{fn++}
fn==1 && FNR>1{e=$1;s=$2;gsub(/"/,"",e);gsub(/"/,"",s); sym[e]=s; next}
fn==2 && FNR==1{N=NF; for(i=2;i<=NF;i++){h=$i;gsub(/"/,"",h);H[i]=h} next}
fn==2{g=$1;gsub(/"/,"",g); for(i=2;i<=N;i++){tot[i]+=$i} s=sym[g]; if(s in S){m=split(S[s],t," "); for(j=1;j<=m;j++){for(i=2;i<=N;i++){F[t[j],i]+=$i}; found[t[j]","s]=1}}}
END{printf "sample"; for(k in sets) printf "\t%s",k; printf "\ttotal\n"; for(i=2;i<=N;i++){printf "%s",H[i]; for(k in sets) printf "\t%.6f",F[k,i]/tot[i]; printf "\t%.0f\n",tot[i]} nf=0; for(x in found)nf++; print "#genes_found "nf > "/dev/stderr"}
