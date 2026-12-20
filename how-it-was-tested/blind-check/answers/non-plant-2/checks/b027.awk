# Stated before running (same as b027.py header): fraction of total STAR counts in marker panels per sample.
# Panels: RETINA, LENS, CORNEA, RPE, MUSCLE, OPTIC_GLIA, BLOOD, LIVER, THYMUS. Flag rule: retina fraction < 0.5 x median, or a non-retina
# panel (LENS, CORNEA, MUSCLE, BLOOD) > median + 5 MAD and > 1% of counts.
BEGIN{
 n=split("RETINA:Rho Sag Gnat1 Pde6a Pde6b Pde6g Rcvrn Nrl Crx Gngt1 Gnb1 Cngb1 Cnga1 Rs1 Opn1sw Opn1mw Guca1a Guca1b Prph2 Rom1 Aipl1 Rpgrip1 Unc119 Gnat2 Arr3 Impg1 Nr2e3 Pdc;LENS:Cryaa Cryab Crybb1 Crybb2 Crybb3 Cryba1 Cryba2 Cryba4 Crygb Crygc Crygd Crygn Crygs Lim2 Mip Bfsp1 Bfsp2 Gja3 Gja8;CORNEA:Krt12 Krt3 Aldh3a1 Krt13 Krt5 Krt14;RPE:Rpe65 Rlbp1 Best1 Tyrp1 Dct Pmel Tyr Lrat;MUSCLE:Acta1 Ckm Myh4 Myh1 Myh2 Tnnt3 Tnnt1 Mylpf Myl1 Actn3;OPTIC_GLIA:Mbp Plp1 Mog Mobp Mag;BLOOD:Hba-a1 Hba-a2 Hbb-bs Hbb-bt Alas2;LIVER:Alb Apoa1 Apoa2 Ttr Fga Fgb Serpina1a;THYMUS:Cd3e Cd8a Cd4 Rag1 Rag2 Dntt",P,";")
 for(i=1;i<=n;i++){split(P[i],a,":"); np[i]=a[1]; m=split(a[2],g," "); for(j=1;j<=m;j++) pan[g[j]]=pan[g[j]]" "i; names[i]=a[1]}
 FS="\t"
}
FNR==NR{sym[$1]=$2; next}
{ gsub(/"/,"",$0) }
FNR==1{ nf=split($0,h,","); for(i=2;i<=nf;i++) s[i]=h[i]; next }
{ split($0,f,","); id=f[1]; sy=sym[id];
  for(i=2;i<=nf;i++){ tot[i]+=f[i] }
  if(sy in pan){ k=split(pan[sy],pp," "); for(q=1;q<=k;q++) for(i=2;i<=nf;i++) c[pp[q],i]+=f[i] } }
END{
 printf "sample"; for(p=1;p<=9;p++) printf "\t%s%%",names[p]; printf "\ttotal\n";
 for(i=2;i<=nf;i++){ printf "%s",s[i]; for(p=1;p<=9;p++) printf "\t%.3f",100*c[p,i]/tot[i]; printf "\t%d\n",tot[i] }
}
