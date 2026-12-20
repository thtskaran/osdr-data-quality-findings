#!/bin/bash
R=.; O=$R/downloads; T=$O/isa_x; mkdir -p $T
echo "study,status,same,different,only_live,only_local,detail"
for z in $O/isa/OSD-*.zip; do
  n=$(basename $z .zip); n=${n#OSD-}
  rm -rf $T/$n; mkdir -p $T/$n
  unzip -q -o $z -d $T/$n 2>/dev/null || { echo "$n,bad_zip,,,,,"; continue; }
  L=$(ls -d $R/data/OSD-$n/*metadata* 2>/dev/null | head -1)
  [ -n "$L" ] || { echo "$n,no_local,,,,,"; continue; }
  same=0; diff=0; ol=0; oo=0; names=""
  while IFS= read -r -d '' p; do f=${p#$T/$n/}
    if [ -f "$L/$f" ]; then if cmp -s "$p" "$L/$f"; then same=$((same+1)); else diff=$((diff+1)); names="$names|$f"; fi; else ol=$((ol+1)); names="$names|+live:$f"; fi
  done < <(find $T/$n -type f -print0)
  while IFS= read -r -d '' p; do f=${p#$L/}; [ -f "$T/$n/$f" ] || { oo=$((oo+1)); names="$names|+local:$f"; }; done < <(find $L -type f -print0)
  echo "$n,ok,$same,$diff,$ol,$oo,\"$names\""
done
