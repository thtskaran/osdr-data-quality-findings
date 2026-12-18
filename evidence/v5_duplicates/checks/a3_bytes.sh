# V5-A: md5 of 46 vs 320 tables after removing the "_1" suffix in the header line only
cd <project>/data
for t in normalized_expression_probeset normalized_intensities_probe; do
  m46=$( (head -1 OSD-46/GLDS-46_array_$t\_GLmicroarray.csv | sed -E 's/(GSM[0-9]+)_1/\1/g'; tail -n +2 OSD-46/GLDS-46_array_$t\_GLmicroarray.csv) | md5sum | cut -d' ' -f1)
  m320=$(md5sum < OSD-320/GLDS-320_array_$t\_GLmicroarray.csv | cut -d' ' -f1)
  echo "$t  46(header-fixed)=$m46  320=$m320"
done
echo "stated md5 in NASA's own md5sum tsv:"; paste <(cut -f2,3 OSD-46/GLDS-46_array_processed_md5sum_GLmicroarray.tsv) <(cut -f3 OSD-320/GLDS-320_array_processed_md5sum_GLmicroarray.tsv)
echo "actual md5 local:"; md5sum OSD-46/GLDS-46_array_normalized_expression_probeset_GLmicroarray.csv OSD-320/GLDS-320_array_normalized_expression_probeset_GLmicroarray.csv
