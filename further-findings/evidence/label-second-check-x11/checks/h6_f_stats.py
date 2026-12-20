from scipy.stats import binomtest
# depositor labels (GEO titles). Fgf21 Ground=4+2+10, Space=5+2+0 ; library sizes (genes in common) Ground=66,453,856 Space=67,017,181
gs=23365554+19902967+23185335; ss=24068015+18987806+23961360
b=binomtest(7,23,ss/(gs+ss)); print('Fgf21 Space 7 of 23, expected share',round(ss/(gs+ss),3),'two-sided p',round(b.pvalue,3))
b=binomtest(0,2,ss/(gs+ss)); print('Gm15562 Space 0 of 2 reads, p',round(b.pvalue,3))
