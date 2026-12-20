BEGIN{FS="\t"}
NR==FNR{age[$1]=$2;sex[$1]=$3;tmp[$1]=$4;sim[$1]=$5;ag[$1]=$6;next}
{g=$1; n=split($3,a,";"); ga="";gg="";ge="";gt="";
 for(i=1;i<=n;i++){x=a[i]; if(x~/^age:/){sub(/age: /,"",x);split(x,y," ");ga=y[1]} if(x~/^gender:/){gg=(x~/females/)?"Female":"Male"} if(x~/g level/){sub(/g level: /,"",x);ge=x} if(x~/temperature/){sub(/temperature: /,"",x);gt=x; sub(/C/,"",gt)}}
 nag=ag[g]; ok_age=(age[g]==ga); ok_sex=(sex[g]==gg); ok_t=(tmp[g]==gt); gl=ge; sub(/\*/,"",gl);
 want=(gl=="0g")?"uG":((gl=="1g")?"1G":"2G"); ok_g=(index(nag,want)==1);
 r=(ok_age&&ok_sex&&ok_t&&ok_g)?"OK":"MISMATCH"; c[r]++;
 if(r!="OK") print g"\tNASA: age "age[g]" "sex[g]" "tmp[g]"C "sim[g]" | "nag"\tGEO: "ga" "gg" "gt"C "ge"\t"$2;
 if($2~/80h/) h80[g]=1
}
END{for(k in c)print k": "c[k]; m=0; for(g in h80){m++}; print "titles with 80h: "m}
