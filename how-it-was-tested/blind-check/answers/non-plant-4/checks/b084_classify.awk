# B084 (awk version of b084_classify.py; same test). Input: tab-separated series matrix rows (ID, 40 values) with header line giving GSM ids,
# and LABELS file: GSM<TAB>title_label(1=rapamycin,0=placebo)<TAB>genotype.
# Test fixed before running: top K=259 probes by |Welch t| (rapamycin vs placebo) from training samples (excluding GSM1848867);
# score of a test sample = cosine(x - midpoint, d) over the K probes, d = mean_rapa - mean_plac; score>0 => rapamycin-like.
# Validation: leave-one-out over all other samples (same procedure, 867 excluded from training always). Scope: all genotypes, and Fbxw7+/+ only.
BEGIN{FS="\t"; K=259}
FILENAME==LABELS{lab[$1]=$2; gen[$1]=$3; next}
FNR==1{n=NF-1; for(i=1;i<=n;i++){id[i]=$(i+1); gsub(/"/,"",id[i])} next}
{P++; for(i=1;i<=n;i++) X[P,i]=$(i+1)+0}
END{
 for(i=1;i<=n;i++){ if(id[i]=="GSM1848867") i867=i }
 for(scope=1;scope<=2;scope++){
   m=0; for(i=1;i<=n;i++){ if(i==i867) continue; if(scope==2 && gen[id[i]]!="p53+/-Fbxw7+/+") continue; tr[++m]=i }
   corr=0; tot=0; nrapa=0; for(a=1;a<=m;a++) nrapa+=lab[id[tr[a]]];
   for(f=0;f<=m;f++){
     # fold f: leave out tr[f] (f=0: none, test 867)
     delete tt; delete D; delete MP; delete idx; 
     for(p=1;p<=P;p++){ s1=0;s0=0;q1=0;q0=0;n1=0;n0=0;
       for(a=1;a<=m;a++){ if(a==f) continue; i=tr[a]; v=X[p,i]; if(lab[id[i]]==1){s1+=v;q1+=v*v;n1++} else {s0+=v;q0+=v*v;n0++} }
       m1=s1/n1;m0=s0/n0; v1=(q1-n1*m1*m1)/(n1-1); v0=(q0-n0*m0*m0)/(n0-1); t=(m1-m0)/sqrt(v1/n1+v0/n0+1e-9); at=(t<0?-t:t);
       tt[p]=at; D[p]=m1-m0; MP[p]=(m1+m0)/2 }
     # select top K by |t| via threshold
     for(p=1;p<=P;p++) srt[p]=tt[p]; na=asort(srt,ss); thr=ss[na-K+1];
     test=(f==0? i867 : tr[f]); dot=0;nx=0;nd=0;
     for(p=1;p<=P;p++){ if(tt[p]>=thr){ x=X[p,test]-MP[p]; dot+=x*D[p]; nx+=x*x; nd+=D[p]*D[p] } }
     sc=dot/(sqrt(nx)*sqrt(nd)+1e-12);
     if(f==0){ printf "scope=%s n_train=%d (rapa %d) GSM1848867 score=%.3f (positive = rapamycin-like)\n",(scope==1?"all":"Fbxw7+/+"),m,nrapa,sc }
     else { tot++; if((sc>0)==(lab[id[tr[f]]]==1)) corr++ }
   }
   printf "scope=%s leave-one-out accuracy %d/%d\n",(scope==1?"all":"Fbxw7+/+"),corr,tot
 }
}
