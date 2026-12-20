#!/bin/bash
# Reproduces the ISA-table extractions behind S7-S12 (run from project root; awk/sort only). Data: data/OSD-<n>/*ISA/s_*.txt (December copy; byte-identical to the live zips on 2026-12-19)
cd data
echo "### S7: euthanasia date of 'ISS-T Baseline' animals, by study (all six RR-6 sisters)"
for spec in 243:56 244:60 245:60 246:86 247:53 248:60; do IFS=: read n c <<<"$spec"; awk -F'\t' -v n=$n -v c=$c 'NR>1 && $1 ~ /^ISS-T Baseline/ {gsub(/ +$/,"",$1); print n"\t"$1"\t"$c}' OSD-$n/*ISA/s_*.txt; done | sort -k2,2V -k1,1n | awk -F'\t' '{a[$2]=a[$2]" "$1":"$3} END{for(k in a) print k, a[k]}' | sort -V
echo "### S8: carcass weight by ALSDA source name, OSD-246 vs 244/245/248 (mismatches only)"
cat > x5cw.awk <<'EOA'
BEGIN{FS="\t"}
NR==1{for(i=1;i<=NF;i++){h=$i; if(h~/Carcass [Ww]eight/)w=i; if(h~/A?LSDA Source Name/)r=i; if(h=="Source Name")a=i; if(h=="Sample Name")b=i}; next}
{print $r"\t"$w"\t"$a"\t"$b}
EOA
for n in 244 245 246 248; do awk -f x5cw.awk OSD-$n/*ISA/s_*.txt | sort -u > x5cw$n.tsv; done
for n in 244 245 248; do join -t$'\t' <(sort -k1,1 x5cw246.tsv) <(sort -k1,1 x5cw$n.tsv) | awk -F'\t' -v n=$n '$2!=$5{print "246 vs "n": "$1" 246="$2" ("$3") "n"="$5" ("$6")"}'; done
echo "rows compared:"; for n in 244 245 248; do join -t$'\t' <(sort -k1,1 x5cw246.tsv) <(sort -k1,1 x5cw$n.tsv) | wc -l; done
grep -h -E "^(3800|2A77)" x5cw244.tsv
echo "### S9: OSD-254 rows with dissection year >= 2020"
awk -F'\t' 'NR==1{for(i=1;i<=NF;i++){if($i~/^Source Name$/)a=i; if($i~/Euthanasia Date/)f=i; if($i~/BSP Dissection Date/)g=i; if($i~/Factor Value\[Spaceflight\]/)c=i; if($i~/Factor Value\[Duration\]/)d=i}; next}{split($g,y,"-"); n++; if(y[3]>=2020){bad++; print $a, $c, $d, "euth="$f, "diss="$g}} END{print "rows="n, "dissection year>=2020:", bad}' OSD-254/*ISA/s_*.txt
echo "### S9a: 25-day flight rows euthanasia date, OSD-253 vs OSD-254"
for n in 253 254; do awk -F'\t' -v n=$n 'NR==1{for(i=1;i<=NF;i++){if($i~/^Source Name$/)a=i; if($i~/Euthanasia Date/)f=i; if($i~/Factor Value\[Spaceflight\]/)c=i; if($i~/Factor Value\[Duration\]/)d=i; if($i~/Strain\]/&&!s)s=i}; next} $c=="Space Flight" && $d ~ /25/ {print $a"\t"n"\t"$f}' OSD-$n/*ISA/s_*.txt; done | sort -k1,1V -k2,2 | awk -F'\t' '{a[$1]=a[$1]" "$2":"$3} END{for(k in a) print k, a[k]}' | sort -V
echo "### S10: OSD-511 dissection date by group; OSD-379 LAR flight euthanasia"
awk -F'\t' 'NR>1{print $23" | "$56}' OSD-511/*ISA/s_*.txt | sort | uniq -c
awk -F'\t' 'NR>1 && $1 ~ /FL/ && $56!="16-Jan-2019" {print $1, $56}' OSD-511/*ISA/s_*.txt
awk -F'\t' 'NR>1 && $19 ~ /Flight/ && $26=="On Earth" {print $46}' OSD-379/*ISA/s_*.txt | sort | uniq -c
echo "### S11: OSD-253 RFID (last 4) duplicates"
awk -F'\t' 'NR==1{for(i=1;i<=NF;i++){if($i~/^Source Name$/)a=i; if($i~/RFID/)r=i}; next}{print $r"\t"$a}' OSD-253/*ISA/s_*.txt | sort -u | awk -F'\t' '{c[$1]++; n[$1]=n[$1]" "$2} END{for(k in c) if(c[k]>1) print "dup", k, n[k]}'
echo "### S11b: OSD-240 vs OSD-241 ALSDA source name (RFID) per animal"
for n in 240 241; do awk -F'\t' -v n=$n 'NR==1{for(i=1;i<=NF;i++){if($i=="Source Name")a=i; if($i~/ALSDA Source Name/)r=i}; next}{print $a"\t"$r}' OSD-$n/*ISA/s_*.txt | sort -u > x5r$n.tsv; done
join -t$'\t' -a1 -a2 -e MISSING -o 0,1.2,2.2 <(sort -k1,1 x5r240.tsv) <(sort -k1,1 x5r241.tsv) | awk -F'\t' '$2!=$3'
echo "### S12: carcass weight of RR3 B7-9 / G7-9 and F in 161 (adrenal), 137, 162, 270, 352"
for spec in 161:21:41 137:20:38 162:17:41 270:22:48 352:22:43; do IFS=: read n sf cw <<<"$spec"; awk -F'\t' -v n=$n -v sf=$sf -v cw=$cw 'NR>1{print $1"\t"$sf"\t"$cw}' OSD-$n/*ISA/s_*.txt | sort -u | grep -E "RR3_(BSL_B|GC_G)(7|8|9)\s" | sed "s/^/$n\t/"; done
