# usage: awk -F'\t' -v pat='regex' -f grp.awk file  : group summary (source name stripped of trailing number) x columns matching pat, with counts
NR==1{for(i=1;i<=NF;i++){h=$i;gsub(/"/,"",h); if(h ~ pat && h !~ /Carcass Weight/) c[++k]=i; hn[i]=h}
 for(j=1;j<=k;j++) printf "%s%s", hn[c[j]], (j<k?" | ":"\n"); next}
{s=$1;gsub(/"/,"",s);sub(/[ _-]*[0-9]+$/,"",s);sub(/ [0-9]+$/,"",s); key=s; for(j=1;j<=k;j++){v=$c[j];gsub(/"/,"",v); key=key" | "v}; n[key]++}
END{for(x in n) print n[x]" x "x}
