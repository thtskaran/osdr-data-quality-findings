from scipy.stats import fisher_exact
print('KO vs WT (exons7-11, flank): ',fisher_exact([[124+114,141+133],[39+23,80+54]]))
print('WT liver vs 6J liver controls:',fisher_exact([[62,134],[3,24]]))
print('WT liver vs 6N liver controls:',fisher_exact([[62,134],[32,46]]))
print('KO liver vs 6N liver controls:',fisher_exact([[238,274],[32,46]]))
print('6J vs 6N liver controls:',fisher_exact([[3,24],[32,46]]))
print('6J vs 6N kidney controls:',fisher_exact([[9,18],[54,99]]))
