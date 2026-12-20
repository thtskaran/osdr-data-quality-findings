#!/bin/bash
# y2 checks: awk/grep only (no python needed). Run from anywhere. Output saved next to this script as *.out
D=data
H=$(cd "$(dirname "$0")" && pwd)
{
echo "### RR-6 group summaries (launch / euthanasia / dissection by group): OSD-243..249"
for n in 243 244 245 246 247 248 249; do echo "=== OSD-$n"; awk -F'\t' -v pat='^(Comment\\[(Launch|Euthanasia|Dissection) Date[^]]*\\])$' -f "$H/grp.awk" $D/OSD-$n/OSD-${n}_metadata_*/s_OSD-$n.txt | sort -k3; done
} > "$H/rr6_group_dates.out"
{
echo "### per-animal ISS-T dissection date across studies (N31)"
for n in 243 244 245 246 247 248 249; do f=$(ls $D/OSD-$n/OSD-${n}_metadata_*/s_OSD-$n.txt); awk -F'\t' -v n=$n 'NR==1{for(i=1;i<=NF;i++){if($i ~ /^Comment\[Dissection Date/)D=i}; next} $1 ~ /^ISS-T (Flight|GC|Baseline) / {d=$D; sub(/-20(18|17)$/,"",d); sub(/-(18|17)$/,"",d); print $1"\t"n"\t"d}' $f; done | sed 's/  */ /g' | sort -t$'\t' -k1,1V -k2,2n | awk -F'\t' '{a[$1]=a[$1]" "$2"="$3} END{for(k in a) print k":"a[k]}' | sort -V
echo; echo "### carcass weights F6,F7,G6,G7 (N30): study | animal | rfid | weight"
for n in 243 244 245 246 247 248 249; do f=$(ls $D/OSD-$n/OSD-${n}_metadata_*/s_OSD-$n.txt); awk -F'\t' -v n=$n 'NR==1{for(i=1;i<=NF;i++){if($i ~ /Carcass Weight/)W=i; if($i ~ /Source Name\]/)S=i}; next} $1 ~ /^ISS-T (Flight|GC) (6|7)$/ {print n" | "$1" | "$S" | "$W}' $f; done
} > "$H/rr6_dissection_weights.out"
{
echo "### RR-7 OSD-253 vs OSD-254 per animal (N34, N35)"
f3=$(ls $D/OSD-253/OSD-253_metadata_*/s_OSD-253.txt); f4=$(ls $D/OSD-254/OSD-254_metadata_*/s_OSD-254.txt)
awk -F'\t' 'NR>1{print $1"\t"$57"\t"$58}' $f3 | sort -t$'\t' -k1,1 > y2_s253.tsv
awk -F'\t' 'NR>1{print $1"\t"$44"\t"$45}' $f4 | sort -t$'\t' -k1,1 > y2_s254.tsv
join -t$'\t' -j1 y2_s253.tsv y2_s254.tsv | awk -F'\t' '{e=($2==$4?"":"EUTH-DIFF"); d=($3==$5?"":"DISS-DIFF"); if(e||d) print $1"\t253: E="$2" D="$3"\t254: E="$4" D="$5"\t"e" "d}' | sort -V
echo "254 rows with 2020/2021 dissection year: $(awk -F'\t' '$3 ~ /202[01]$/' y2_s254.tsv | wc -l)"
echo "OSD-253 duplicate RFIDs:"; awk -F'\t' 'NR>1{print $61}' $f3 | sort | uniq -d
awk -F'\t' 'NR>1 && $61=="4E12"{print $1,$2,$13,$23,$27}' $f3
} > "$H/rr7_253_254.out"
{
echo "### OSD-240 vs 241 vs 417 RFIDs (N25, N26)"
awk -F'\t' 'NR>1{print $1"\t"$(NF-2)}' $D/OSD-240/OSD-240_metadata_*/s_OSD-240.txt | head -3
for n in 240 241; do f=$(ls $D/OSD-$n/OSD-${n}_metadata_*/s_OSD-$n.txt); awk -F'\t' -v n=$n 'NR==1{for(i=1;i<=NF;i++) if($i ~ /ALSDA Source Name/) R=i; next} $1 ~ /^(GC1|GC5|GC10|F8)-LAR$/ {print n" "$1" "$R}' $f; done
f=$(ls $D/OSD-417/OSD-417_metadata_*/s_OSD-417.txt); c=$(head -1 $f | tr '\t' '\n' | grep -n "RFID(last 4" | cut -d: -f1); awk -F'\t' -v c=$c 'NR>1{print $c}' $f | sort -u > y2_r417.txt
echo "OSD-417 distinct tags: $(wc -l < y2_r417.txt); contains 0646: $(grep -c '^0646$' y2_r417.txt) 0645: $(grep -c '^0645$' y2_r417.txt) 0302: $(grep -c '^0302$' y2_r417.txt) 6E50: $(grep -c '^6E50$' y2_r417.txt) 0023: $(grep -c '^0023$' y2_r417.txt)"
} > "$H/rfid_240_241_417.out"
echo done
