"""Organ marker panel chosen by checker v4, independent of earlier work.

Sources (literature, not data-driven):
- Leaf / green tissue: photosynthesis nuclear genes with near-zero root expression in the AtGenExpress
  developmental atlas (Schmid et al. 2005 Nat Genet 37:501) and the Klepikova et al. 2016 Plant J 88:1058
  RNA-seq atlas: RBCS family, LHCB/LHCA antenna proteins, PSBO1, CA1, RCA, GAPA/GAPB, FBA2, SBPase, PORB.
- Root: cell-type markers from Brady et al. 2007 Science 318:801 and Birnbaum et al. 2003 Science 302:1956
  root expression maps, plus root-specific transport genes: EXPA7, EXPA18, PRP3, COBL9, LRX1 (root hair);
  CASP1, MYB36, SCR (endodermis); SHR (stele); PLT1, PLT2, WOX5 (meristem); PHT1;1, IRT1, NRT2.1 (uptake);
  RHD2; GL2 is not used because it is also expressed in leaf trichomes.
- Housekeeping: Czechowski et al. 2005 Plant Physiol 139:5 reference genes: PP2AA3, UBQ10, ACT2, TIP41,
  UBC21, SAND, EF1a.
"""
LEAF = {
    "AT1G67090": "RBCS1A", "AT5G38430": "RBCS1B", "AT5G38420": "RBCS2B", "AT5G38410": "RBCS3B",
    "AT1G29920": "LHCB1.1/CAB2", "AT1G29910": "LHCB1.2/CAB3", "AT1G29930": "LHCB1.3/CAB1",
    "AT2G34430": "LHCB1.4", "AT2G05070": "LHCB2.2", "AT5G54270": "LHCB3", "AT3G54890": "LHCA1",
    "AT1G61520": "LHCA3", "AT5G66570": "PSBO1", "AT3G01500": "CA1", "AT2G39730": "RCA",
    "AT3G26650": "GAPA1", "AT1G42970": "GAPB", "AT4G38970": "FBA2", "AT3G55800": "SBPASE",
    "AT4G27440": "PORB",
}
ROOT = {
    "AT1G12560": "EXPA7", "AT1G62980": "EXPA18", "AT3G62680": "PRP3", "AT5G49270": "COBL9",
    "AT1G12040": "LRX1", "AT2G36100": "CASP1", "AT5G57620": "MYB36", "AT3G54220": "SCR",
    "AT4G37650": "SHR", "AT3G20840": "PLT1", "AT1G51190": "PLT2", "AT3G11260": "WOX5",
    "AT5G43350": "PHT1;1", "AT4G19690": "IRT1", "AT1G08090": "NRT2.1", "AT5G51060": "RHD2",
}
HK = {
    "AT1G13320": "PP2AA3", "AT4G05320": "UBQ10", "AT3G18780": "ACT2", "AT4G34270": "TIP41",
    "AT5G25760": "UBC21", "AT2G28390": "SAND", "AT5G60390": "EF1a",
}
