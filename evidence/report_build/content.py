"""Content of the verification report. Each finding is a dict; text fields hold small pieces of HTML.
Every number here was read from a checker's claim sheet under research_notes/NASA record verification/
or computed by the lead checks (lead_checks/, reports/osdr_record_report/extract_figure_data.py)."""

SNAPSHOT = "17 and 18 December 2026"
LIVE = "18 December 2026"


def osd(n):
    return f'<a href="https://osdr.nasa.gov/bio/repo/data/studies/OSD-{n}">OSD-{n}</a>'


def geo(a):
    return f'<a href="https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={a}">{a}</a>'


ORIGIN = {
    "deposit": "Original deposit, copied by NASA",
    "lab": "Sample as collected by the laboratory",
    "nasa_record": "NASA metadata record",
    "nasa_proc": "NASA processing or file management",
    "nasa_service": "NASA web service",
    "convention": "Convention that invites misreading",
}

SECTIONS = [
    ("A", "Findings that change a computed result",
     "In these nine cases a published table in the repository gives a different answer from the one the data support. "
     "They are the findings we would ask to be looked at first."),
    ("B", "Samples that are not the tissue they are labelled as",
     "A sample that contains another organ cannot be repaired. The request in each case is a flag on the sample and its "
     "exclusion from computed comparisons. Only samples that pass a strict test are listed: unmistakable genes of another "
     "organ at several to thousands of times the study's median, confirmed by two independent methods."),
    ("C", "Values in the records",
     "Individual fields whose value contradicts the same study's other fields, its sister studies, the original deposit or "
     "the paper. Each was established twice, by independent comparisons of NASA's live record with those sources. "
     "None of these changes a computed table, but each can mislead a reader or break automatic matching."),
    ("D", "Duplicated studies and shared samples",
     "The data in these studies are sound. What is missing is a cross-reference, so that anyone pooling studies counts the "
     "same samples twice. Across the pairs below that is 230 samples."),
    ("E", "Repository-wide observations",
     "Patterns that affect many studies at once. They are offered as suggestions about tooling and conventions."),
]

F = []


def add(**k):
    F.append(k)


# ============================================================================ A
add(id="A1", sec="A", studies=[217], origin="deposit",
    title="Six sample labels are crossed, so “flight versus ground” compares leaves with roots",
    effect="Both flight-versus-ground comparisons in NASA's table are organ comparisons",
    what=f"""{osd(217)} is an RNA-sequencing study of Arabidopsis roots and leaves grown on the station and on the ground:
    12 libraries, three per group. Six libraries carry the wrong labels. The three labelled root, Space Flight
    (<code>Atha_Ws_root_FLT_Rep1</code> to <code>Rep3</code>; {geo('GSM2516797')} to GSM2516799) are leaves. The three labelled
    leaf, Ground Control (<code>Atha_Ws_leaf_GC_Rep1</code> to <code>Rep3</code>; {geo('GSM2516800')} to GSM2516802) are roots.
    Every library labelled Ground Control is a root and every library labelled Space Flight is a leaf.""",
    evidence=["""<b>Organ genes in NASA's own count table</b> (<code>GLDS-217_rna_seq_Unnormalized_Counts.csv</code>, raw counts; Figure 1):""",
              ("table", ["NASA label", "Rubisco small subunit, a leaf gene<br>RBCS1A, AT1G67090", "Root-hair protein, a root gene<br>PRP3, AT3G62680", "Organ by the data"],
               [["root, Ground Control (3)", "3,894 to 5,935", "3,518 to 5,781", "root"],
                ["<b>root, Space Flight (3)</b>", "503,517 to 603,498", "6 to 13", "<b>leaf</b>"],
                ["<b>leaf, Ground Control (3)</b>", "5,454 to 9,240", "3,341 to 7,299", "<b>root</b>"],
                ["leaf, Space Flight (3)", "443,550 to 550,074", "12 to 18", "leaf"]]),
              "<b>Across all expressed genes</b> (mean normalised count above 20), libraries of the same true organ correlate at 0.96 or more and libraries of different organs at 0.58 or less.",
              """<b>The original deposit contradicts itself.</b> The GEO record of GSM2516797 has the title “Spaceflight, Root Rep. 1”
              and the characteristic “material type: Leaves”. GSM2516800 has the title “Ground Control, Leaf Rep. 1” and “material type: Roots”.
              NASA's sample names follow the titles.""",
              """<b>The authors' own tables</b>, which NASA hosts (<code>GLDS-217_rna-seq_GSE95586_…_diff_exp.xlsx</code>), carry the other labelling:
              their per-sample columns X02, X04 and X06 (“GC LEAF”) match NASA's <code>root_FLT</code> columns at a correlation of 0.985 to 0.986,
              and X07, X09 and X11 match NASA's <code>leaf_GC</code> columns at 0.984 to 0.986.""",
              """<b>Raw reads.</b> All 48 read files (36 runs in the sequence archive and NASA's 12 merged files) were classified as root or leaf
              from their content. This read-based test made no error on four control runs of known organ, and the expression-based test made none on 237 samples of six other Arabidopsis studies that have separate root and shoot samples.""",
              ("table", ["Comparison in <code>GLDS-217_rna_seq_differential_expression.csv</code>", "Genes with adjusted p &lt; 0.05", "and |log2 fold change| &gt; 1", "What it compares in fact"],
               [["(root &amp; Ground Control) v (root &amp; Space Flight)", "15,324", "9,206", "root v leaf"],
                ["(leaf &amp; Ground Control) v (leaf &amp; Space Flight)", "15,193", "9,069", "root v leaf"],
                ["(leaf &amp; Ground Control) v (root &amp; Ground Control)", "140", "58", "root v root"],
                ["(leaf &amp; Space Flight) v (root &amp; Space Flight)", "3,487", "1,029", "leaf v leaf"]]),
              "The paper reports 75 and 743 flight-responsive genes. In NASA's root “flight” comparison, Rubisco shows a log2 fold change of +7.35, a 160-fold increase in roots."],
    how="""Derived three times with separate code: from NASA's count tables with leaf and root marker genes; from the authors' deposited
    tables and the GEO sample records field by field; and from the raw reads.""",
    alt="""<b>Whole seedlings labelled by organ?</b> No: there are two sharply distinct profiles. <b>Green, light-grown roots?</b> No: root-hair
    genes are absent from the libraries in question. <b>A processing mix-up at NASA?</b> No: the read files are distinct, are attached to the
    right archive samples, and were merged and counted correctly.""",
    check=["Open GEO sample GSM2516797. The title says “Spaceflight, Root Rep. 1”; the characteristics say “material type: Leaves”.",
           "Open <code>GLDS-217_rna_seq_Unnormalized_Counts.csv</code>. Find row <code>AT1G67090</code>. The six <code>_FLT_</code> columns read 443,550 to 603,498; the six <code>_GC_</code> columns read 3,894 to 9,240, whatever their organ label.",
           "Find row <code>AT3G62680</code>. The pattern is the reverse: 6 to 18 against 3,341 to 7,299.",
           "Open <code>GLDS-217_rna_seq_differential_expression.csv</code> and filter <code>Adj.p.value_(root &amp; Ground Control)v(root &amp; Space Flight)</code> below 0.05: 15,324 rows."],
    fix=["In <code>s_OSD-217.txt</code> and the RNA-sequencing assay table: for GSM2516797 to GSM2516799 (sample names <code>Atha_Ws_root_FLT_Rep1</code> to <code>Rep3</code>) set organ to leaf and Spaceflight to Ground Control; for GSM2516800 to GSM2516802 (<code>Atha_Ws_leaf_GC_Rep1</code> to <code>Rep3</code>) set organ to root and Spaceflight to Space Flight, in the fields Organism Part, Material Type and Spaceflight; rename the samples and their per-sample files accordingly.",
         "Regenerate the sample table, the contrasts file and the differential-expression table. No realignment is needed: relabelling the count columns is enough.",
         "Until then, a notice on the study that the flight-versus-ground comparisons compare different organs.",
         "The depositing laboratory to correct the six GEO titles (series GSE95586)."],
    conf="""<b>Organ of each library: certain</b> (four independent lines of evidence: the reads, NASA's counts, the authors' own tables and GEO's material-type field). <b>Which leaf libraries are flight and which ground:
    about 85 to 90%.</b> No field of the deposit gives that value correctly; it follows from the design (three per group) and the authors'
    own column labels. We ask that the depositing laboratory confirm it before the record is changed.""",
    fig="fig217")

add(id="A2", sec="A", studies=[152, 157], origin="deposit",
    title="Donor sex, dose and donor grouping are mislabelled for 50 human blood arrays",
    effect="Dose groups in NASA's comparison tables mix irradiated and unirradiated arrays",
    what=f"""{osd(152)} holds 50 microarrays of human blood irradiated in the laboratory at 0, 0.5, 2, 5 and 8 Gy and measured 6 and 24 hours later
    (GEO series {geo('GSE8917')}). The recorded donor sex contradicts the array's own sex genes for 40 of the 50 arrays, and the recorded dose is not
    supported by dose-responsive genes for 20. The same 50 arrays appear in {osd(157)} (GEO {geo('GSE44201')}) with the same labels.
    The 25 arrays of OSD-157 measured at 48 hours, and the related study {osd(155)}, are consistent.""",
    evidence=["""<b>Sex.</b> XIST (expressed only in female cells; probe A_24_P500584) and RPS4Y1 (on the Y chromosome) differ by at least 4.5 log2 units
              on every array, so no array is borderline. By these genes 25 arrays are female and 25 male. Forty contradict the record (Figure 2).
              For example GSM225984 to GSM225988 are recorded Male and read XIST 12 to 13, RPS4Y1 3.5 to 5; GSM225989 to GSM225993 are recorded Female and read the reverse.
              In the raw file of GSM225984 XIST is 6,652 and RPS4Y1 is at background.""",
              """<b>Dose.</b> FDXR is a standard radiation-response gene. The ten arrays with the lowest FDXR (about 7 to 9) are the unirradiated ones.
              Three of them (GSM226006, GSM226011, GSM226026) are recorded as 2 Gy and one (GSM226015) as 0.5 Gy, while GSM226009, GSM226014 and GSM226024
              (FDXR about 13) are recorded as 0 Gy. In the raw files an array labelled 0 Gy reads 10,543 for FDXR and the array labelled 2 Gy of the same block reads 164.""",
              """<b>Control.</b> In OSD-155, from the same laboratory, recorded sex agrees with the sex genes on 95 of 95 arrays and FDXR rises with dose within every donor.""",
              """<b>How the labels are arranged.</b> The deposited labels form a perfectly regular template (blocks of five doses, one donor per block, first 25 arrays at 6 hours)
              laid over the arrays in ascending barcode order. The arrays themselves fall into ten sets of five, which clustering on expression alone reproduces exactly; in seven sets the five barcodes are consecutive, and in three a member lies outside the run. Six template blocks coincide with a real set, four are displaced, and inside five sets
              the doses are rotated, exchanged or irregular. Five arrays have sex, dose and grouping all correct.""",
              """<b>Where it entered.</b> The labels are identical in GEO, in ArrayExpress and in NASA's record, so NASA copied them faithfully.
              The authors analysed correct labels: a replication of the paper's dose classifier reaches 38% accuracy with the deposited doses and 66% with
              reconstructed doses, against 78% in the paper."""],
    how="""Tested on the raw array files with the probe annotation checked against the array design file. A reconstruction method (sex genes, dose genes,
    barcode sets) was first validated on OSD-155 with its labels hidden: it recovered all 95 arrays and, with no false alarm, detected every deliberately scrambled sex, dose and foreign label (and 88 of 95 labels reassigned by position).
    The count of 40 arrays was obtained in three separate analyses; a fourth, calling sex from XIST alone, counted 39.""",
    alt="""<b>Probe annotation error?</b> No: checked against the design file and Ensembl. <b>Cell composition or treatment effect on XIST?</b> No: the same donor
    cannot change sex between doses, and the clean study behaves as expected. <b>A fault in NASA's normalisation?</b> No: the raw files show the same.""",
    check=["Open <code>GLDS-152_array_normalized_expression_GLmicroarray.csv</code>. Filter SYMBOL = XIST or RPS4Y1 (one row each).",
           "In columns GSM225984 to GSM225988 XIST is high and RPS4Y1 low; in GSM225989 to GSM225993 the reverse.",
           "Open <code>s_OSD-152.txt</code>, column <code>Characteristics[Sex]</code>: the first five are “Male”, the next five “Female”.",
           "Filter SYMBOL = FDXR and sort the samples by value. Compare the ten lowest with the dose in <code>GLDS-152_array_SampleTable_GLmicroarray.csv</code>."],
    fix=["Now: a curation note on OSD-152 and OSD-157 that recorded sex, dose and donor grouping are contradicted by the data for the arrays at 6 and 24 hours, and a cross-reference between the two studies (see D3).",
         "From the depositing laboratory: the barcode-to-sample sheet (barcodes 251239149561 to 251239152028), and corrected sample records in GSE8917 and GSE44201 (GSM1080589 to GSM1080613 and GSM1080624 to GSM1080648).",
         "Then: correct sex, age, study subject, dose and time in both studies, and recompute the comparison tables of OSD-152 and of the G4112A part of OSD-157."],
    conf="""<b>That the labels are wrong: certain.</b> From public data the set membership and sex of all 50 arrays can be reassigned, and the dose of 46
    (four can only be narrowed to 5 or 8 Gy). Donor age cannot be recovered. <b>One question is open:</b> whether the 6-hour and 24-hour labels are also exchanged
    for 44 arrays. Two outside time references favour that reading about two to one; only the laboratory's sheet can settle it. A proposed relabelling with both
    readings is available.""",
    fig="fig152")

add(id="A3", sec="A", studies=[244], origin="lab",
    title="Ten thymus samples contain little thymus, and they produce most of the flight effect in NASA's table",
    effect="5,027 significant genes fall to between 22 and 258 without the affected samples",
    what=f"""{osd(244)} (thymus, Rodent Research 6, 57 libraries). In ten libraries the genes that define thymus cells are at 5 to 21% of the
    study's median, and transcripts of heart, lung, skeletal muscle, liver or fat are present at several to thousands of times the median. The next
    sample sits at 36%, so the ten stand apart (Figure 3). Four of the ten are flight samples of the group dissected after return.""",
    evidence=[("table", ["Sample (suffix of the NASA name)", "Thymus-cell genes,<br>share of study median", "Foreign transcripts, counts per million (study median)"],
               [["BSL_LAR_Rep4_B4", "5%", "heart Myh6 3,177 (40); lung Sftpc 597 (0.1)"],
                ["FLT_LAR_Rep3_F4", "5%", "muscle Acta1 2,013 (1.3); heart Myh6 1,221; lung Sftpc 783"],
                ["GC_ISS-T_Rep4_G4", "6%", "heart Myh6 673; liver Alb 422 (8.1)"],
                ["FLT_ISS-T_Rep8_F8", "7%", "liver Alb 8,553"],
                ["FLT_LAR_Rep7_F8", "8%", "fat Adipoq 851 (118); heart Myh6 227"],
                ["BSL_ISS-T_Rep2_B2", "10%", "heart Myh6 1,363; muscle Acta1 277; liver Alb 460"],
                ["FLT_LAR_Rep4_F5", "12%", "heart Myh6 1,641; lung Sftpc 196"],
                ["FLT_LAR_Rep2_F2", "17%", "heart Myh6 3,804"],
                ["FLT_ISS-T_Rep4_F4", "18%", "liver Alb 3,974"],
                ["FLT_ISS-T_Rep2_F2", "21%", "muscle Acta1 160; liver Alb 202"]]),
              "Thymus-cell genes: the mean of Rag1, Dntt, Cd3e and Cd4, each divided by its study median, in counts per million from <code>GLDS-244_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv</code>.",
              """<b>Effect on the comparison of flight with ground control (groups dissected after return).</b> NASA's table lists 5,027 genes at adjusted p below 0.05.
              Re-running the same method (DESeq2 on the raw counts, one group factor, all groups in one model) gives 5,573 with all samples, 258 without the two most
              affected flight samples, and 22 to 51 without all four depleted flight samples. The reproduction matches NASA's fold changes at a correlation of 0.96 to 0.99
              and gives 4 to 14% more significant genes than NASA's table, because one of NASA's inputs (transcript-length offsets) is not public.""",
              "<b>The flight pattern is the contamination pattern.</b> Across genes, the flight-versus-ground fold changes in our reproduction of NASA's table follow the foreign-tissue profile at a rank correlation of 0.89 over all genes and 0.96 among the significant genes."],
    how="""Two methods that share no code: a mixture model fitted against reference profiles of mouse tissues, validated on 19,800 artificial mixtures
    (in simulation it detects a 5% admixture 90% of the time, and at the 10% level used for flagging here it flagged none of 2,200 simulated pure samples); and direct inspection of raw counts of tissue-defining genes with no model.
    The second, working blind, named the same five samples as the most depleted and the same ten in all. We then ranked all 57 samples ourselves a third time.""",
    alt="""<b>Thymic involution in flight</b> is real: it lowers thymus-cell genes and raises fat. It does not put heart, lung, liver or muscle transcripts into a thymus.
    Affected samples also occur in the baseline and ground groups. The unflagged thymus samples of this study and of four other thymus studies carry at most about 5% heart, 8% lung, 4% muscle and 1% liver signal.""",
    check=["Open <code>GLDS-244_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv</code>.",
           "Row <code>ENSMUSG00000061311</code> (Rag1): the five lowest samples read 1,821 to 4,913; the study median is 116,246.",
           "Row <code>ENSMUSG00000040752</code> (Myh6, a heart gene): <code>BSL_LAR_Rep4_B4</code> reads 280,821; the study median is 1,259."],
    fix=["A quality flag on the ten samples in the sample table and <code>s_OSD-244.txt</code>.",
         "Either re-run the differential expression without them, or publish a second set of results, or add a caveat to the flight-versus-ground comparison.",
         "The depositing laboratory may be able to say what was collected."],
    conf="""<b>That the ten samples are not ordinary thymus: high.</b> How much of the loss of thymus cells in flight animals is biological cannot be
    told from these data; the heart, lung, liver and muscle material is not. The exact gene counts depend on the method and should be quoted as a range.""",
    fig="fig244")

add(id="A4", sec="A", studies=[515], origin="lab",
    title="Three flight thymus samples carry muscle and heart tissue and produce about 90% of the flight effect",
    effect="3,947 significant genes fall to about 370 without them",
    what=f"""{osd(515)} (thymus, Rodent Research 23, 30 libraries). The flight samples <code>RR23_TMS_FLT_F7</code>, <code>F8</code> and <code>F9</code>
    have thymus-cell genes at 12%, 10% and 23% of the study median, with skeletal-muscle and heart transcripts far above it. The fourth-lowest sample is at 38%.""",
    evidence=[("table", ["Sample", "Thymus-cell genes,<br>share of study median", "Muscle Acta1, counts per million<br>(median 1.2)", "Heart Myh6<br>(median 17.4)"],
               [["RR23_TMS_FLT_F8", "10%", "840", "59"], ["RR23_TMS_FLT_F7", "12%", "275", "119"], ["RR23_TMS_FLT_F9", "23%", "643", "699"]]),
              """<b>Effect.</b> NASA's table lists 3,947 genes for flight versus ground at adjusted p below 0.05. The reproduction gives 4,123 with all samples and 368 without F7, F8 and F9.
              In NASA's normalised counts, Acta1 reads 26,700 to 69,700 in F7 to F9 against 15 to 340 in the other flight samples.""",
              """<b>Across missions.</b> The flight-versus-ground fold changes of OSD-244 and OSD-515 agree at a rank correlation of 0.57. With the affected samples
              removed from both, the agreement disappears. Two thymus studies with no affected samples (OSD-421 and OSD-289) still agree with each other.""",
              "A residual signal remains: the other four flight samples are still lower than ground for cell-proliferation genes."],
    how="The same two independent methods as A3, and our own ranking of all 30 samples.",
    alt="As A3. The muscle and heart transcripts are the decisive point; reduced thymus-cell genes alone would be compatible with involution.",
    check=["Open <code>GLDS-515_rna_seq_Normalized_Counts_GLbulkRNAseq.csv</code>.",
           "Compare columns F7, F8, F9 with F1, F3, F4, F5: Acta1 (<code>ENSMUSG00000031972</code>) reads 26,700 to 69,700 against 15 to 340.",
           "Cd3e (<code>ENSMUSG00000032093</code>) and Dntt (<code>ENSMUSG00000025014</code>) are several-fold lower in the same three columns."],
    fix=["A quality flag on F7, F8 and F9; a note on <code>VIV_V9</code>, which is a milder case.",
         "Re-run the differential expression without the three, or add a caveat that the flight-versus-ground comparison is carried by them."],
    conf="<b>High</b> for F7 and F8; F9 is milder but shows the same foreign transcripts.")

add(id="A5", sec="A", studies=[576], origin="lab",
    title="One “muscle” sample contains no muscle, and its presence changes every comparison in the study",
    effect="About 1,500 to 2,150 more significant genes once it is excluded",
    what=f"""{osd(576)} (tibialis anterior muscle, Rodent Research 23). Sample <code>RR23_R-TA_VIV_V1</code> is not muscle, and it carries a
    mixture of male and female material in a mission whose animals are all recorded as male. The same animal's sample is normal in nine of the mission's ten other tissue studies; in the tenth (adrenal, OSD-512) it is one of eight samples of that study that carry some fat.""",
    evidence=[("table", ["Gene (raw counts in <code>GLDS-570_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv</code>)", "RR23_R-TA_VIV_V1", "Other 26 samples"],
               [["Myh4, fast muscle myosin (ENSMUSG00000057003)", "0", "1.2 to 2.7 million; median 2.0 million"],
                ["Xist, female-specific (ENSMUSG00000086503)", "19,691", "0 to 6"],
                ["Y-chromosome genes", "present, at roughly half the male level", "male level"]]),
              """<b>Effect.</b> Because NASA fits all groups in one model, one aberrant sample inflates the variance estimates for every comparison.
              Excluding V1 adds a net 1,500 to 2,150 significant genes, including 2,154 in flight versus ground, which does not involve V1's group; 376 to 443 genes are lost in the two comparisons with the vivarium group.""",
              "The read headers of the raw file match the study's other samples (same instrument, run and flow cell), so it is not a file from another experiment."],
    how="Two independent tissue-identity methods and a separate sex-gene scan all flagged this sample; we confirmed the counts ourselves.",
    alt="""<b>A swap with another muscle sample?</b> No partner exists among the mission's other three muscle studies. <b>A female animal?</b> No: Y genes are present,
    and the same animal's other tissues are male.""",
    check=["Open the count file named above.", "Row <code>ENSMUSG00000057003</code>: column <code>RR23_R-TA_VIV_V1</code> reads 0; every other column reads over a million.",
           "Row <code>ENSMUSG00000086503</code>: the same column reads 19,691; every other column reads 6 or less."],
    fix=["Flag the sample and exclude it from the count, normalised and differential-expression tables; re-run the comparisons (the vivarium group goes from 9 to 8).",
         "The laboratory may be able to say what the tube contained."],
    conf="<b>High.</b> What the sample is could not be established.")

add(id="A6", sec="A", studies=[771], origin="nasa_record",
    title="The Age factor is wrong for 16 samples, so six of NASA's ten comparison groups mix young and old animals",
    effect="Comparison groups in the processed tables mix two ages",
    what=f"""{osd(771)} (kidney, Rodent Research Reference Mission 2, 80 samples). For 16 samples in the groups returned alive, <code>Factor Value[Age]</code>
    contradicts the young and old codes in the sample name and the separate field <code>Parameter Value[Age at Euthanasia]</code>.
    Eight samples named <code>_OLD_</code> are recorded as 12 weeks and eight named <code>_YNG_</code> as 29 weeks.""",
    evidence=["Examples: <code>RRRM2_R-KDN_FLT_LAR_OLD_FO1</code> has Age 12; <code>RRRM2_R-KDN_FLT_LAR_YNG_FY6</code> has Age 29.",
              "The sample names and Age at Euthanasia agree with each other for all 80 samples, and eight sister studies of the same mission carry the expected ages for the same animals.",
              "NASA's processing takes its groups from the factor. The run sheet, sample table, contrasts and differential-expression tables of GLDS-674 therefore contain groups such as “Ground Control &amp; 12 week &amp; On Earth” made of both ages: 6 of the 10 groups are mixed."],
    how="Text comparison of the study's own fields and of eight sister studies, done three times independently.",
    alt="<b>A deliberate regrouping?</b> Nothing in the description says so, and the affected rows are exactly those where the name and the factor disagree.",
    check=["Open <code>s_OSD-771.txt</code> in a spreadsheet.", "Filter Sample Name containing <code>_OLD_</code> and <code>Factor Value[Age]</code> = 12: eight rows. The reverse filter gives eight more.",
           "Compare with <code>Parameter Value[Age at Euthanasia]</code> on the same rows: it reads 37 weeks on the eight rows recorded as 12, and 20 weeks on the eight recorded as 29."],
    fix=["Set <code>Factor Value[Age]</code> to 29 for the eight <code>_OLD_</code> rows recorded as 12, and to 12 for the eight <code>_YNG_</code> rows recorded as 29.",
         "Regenerate the run sheet, sample table, contrasts, normalised counts and differential-expression tables."],
    conf="<b>High.</b>")

add(id="A7", sec="A", studies=[418], origin="nasa_proc",
    title="One sample was never processed: its column is a copy of another animal's data",
    effect="Two columns of the count tables are the same animal; one group has three animals, not four",
    what=f"""{osd(418)} (gastrocnemius muscle, partial weight bearing). In NASA's processed tables the columns <code>MM_GST_PWB100_571576</code>
    and <code>MM_GST_PWB40_571577</code> are identical. The processed “raw” read file for 571577 is a copy of the file for 571576, and 571577's own library was never run.""",
    evidence=["In <code>GLDS-418_rna_seq_RSEM_Unnormalized_Counts.csv</code> the two columns are equal for 30,644 of 30,652 genes and their totals agree to 0.1 of a count. No other pair of samples in the study agrees on more than 64% of genes.",
              "File sizes: the processed <code>…_PWB40_571577_raw.fastq.gz</code> and <code>…_PWB100_571576_raw.fastq.gz</code> are both 3,299,521,265 bytes, while the originally submitted files differ (3,702,200,831 against 3,299,521,265 bytes).",
              "Content: the first 100,000 reads of the two processed files are identical, as are three 8-megabyte windows taken at 50%, 75% and the end of the processed 571577 file and of the originally submitted 571576 file.",
              "Both trimming reports say 71,109,207 reads; the metadata gives 80,997,287 reads for 571577."],
    how="Found in passing by one check and then established from scratch by a second, which downloaded and compared the files.",
    alt="<b>Two animals with the same expression?</b> Not to 30,644 identical counts. <b>A duplicate submission by the depositor?</b> No: the submitted files differ.",
    check=["In <code>GLDS-418_rna_seq_Normalized_Counts.csv</code> subtract one of the two columns from the other: every cell is zero.",
           "In the study's file list compare the sizes of the two processed <code>_raw.fastq.gz</code> files and of the two original <code>_R1_raw.fastq.gz</code> files."],
    fix=["Re-run trimming, alignment, counting and differential expression for 571577 from its original file <code>GLDS-418_rna-seq_MM_GST_PWB40_571577_R1_raw.fastq.gz</code> (md5 7d6310222a84903a42bd1cba3ac95e19).",
         "Until then, flag the 571577 column as a duplicate of 571576."],
    conf="<b>High.</b> Whole-file checksums were not compared; sizes, read counts and four windows of content were.")

add(id="A8", sec="A", studies=[569], origin="deposit",
    title="Recovery-period results of the crew blood study have their direction reversed",
    effect="“Higher after return” reads as “lower”, in two workbooks",
    what=f"""{osd(569)} (whole blood of a four-person crew, long-read RNA sequencing). In the processed workbook
    <code>GLDS-561_long-readRNAseq_Direct_RNA_seq_Gene_Expression_Processed.xlsx</code>, the five recovery-period sheets (I4-RP1, RP2, RP4, RP5, RP6)
    give log fold changes with the sign opposite to the direction stated in the sheet's own header, in both sets of results the workbook contains.
    The flight-period and long-term sheets are correct. The companion workbook of RNA-modification results has the same reversal in its recovery sheets.""",
    evidence=["""<b>Worked example, sheet I4-RP1.</b> The header says “(R+45) vs (R+1)”, positive meaning higher at R+45. For haemoglobin alpha (ENSG00000206172.8) the counts
              at R+1 and R+45 for the four crew members are 260,331 and 594,991; 252,817 and 601,611; 48,499 and 363,798; 435,984 and 1,352,800. R+45 is higher for all four.
              The two log fold change columns read −1.426 and −1.786.""",
              "<b>All genes.</b> Recomputing the direction of each comparison from the count columns, the agreement with the stated direction is about −0.9 in the five recovery sheets and +0.83 to +0.97 in the others.",
              "<b>RNA-modification workbook.</b> The same test gives +0.50 to +0.65 in the eight flight-period and long-term sheets and −0.63, −0.68, −0.72, −0.58 and −0.52 in the five recovery sheets.",
              """<b>The authors say so.</b> The read-me of their public code repository (<a href="https://github.com/eliah-o/inspiration4-omics">eliah-o/inspiration4-omics</a>,
              <code>i4_direct_rna/readme.md</code>) lists the recovery comparisons as originally inverted. The paper's Supplementary Data 2 carries the same values as NASA's workbook for the 440 genes it lists."""],
    how="Direction recomputed from the count columns by two independent checks, with the correctly signed sheets as controls.",
    alt="<b>A different convention for these sheets?</b> The header of each sheet states the convention, and it is the same wording as on the correct sheets.",
    check=["Open the workbook, sheet I4-RP1. Read cells B4 and B6 for the stated direction.",
           "Find ENSG00000206172.8. Compare the four R+1 count columns with the four R+45 columns (the eight featureCounts columns, B to I), then read the two log2FC columns.",
           "Repeat on sheet I4-FP1, where counts and sign agree (read the edgeR log2FC, −1.10; the DESeq2 column there is a shrunken value close to zero)."],
    fix=["In both workbooks, on the five recovery sheets, either multiply the fold-change columns by −1 or rewrite the direction stated in cells B4 and B6 (in the RNA-modification workbook the column is “methylKit methylation difference, %” and the cells are B4 and B8). P-values need no change.",
         "A note in the study description; the authors to confirm which form they prefer.",
         """<b>A related note for the same workbook.</b> On six sheets (FP1, FP2, FP3, LP4, LP6, RP4) one of the two fold-change columns is a shrunken estimate rounded to three decimals:
         on FP1, 98.27% of the 19,161 tested genes read exactly zero and the largest value is 0.002, while the p-values beside them are sound. This is a feature of the method, not corrupted data,
         but the column cannot be used as an effect size. A data note, or the unshrunken estimates from the authors, would prevent misuse."""],
    conf="<b>High.</b>")

add(id="A9", sec="A", studies=[246], origin="nasa_proc",
    title="A results table was computed on a different set of samples from the count table it is published with",
    effect="The ribosomal-RNA-removed results and counts of this study cannot be used together",
    what=f"""{osd(246)} (spleen, Rodent Research 6). NASA publishes two versions of each table, with and without reads from ribosomal RNA.
    In the main version the differential-expression table and the normalised counts agree (apart from a constant +1 that appears throughout GeneLab's tables).
    In the ribosomal-RNA-removed version they do not: the two files have different samples and different genes.""",
    evidence=[("table", ["File", "Samples", "Genes"],
               [["<code>GLDS-246_rna_seq_differential_expression_rRNArm_GLbulkRNAseq.csv</code>", "44", "37,102"],
                ["<code>GLDS-246_rna_seq_Normalized_Counts_rRNArm_GLbulkRNAseq.csv</code>", "43", "36,022"]]),
              "The column <code>…_FLT_LAR_Rep5_F7</code> exists only in the differential-expression table. Values of shared samples differ by up to 230,761 counts (gene Rn7s2 in sample <code>…_FLT_ISS-T_Rep4_F7</code>)."],
    how="Column and row comparison of the two files by two independent checks.",
    alt="<b>The +1 convention?</b> That explains the main pair exactly and cannot explain a different number of samples and genes.",
    check=["Open both files; count the sample columns (44 and 43; in the differential-expression table they are the <code>Mmus_…</code> columns, H to AY) and the rows."],
    fix=["Regenerate the differential-expression table from the same 43 samples as the counts, or replace the counts, variance-stabilised table and sample table with the 44-sample run; state which sample set each file used."],
    conf="<b>High.</b>")

# ============================================================================ B
add(id="B1", sec="B", studies=[248], origin="lab", title="Three lung samples are largely liver, fat or lymphoid tissue",
    what=f"""{osd(248)} (lung, Rodent Research 6, 58 libraries): <code>…_LNG_GC_ISS-T_Rep4_G4</code>, <code>…_LNG_FLT_ISS-T_Rep3_F3</code> and <code>…_LNG_GC_ISS-T_Rep6_G6</code>.""",
    evidence=[("table", ["Gene (raw counts)", "G4 (GC_ISS-T_Rep4)", "F3 (FLT_ISS-T_Rep3)", "G6 (GC_ISS-T_Rep6)", "Study median"],
               [["Albumin, a liver gene (ENSMUSG00000029368)", "1,145,503", "1,897,717", "646,495", "1,412"],
                ["Surfactant protein C, a lung gene (ENSMUSG00000022097)", "342 (study minimum)", "337,135 (about normal)", "84,387 (15 to 21% of normal per million reads)", "292,535"]]),
              "G4 has essentially no lung signal. F3 is about half liver. G6 is mostly lymphoid tissue and fat with about 20% liver."],
    check=["Open <code>GLDS-248_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv</code>; compare the three columns with the others on the two rows above. Use the full column names: columns ending <code>LAR_Rep3_G4</code>, <code>LAR_Rep3_F3</code> and <code>LAR_Rep5_G6</code> are other, normal samples."],
    fix=["Quality flag on the three samples; exclude G4 and G6 from the differential expression and re-run, or add a caveat."],
    conf="<b>High.</b>")

add(id="B2", sec="B", studies=[379], origin="lab", title="Five liver samples carry skeletal muscle",
    what=f"""{osd(379)} (liver, Rodent Research 8): <code>RR8_LVR_GC_LAR_YNG_GL5</code> (about 40% muscle), and <code>FLT_ISS-T_OLD_FI17</code>, <code>FLT_ISS-T_OLD_FI16</code>,
    <code>VIV_ISS-T_OLD_VI14</code> and <code>VL1</code> (about 6 to 18%).""",
    evidence=["GL5: Myh4 287,111 and Acta1 444,722 raw counts, against 0 to 10 in a typical liver sample.",
              "FI17: Myh4 138,367 against a study median of 3. In the other three, Acta1 reads 100,000 to 150,000 against a median of 8.",
              "The likely source is diaphragm carried over at dissection."],
    check=["Open the study's RSEM count file; rows <code>ENSMUSG00000057003</code> (Myh4) and <code>ENSMUSG00000031972</code> (Acta1)."],
    fix=["Quality flag on the five samples; exclude GL5 from the differential expression."],
    conf="<b>High</b> for GL5 and FI17; the muscle fraction of the others depends on the reference muscle used.")

add(id="B3", sec="B", studies=[273, 274, 236], origin="lab", title="Four samples from the tissue-preservation studies carry another organ",
    what=f"""{osd(273)} (liver): <code>…_LVR_WCar_CryoC_FirstSet_Rep4_M83</code> is about two-thirds lung. {osd(274)} (soleus muscle): <code>…_WCar_CryoC_FirstSet_Rep3_M63</code>
    and <code>…_ThirdSet_Rep2_M41</code> carry about 20% liver. {osd(236)} (quadriceps): <code>Quad_Euth_I_RNAlat_Rep2_M2</code> carries about 16% liver.""",
    evidence=[("table", ["Study, sample", "Gene", "This sample", "Other samples"],
               [["OSD-273, M83", "Ager, a lung gene (ENSMUSG00000015452)", "61,256", "15 or less in every other column"],
                ["OSD-274, M63 and M41", "Albumin (ENSMUSG00000029368)", "767,568 and 732,893", "median 14; maximum 6,411"],
                ["OSD-236, M2", "Albumin", "607,919", "median 2,854"]])],
    check=["Open each study's unnormalised count file and read the row named above."],
    fix=["Quality flag on the four samples; consider exclusion from the differential expression."],
    conf="<b>High.</b> These three studies compare ways of preserving tissues and whole carcasses, where neighbouring organs are easily carried over.")

add(id="B4", sec="B", studies=[949], origin="deposit", title="One soleus sample is mostly fat",
    what=f"""{osd(949)}: sample {geo('GSM7711936')} reads as about three-quarters adipose tissue. The depositor's own count table in GEO (series {geo('GSE240909')}) shows the same, so the sample was like this before NASA received it.""",
    evidence=["Adiponectin (ENSMUSG00000022878) reads 21,705 and adipsin (ENSMUSG00000061780) 94,503, against medians of 262 and 1,443 in the other samples."],
    check=["Open the study's RSEM count file; compare column <code>GSM7711936</code> with the others on the two rows."],
    fix=["Quality flag; exclude from the differential expression. The depositing laboratory to annotate the GEO sample."],
    conf="<b>High.</b>")

add(id="B5", sec="B", studies=[759], origin="lab", title="The optic-nerve study contains a large and variable share of eye muscle",
    what=f"""{osd(759)} (labelled right optic nerve, 35 samples). Twenty-nine samples have more than 20% skeletal-muscle reads (estimated against a limb-muscle reference), with the signature of the muscles that move the eye;
    four have almost no nerve. This is a property of the whole study, not a few samples, and follows from how small the structure is.""",
    evidence=["Acta1 (ENSMUSG00000031972) has a median of 237,851 raw reads per sample, about 3,500 to 4,500 counts per million. In the retina study of the same animals (OSD-758) it is 1.3 per million.",
              "Myh13, the myosin specific to eye muscles, is 100 to 500 times its level in limb muscle."],
    check=["Open <code>GLDS-665_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv</code>; compare the rows for Acta1 and for the myelin gene Mbp (ENSMUSG00000041607, median 103,797) across samples. (The older file <code>GLDS-665_rna-seq_RSEM_Unnormalized_Counts.csv</code> in the same list gives 220,862 and 93,190; see E2.)"],
    fix=["A note in the study description and sample table that the samples contain extraocular muscle in varying proportion; ideally a per-sample estimate. Not a change of tissue label."],
    conf="<b>High</b> that muscle is present at tens of percent; the exact fraction depends on the reference used.")

add(id="B6", sec="B", studies=[240], origin="lab", title="A female skin sample contains male material",
    what=f"""{osd(240)}: <code>Mmus_BAL-TAL_DSKN_FLT_Rep8_F8</code> is recorded female and is female by Xist, but also expresses Y-chromosome genes at 17 to 30% of the male level.
    Every other sample in its sequencing lane is female, so carry-over between libraries in the lane does not explain it.""",
    evidence=["Ddx3y (ENSMUSG00000069045) and Kdm5d (ENSMUSG00000056673) read zero in every column of the count table except this one."],
    check=["Open the count table; read the two rows named above."],
    fix=["A quality flag: “contains about 15 to 30% male-derived RNA”. No change to the recorded sex."],
    conf="<b>Medium to high.</b> The estimate rests on the processed counts; a check on the raw reads was inconclusive.")

# ============================================================================ C
add(id="C1", sec="C", studies=[665], origin="nasa_record", title="Tag numbers and body weights are attached to the wrong animals",
    what=f"""{osd(665)} (extensor digitorum longus muscle, Rodent Research 23). The columns <code>Comment[RFID (last 4 digit)]</code> and
    <code>Parameter Value[Body Weight upon Euthanasia]</code> are displaced by one to three rows relative to the sample names, for 25 of 27 animals.
    The mission's ten other tissue studies agree with one another.""",
    evidence=[("table", ["Animal", "Tag in the other ten studies", "Tag in OSD-665", "Weight elsewhere (g)", "Weight in OSD-665 (g)"],
               [["RR-23_F1", "4664", "4664", "35.9", "35.9"], ["RR-23_F2", "4A2E", "<b>4664</b>", "33.5", "<b>35.9</b>"],
                ["RR-23_F3", "5F2B", "<b>4A2E</b>", "27.3", "<b>33.5</b>"], ["RR-23_GC4", "566F", "<b>4024</b>", "33.7", "<b>30.9</b>"],
                ["RR-23_V5", "2741", "<b>2D69</b>", "39.2", "<b>41.8</b>"], ["RR-23_V9", "6438", "<b>210E</b>", "33.8", "<b>37.1</b>"]]),
              "Agreement with the reference study OSD-463: 2 of 27 animals in OSD-665; 25 to 27 of 27 in each of the other nine studies (the differences there are lost leading zeros, or an animal absent from the table).",
              "The values of the first animal of each group appear on three consecutive rows, and the tags of the last three animals (3205, 4C29, 6438) appear nowhere: the pattern of a column pasted against a list with extra rows for repeated measurements.",
              "The sample names are the correct side: matching each muscle sample to the same animal's other muscles by expression favours the names (similarity 0.147 against −0.016 for the tag-implied assignment; p = 0.00005)."],
    check=["Open <code>s_OSD-665.txt</code> and <code>s_OSD-666.txt</code>; sort both by Source Name; compare the tag and weight columns. Row RR-23_F2 reads 4664 and 35.9 g in one and 4A2E and 33.5 g in the other."],
    fix=["Replace the two columns with the values of the same Source Name in the other ten studies. A complete per-row proposal (27 tag changes, 27 weight changes) is available.",
         "The same table has three rows with a wrong euthanasia date (see C2)."],
    conf="<b>High</b> that OSD-665 is the outlier. That the other ten tables are themselves right is assumed from their mutual agreement. NASA's processed tables do not use these columns.")

add(id="C2", sec="C", studies=[576, 525, 665], origin="nasa_record", title="Euthanasia dates three days off for one group in each of three studies",
    what=f"""Rodent Research 23 animals were euthanised on 14 January (flight), 17 January (ground control) and 20 January 2021 (vivarium), as the study descriptions state and nine sister studies record.
    {osd(576)} gives 14 January for its nine ground-control rows. {osd(525)} gives 17 January for its nine vivarium rows (also in the dissection-date field). {osd(665)} has the same errors on three rows.""",
    check=["Open the sample tables of OSD-576 and OSD-463 side by side; filter Ground Control; compare the euthanasia date. Then read the sentence “euthanized and dissected on Jan 14th, 17th or 20th” in the description of OSD-576."],
    fix=["OSD-576, <code>Parameter Value[Euthanasia Date]</code>, 9 ground-control rows: 14-Jan-2021 to 17-Jan-2021.",
         "OSD-525, <code>Comment[Euthanasia Date]</code> and <code>Comment[BSP Dissection Date]</code>, 9 vivarium rows: 17-Jan-2021 to 20-Jan-2021.",
         "OSD-665: G1 (first replicate row) to 17 January; V1 (both replicate rows) to 20 January."],
    conf="<b>High.</b>")

add(id="C3", sec="C", studies=[667], origin="nasa_record", title="Age at euthanasia copied from the baseline group",
    what=f"""{osd(667)} (Rodent Research 10): <code>Parameter Value[Age at Euthanasia]</code> is 15 to 16 weeks for the flight, ground and vivarium animals (29 of 39 rows), the value of the baseline group.
    Five sister studies (OSD-563, 564, 612, 899, 900) give 18 to 20 weeks for these groups, and 15 to 16 is impossible from the record's own age at launch (14 to 15 weeks), launch date and euthanasia dates.""",
    check=["In <code>s_OSD-667.txt</code> compare Age at Launch, the euthanasia dates and the launch date in the description; then compare the column with <code>s_OSD-900.txt</code>."],
    fix=["Space Flight rows: 18 to 19 weeks. Ground Control and Vivarium rows: 19 to 20 weeks, as in OSD-899 and OSD-900."],
    conf="<b>High.</b>")

add(id="C4", sec="C", studies=[162], origin="nasa_record", title="Animal subject identifiers exchanged between flight and ground",
    what=f"""{osd(162)} (Rodent Research 3): in <code>Comment[ALSDA Biospecimen Subject ID]</code> the six flight rows carry 550 and six ground rows carry 549. Five sister studies (OSD-137, 161, 163, 270, 352) have flight 549 and ground 550.
    One ground row (G1) already reads 550, so the exchange is not complete.""",
    check=["Open <code>s_OSD-162.txt</code> and <code>s_OSD-163.txt</code>; sort by the Spaceflight factor; compare the column."],
    fix=["Flight rows 550 to 549; ground rows G2 to G7 549 to 550, subject to confirmation against the animal archive's own record."],
    conf="<b>Medium to high.</b> OSD-162 is the outlier of six; which side is right cannot be proven from public data.")

add(id="C5", sec="C", studies=[343], origin="nasa_record", title="A ground-control sample labelled Space Flight",
    what=f"""{osd(343)}: the samples <code>20181018_lia_tissues_beh_NEG_22</code> and <code>…_POS_22</code> are two measurements of one sample (negative and positive mode).
    Both have Source Name GC2, a ground-control animal; the first is labelled Space Flight in <code>Factor Value[Spaceflight]</code>. The study design is 10 flight and 10 ground.""",
    check=["In <code>s_OSD-343.txt</code> filter Sample Name ending <code>_22</code>: two rows, same Source Name, different group."],
    fix=["Row <code>…_NEG_22</code>: Space Flight to Ground Control. The study has no processed table, so nothing else needs to change."],
    conf="<b>High.</b>")

add(id="C6", sec="C", studies=[478], origin="nasa_record", title="A mistyped tag number, and leading zeros lost from tags in seven studies",
    what=f"""{osd(478)} (Rodent Research 9): animal F4 carries tag 2C38 on its pre-flight rows and 2C39 on its post-flight rows. The depositor's raw workbook and OSD-583 give only 2C38.
    Separately, tags that begin with a zero have lost it in OSD-478 (4 rows), 513 (3), 515 (3), 463, 464, 512 and 525 (2 each): for example 0162 appears as 162. This is cosmetic but breaks automatic matching of animals across studies.""",
    check=["In <code>s_OSD-478.txt</code> filter Source Name = F4 and read <code>Comment[RFID]</code> on the Pre and Post rows."],
    fix=["Rows <code>F4_LH_Post</code> and <code>F4_LF_Post</code>: 2C39 to 2C38 (also in <code>LSDS-34_Gait_willeyTRANSFORMED.csv</code>).", "Store tags as four-character text in all studies."],
    conf="<b>Medium to high</b> that 2C38 is the right value; certain that the two rows disagree.")

add(id="C7", sec="C", studies=[416], origin="nasa_record", title="Four root samples labelled leaf",
    what=f"""{osd(416)} (Arabidopsis): for samples {geo('GSM3330770')} to GSM3330773, <code>Characteristics[organism part]</code> reads “leaf”. The original deposit says “tissue: Roots”,
    NASA's own Source Name for the same rows says “Roots”, and the reads contain 5.8 to 7.2% chloroplast sequence against 33 to 37% in leaf samples of the study.""",
    check=["Open <code>s_OSD-416.txt</code>; filter the four samples: Source Name says “Roots”, organism part says “leaf”. Open GEO GSM3330770: “tissue: Roots”."],
    fix=["Set organism part (and its ontology term) to “Plant Roots” for the four rows, as for the study's other 20 root samples. No reprocessing is needed."],
    conf="<b>High.</b>")

add(id="C8", sec="C", studies=[44], origin="nasa_record", title="A plant study's assay table lists the sample numbers of a nematode study",
    what=f"""{osd(44)} (Arabidopsis microarrays): the assay table's extract, labelled-extract, hybridisation and scan names are {geo('GSM360120')} to GSM360131, which in GEO are <i>C. elegans</i> samples belonging to {osd(40)}
    (GSM360125 is “C.elegans_Temperature 15 degrees_3”). The data files attached to OSD-44 are the right ones: all 12 array files are checksum-identical to the study's true source, ArrayExpress E-MTAB-3011.""",
    check=["Open <code>a_OSD-44_transcription-profiling_dna-microarray_affymetrix.txt</code>: “GSM360125” in Hybridization Assay Name. Open that GEO sample."],
    fix=["Replace the four name columns with the names in ArrayExpress E-MTAB-3011 (“Sample N”; “Sample N:biotin” for the labelled extract), matched through the array file names, since NASA's numbering of the twelve samples differs from ArrayExpress for nine of them."],
    conf="<b>High.</b> Metadata only; the data are unaffected.")

add(id="C9", sec="C", studies=[297], origin="nasa_record", title="A sounding-rocket experiment labelled as a parabolic flight",
    what=f"""{osd(297)}: the gravity factor reads “uG by parabolic flight” (11 samples) and “13.5G by parabolic flight” (5 samples). The experiment flew on a sounding rocket:
    the study title and the GEO record ({geo('GSE101299')}) say so, NASA's own flight-programme field reads “TEXUS-49 and TEXUS-51”, the samples are titled “300s microgravity” and “75s hypergravity”, and five minutes of weightlessness cannot come from an aircraft.
    13.5 g is the documented peak of the launch.""",
    check=["Open the study page: read the title and the factor values. Open the GEO series."],
    fix=["In <code>s_OSD-297.txt</code>: “uG by sounding rocket” and “13.5G (maximum) by sounding rocket”."],
    conf="<b>High.</b>")

add(id="C10", sec="C", studies=[428, 434, 436, 450], origin="nasa_record", title="A placeholder where a gravity level belongs",
    what=f"""In {osd(428)}, {osd(434)}, {osd(436)} and {osd(450)} (parabolic-flight plant studies, 44 samples) <code>Factor Value[Altered Gravity]</code> holds the text “Gravity, Altered”, which is the name of the factor type.
    In OSD-436 it is also attached to samples fixed in level flight, which were at 1 g.""",
    check=["Open <code>s_OSD-436.txt</code>; filter the factor: one value on every row, including the rows described as fixed during level flight."],
    fix=["Replace with a descriptive value per sample group, for example “1G by level flight” and “hypergravity and microgravity by parabolic flight”. The authors can supply exact levels."],
    conf="<b>High.</b>")

add(id="C11", sec="C", studies=[758, 759], origin="nasa_record", title="Two-thirds gravity written two ways",
    what=f"""{osd(758)} and {osd(759)} record “0.66G by centrifugation” (6 rows each) where their own description says 0.67 and {osd(1003)}, of the same mission design, records 0.67G.""",
    check=["Filter the Altered Gravity factor in the three sample tables; read the description of OSD-758."],
    fix=["0.66G to 0.67G in both tables."], conf="<b>High.</b> Low consequence.")

add(id="C12", sec="C", studies=[457, 690], origin="nasa_record", title="Two records give the same mice two different substrains",
    what=f"""{osd(457)} records the mice of one JAXA mission as C57BL/6NCrl (192 rows) and {osd(690)} records the same animals as C57BL/6J. OSD-457's own protocol text says “C57BL/6J background”, as does the paper.
    The two substrains differ in a gene that matters for metabolism studies.""",
    check=["Compare <code>Characteristics[Strain]</code> in the two sample tables, then read the protocol text of OSD-457."],
    fix=["We do not propose a value. A genetic test on the reads did not validate and could not settle it. We ask that the depositors confirm the substrain, and that the two records then be made to agree."],
    conf="<b>Certain</b> that the records conflict; <b>undetermined</b> which is right.")

add(id="C13", sec="C", studies=[26, 193, 195, 542], origin="nasa_record", title="Dates and a mission assignment that cannot be right",
    what="Four records carry a date or mission that is inconsistent with the others.",
    evidence=[("table", ["Study", "On record", "Why it cannot be right", "Suggested value"],
               [[osd(26), "Mission SpaceX-5 (January to February 2015); released 1 December 2012", "The data were registered at NCBI in January 2014 (BioProject PRJNA236117, 22 January 2014), a year before the mission flew", "Remove or replace the mission name and its dates"],
                [osd(193), "Submitted 1 August 2012; mission SpaceX-5", "The mission flew in 2015; GEO gives submission in 2017", "Submission date 1 March 2017"],
                [osd(195), "Submitted “16-Oct-20717”", "Typing error", "16-Oct-2017"],
                [osd(542), "Released 8 October 2022", "Earlier than both its submission and its GEO release (18 October 2022)", "The actual release date"]]),
              "OSD-263, OSD-296 and OSD-751 also show release before submission. That probably reflects the date the data first became public elsewhere against the date of submission to the repository; defining the two fields would remove the appearance of an error."],
    check=["Open each study page and read the submission and release dates and the mission."],
    fix=["As in the table."], conf="<b>High</b> for OSD-195 and OSD-542; for OSD-26 and OSD-193 the wrong field is identified from the original deposits.")

add(id="C14", sec="C", studies=[970], origin="nasa_record", title="A column of sample names copied from the sister study, and a spreadsheet named .csv",
    what=f"""{osd(970)} (quantitative PCR, white fat): in the assay table, Extract Name does not match Sample Name in 12 of 16 rows; the column is the animal list of the sister study {osd(969)}.
    The file <code>GLDS-790_RT-PCR_WAT_Ct-values.csv</code> is an Excel workbook, not a text table; its twin in OSD-969 is a real text table. The paper analysed 6 animals per group while 8 are deposited, and nothing marks which were used.""",
    check=["Open the assay table and compare Sample Name (column 1) with Extract Name (column 3). Rename the Ct file to .xlsx and open it."],
    fix=["Set Extract Name equal to Sample Name (12 rows). Rename or convert the file. A note stating which samples the published analysis used."],
    conf="<b>High.</b>")

add(id="C15", sec="C", studies=[952], origin="nasa_record", title="Ten night-time video clips labelled Light",
    what=f"""{osd(952)} (video of mouse habitats): ten flight clips recorded between 02:21 and 03:19 UTC on 26 to 29 October 2014 have <code>Parameter Value[Recording Light Cycle]</code> = Light.
    The habitat lights were on from 06:00 to 18:00 UTC, and the depositors' behaviour table labels the same clips Dark. Across all 177 clips the field is Light before noon and Dark after, so it appears to have been derived from clock time.
    Separately, three clips have a day number one higher in the behaviour table than in the sample table.""",
    check=["In <code>s_OSD-952.txt</code> filter recording times with hour 2 or 3 (written without a leading zero, for example 2:21:39 and 3:19:05) with Light: exactly ten rows. Compare with “Light Cycle Phase” in the behaviour table and with the schedule in the investigation file."],
    fix=["Light to Dark for the ten clips. In the behaviour table, day 23 to 22 for <code>291_11-37-00_1389_Feeder_2</code> and 24 to 23 for <code>292_11-37-00_1389_Feeder_1</code> and <code>_Feeder_2</code>."],
    conf="<b>High</b> on the schedule and two mission papers. The raw video of these clips is not public, so the frames were not viewed.")

add(id="C16", sec="C", studies=[92], origin="nasa_record", title="Two units in one dose column",
    what=f"""{osd(92)}: <code>Factor Value[absorbed radiation dose]</code> holds 10 (centigray) and 2.5 (gray). The unit is given on each row, so the table is not wrong, but the bare numbers invite misreading, and the web service drops the numbers altogether (see E2).
    {osd(74)}, {osd(117)} and {osd(153)} mix units only for the zero-dose controls, which is harmless.""",
    check=["Open the sample table of OSD-92; read the dose column and the unit column beside it."],
    fix=["One unit per column, ideally gray throughout the repository (0, 0.1, 2.5)."], conf="<b>High.</b> Low consequence.")

# ============================================================================ D
add(id="D1", sec="D", studies=[46, 320], origin="nasa_record", title="One experiment entered as two studies",
    what=f"""{osd(46)} and {osd(320)} are the same deposit ({geo('GSE61484')}; 44 Arabidopsis arrays), imported once from ArrayExpress (E-GEOD-61484) and once from GEO. Titles, dates and the 44 sample numbers are the same.
    Neither record mentions the other, and each has its own DOI.""",
    evidence=["The normalised tables are byte-identical once a two-character suffix (“_1”) is removed from the 44 column names of one file.",
              "Three raw array files compared by checksum (GSM1506014, GSM1506040, GSM1506057) are identical."],
    check=["Open both study pages: compare title, source accession (E-GEOD-61484 in OSD-46 and GSE61484 in OSD-320, the same series) and sample numbers (GSM1506014 to GSM1506057 in both)."],
    fix=["Keep both DOIs; mark OSD-320 as a duplicate of OSD-46 and add a cross-reference in each description."], conf="<b>High.</b>")

add(id="D2", sec="D", studies=[218, 219], origin="nasa_record", title="A second experiment entered as two studies",
    what=f"""{osd(218)} and {osd(219)} have the same title, description, source ({geo('GSE95373')}) and sample names, and 32 raw files of identical size, with names that differ only in the study number. Content compared in sampled windows is identical.""",
    check=["Open both study pages and compare; compare the file lists."],
    fix=["Mark one as superseded by the other and add a cross-reference in each."], conf="<b>High.</b> OSD-219 has no processed table, so identity was shown on the raw files.")

add(id="D3", sec="D", studies=[152, 157, 193, 218, 281, 55, 128, 56, 129, 147, 205, 14, 15, 313, 314, 720, 825], origin="nasa_record",
    title="Identical samples in two studies with no cross-reference",
    what="""In each pair below the shared samples are the same data, not merely similar. The reuse is legitimate, and in most cases the original archive declares it.
    NASA's records do not, in any field a tool could read (for OSD-720 and OSD-825 the protocol text mentions it in prose).""",
    evidence=[("table", ["Studies", "Shared samples", "How identity was shown", "Declared in the original archive"],
               [[f"{osd(152)} in {osd(157)}", "50", "all 50 arrays match one to one; 99.8% of normalised values equal; three raw files tested, identical", "yes (“Reanalysis of”)"],
                [f"{osd(193)} and {osd(218)}", "16", "counts identical", "yes"],
                [f"{osd(218)} and {osd(281)}", "16", "14 identical; 2 differ in about 2,200 genes, mostly by one count", "yes"],
                [f"{osd(55)} and {osd(128)}", "24", "same sample records; raw files identical by checksum", "yes"],
                [f"{osd(56)} and {osd(129)}", "10", "same sample records; raw files identical by checksum", "yes"],
                [f"{osd(147)} and {osd(205)}", "10", "raw files identical by checksum", "yes"],
                [f"{osd(14)} and {osd(15)}", "2", "raw files identical by checksum", "yes"],
                [f"{osd(313)} and {osd(314)}", "6", "counts identical", "<b>no</b>"],
                [f"{osd(720)} and {osd(825)}", "20", "checksums identical", "yes; also in NASA's protocol text"]]),
              "For OSD-193, 218 and 281 the raw files have different checksums although the reads inside are identical, so a duplicate check that compares files will not find them."],
    check=["For OSD-313 and OSD-314: compare the columns <code>21H5_WT_RED_Col0_1g_Rep1</code> in the two studies' <code>RSEM_Unnormalized_Counts</code> files. For OSD-193: open GEO sample GSM2516735 and read “Reanalysis of”."],
    fix=["A “shared samples” note in each record naming the other study and the samples, and a mark on the shared rows of the sample tables. No data need be removed."],
    conf="<b>High.</b>")

# ============================================================================ E
add(id="E1", sec="E", studies=[714, 136, 304], origin="nasa_proc", title="Group names lose their punctuation, and sometimes their meaning",
    what=f"""NASA's pipeline passes group names through a function that replaces every character other than a letter, digit, full stop or underscore with a full stop
    (<code>make.names()</code>, <code>dge_deseq2.Rmd</code> lines 118 and 125, repository <a href="https://github.com/nasa/GeneLab_Data_Processing">nasa/GeneLab_Data_Processing</a>, tag NF_RCP_2.0.1, commit 335518184c).
    In {osd(714)} one-sixth gravity, “1/6G”, becomes “1.6G” in the sample table and in the body of the contrasts file. The study's metadata, run sheet and the column names of the differential-expression table keep “1/6G”.""",
    evidence=["Other names changed in meaning: “50,000 pascal” becomes “50.000.pascal” (OSD-136); “Parp1-/- &amp; sham-irradiated &amp; 0 gray” becomes “Parp1......sham.irradiated...0.gray” (OSD-304).",
              "A re-implementation of the rule reproduced 29,038 of 29,062 group names in the repository.",
              "<b>No two groups collide.</b> We checked whether the rule ever merges two different groups into one name, which would be an analytical error: none in 265 contrasts files."],
    check=["Open <code>GLDS-638_rna_seq_SampleTable_GLbulkRNAseq.csv</code>: “1.6G”. Open the run sheet or <code>s_OSD-714.txt</code>: “1/6G”."],
    fix=["Keep the sanitised name as the technical key and add a column with the original label; or publish a lookup table of original and processed names."],
    conf="<b>High.</b> Cosmetic in most studies; misleading for fractions and signs.")

add(id="E2", sec="E", studies=[190, 92, 758, 759, 1003, 771, 457, 478, 20, 36, 46, 55, 56, 107, 124, 127, 140, 157, 159], origin="nasa_service", title="The web service returns less than the downloadable tables contain",
    what="""Anyone who builds on the repository's web service, instead of downloading the metadata files, receives incomplete records without warning.""",
    evidence=["""<b>Spaced column headings.</b> In twelve studies (OSD-20, 36, 46, 55, 56, 107, 124, 127, 140, 157, 159, 190) a heading is written with a space before the bracket, for example
              <code>Characteristics [organism]</code>. The service then omits the field. For """ + osd(190) + """ it returns no sample characteristics at all, including the organism, although the file has them for all 18 samples.""",
              "<b>Missing factor values.</b> In 19 of 49 studies tested, the service omitted between a third and all of the factor values present in the files: the dose numbers of OSD-92 (only the unit survives), the gravity levels of OSD-758, 759 and 1003, the age of OSD-771.",
              "<b>Truncated responses.</b> The records of OSD-457 and OSD-478 came back cut short and unparseable on some attempts and complete on others."],
    check=["Open <code>https://osdr.nasa.gov/osdr/data/osd/meta/190</code>: no sample has a characteristic. Open the downloadable <code>s_OSD-190.txt</code>: the organism column is filled.",
           "Open <code>https://osdr.nasa.gov/osdr/data/osd/meta/92</code> and look at the factor values of the first sample: no number."],
    fix=["Make the converter tolerant of a space before the bracket, or rename the headings; emit numeric factor values; check responses for large studies."],
    conf="<b>High</b> for the twelve studies and OSD-190, which two checks established. The 19 of 49 and the truncated responses come from one check and are offered as leads.")

add(id="E3", sec="E", studies=[588, 758, 759, 514, 577], origin="nasa_proc", title="Old processed tables sit beside the current ones under similar names",
    what=f"""In {osd(588)}, {osd(758)}, {osd(759)}, {osd(514)} and {osd(577)} an earlier generation of sample and results tables remains in the file list, with different group names
    (for example <code>FLT_0.67G</code> and <code>HGC</code> in the old tables, against <code>Space.Flight...0.66G.by.centrifugation</code> and <code>Ground.Control...1G.on.Earth</code> in the current ones), in one case without the statistics columns and in one omitting 8 to 29 of 37 samples.
    The studies' own metadata points to both generations. A script that matches on file name can pick up the wrong one; one of our own checks did.""",
    check=["In the file list of OSD-758 open <code>GLDS-664_rna-seq_SampleTable.csv</code> and <code>GLDS-664_rna_seq_SampleTable_GLbulkRNAseq.csv</code> and compare the group names."],
    fix=["Move earlier generations to an archive folder or tag their names with a version; cite only current files in the metadata."], conf="<b>High.</b>")

add(id="E4", sec="E", studies=[616, 617, 652, 653], origin="convention", title="Ground loading models recorded in the field that elsewhere holds real gravity levels",
    what=f"""In {osd(616)}, {osd(617)}, {osd(652)} and {osd(653)} tail suspension and partial weight bearing are recorded in <code>Factor Value[Altered Gravity]</code> as “0G with hindlimb unloading” and “0.4G with partial weight bearing”
    (459 and 453 samples). The animals were at 1 g. The numbers are the authors' own shorthand, so no value is wrong, but 41 other unloading studies use dedicated factors with no gravity number, and the same field elsewhere holds real levels such as 0.38 g on a centrifuge.
    Anyone building a gravity axis from this field will place 912 ground samples on it.""",
    check=["Open <code>s_OSD-616.txt</code>; filter the Altered Gravity factor; then read <code>Comment[Project Type]</code> in <code>i_Investigation.txt</code> (“Ground Study”)."],
    fix=["A marker that separates real exposure from ground simulation, or the dedicated unloading factors used in the other 41 studies."], conf="<b>High</b> as an inconsistency.")

# ---------------------------------------------------------------------------- verified correct / withdrawn
VERIFIED_OK = [
    ("Direction of every comparison in NASA's standard tables",
     "421 tables from 244 studies, 21,736 comparison columns. In array studies the sign of the log fold change matched the recomputed difference of group means in all of 33.5 million gene values. "
     "In sequencing studies 0.07% differed, which is explained by the model-based estimate. No column was reversed and no table was degenerate. Deliberately flipping a column gave 0% agreement, so the test detects a reversal."),
    ("NASA's processing of the plant study OSD-217", "The read files are distinct, correctly assigned and correctly counted. The fault is six labels in the original deposit (A1)."),
    ("Samples left out of processed tables", "In eleven studies we first thought samples had been dropped without explanation. Each exclusion is explained in the study's protocol text (too many unalignable reads, or a repeat measurement). A per-sample flag in the sample table would make this visible."),
    ("Group names never collide", "The sanitising of group names (E1) never merges two different groups in any of 265 contrasts files."),
    ("The blood study OSD-155", "Recorded sex agrees with the sex genes on 95 of 95 arrays and dose response is monotone in every donor."),
    ("Female animals with no active second X chromosome", "About ten of roughly 1,100 female-labelled mice show a male-like level of Xist with no Y-chromosome genes, in every tissue sequenced. Genes that normally escape X-inactivation sit at about half the female level, which fits a single X chromosome. This is biology, not a labelling error; a flag would help analyses of sex."),
    ("Unusual gravity values in OSD-70", "12 g and 6 g are in the paper."),
    ("Shared samples of OSD-720 and OSD-825", "Declared in the protocol text of both records."),
    ("Comparisons in OSD-188 and OSD-588 with over 80% of genes significant", "The fold changes match the data; the designs compare very different culture or infection states."),
]

WITHDRAWN = [
    ("A cerebellum sample in OSD-563", "First flagged as not cerebellum. Independent re-test: normal cerebellum."),
    ("A soleus sample in OSD-274 said to carry heart (M34)", "No heart-specific transcript above background."),
    ("A heart sample in OSD-580 said to be mostly blood (FY7)", "Blood-rich and a poor library, but clearly heart; within the range for a heart collected without draining."),
    ("Strain names of the first Rodent Research mission (OSD-47 against OSD-489 and OSD-804)", "These are two different groups of mice from two suppliers that share name stems. The records are right."),
    ("Eight video clips near 06:00 UTC in OSD-952", "The lights are on in the frames; the clip times are a few minutes early. The labels are right."),
    ("“1.6G” in the column names of the results table of OSD-714", "The column names keep “1/6G”. The altered form is only in the sample table and the body of the contrasts file (E1)."),
    ("Reference genes in the PCR study OSD-970", "The reference genes do come up about two cycles later in flight samples, which raises the reported fold changes by a factor of about 1.4 to 1.6. This is a question about a published analysis for its authors, not an error in the repository."),
]


# ============================================================================ revision 2 (18 Dec 2026, evening)
# After review: formatting and convention items get their own group (F) so they are not read as analytical
# defects; findings confirmed by the second sex-label check are added; each finding names its evidence files in
# the supplement and states what still needs confirmation from the depositor.

def _get(i):
    return next(f for f in F if f["id"] == i)


def _move(old, new, sec):
    f = _get(old); f["id"] = "~" + new; f["sec"] = sec


for old, new, sec in [("C11", "F3", "F"), ("C16", "F4", "F"), ("E1", "F1", "F"), ("E4", "F2", "F"),
                      ("C12", "C11", "C"), ("C13", "C12", "C"), ("C14", "C13", "C"), ("C15", "C14", "C"),
                      ("E2", "E1", "E"), ("E3", "E2", "E")]:
    _move(old, new, sec)
for f in F:
    f["id"] = f["id"].lstrip("~")

SECTIONS[:] = [s for s in SECTIONS if s[0] != "E"] + [
    ("E", "Tooling: the web service and file management",
     "Two patterns in the repository's own tooling that affect many studies at once. No study's data are wrong because of them, "
     "but a user or a program can receive incomplete or outdated information."),
    ("F", "Conventions and formatting",
     "In this last group no value is wrong. These are conventions and formatting choices that invite misreading or break automatic matching. "
     "We list them separately so they are not mistaken for analytical defects, and offer them as suggestions."),
]
SECTIONS[0] = ("A", SECTIONS[0][1], SECTIONS[0][2])

# ---- text corrections
_f = _get("A7")
_f["fix"][0] = ("Re-run trimming, alignment, counting and differential expression for 571577 from its original file "
                "<code>GLDS-418_rna-seq_MM_GST_PWB40_571577_R1_raw.fastq.gz</code>. Its MD5 checksum is <code>7d6310222a84903a42bd1cba3ac95e19</code> "
                "(32 characters), as listed on line 4 of NASA's own file <code>GLDS-418_rna-seq_raw_md5sum.txt</code>.")
_f = _get("A2")
_f["how"] = _f["how"].replace("The count of 40 arrays was obtained in three separate analyses; a fourth, calling sex from XIST alone, counted 39.",
                              "The count of 40 arrays was obtained in four separate analyses, the last of them array by array from the raw files; one earlier pass that called sex from XIST alone counted 39.")
_f = _get("C12")
_f["evidence"][0][2][2][1] = "Submitted “16-Oct-20717” (the value as it stands in the record)"
_f = _get("D3")
_f["evidence"][0] = ("table", _f["evidence"][0][1], [[f'<span class="nw">{r[0]}</span>'] + r[1:] for r in _f["evidence"][0][2]])
_f = _get("F4")
_f["what"] = _f["what"].replace("(see E2)", "(see E1)")
_f = _get("C6")
_f["title"] = "A mistyped tag number"
_f["what"] = (f"""{osd(478)} (Rodent Research 9): animal F4 carries tag 2C38 on its pre-flight rows and 2C39 on its post-flight rows. The depositor's raw workbook and OSD-583 give only 2C38.""")
_f["fix"] = ["Rows <code>F4_LH_Post</code> and <code>F4_LF_Post</code>: 2C39 to 2C38 (also in <code>LSDS-34_Gait_willeyTRANSFORMED.csv</code>)."]
VERIFIED_OK[3] = ("Group names never collide", "The sanitising of group names (F1) never merges two different groups in any of 265 contrasts files.")
WITHDRAWN[5] = (WITHDRAWN[5][0], "The column names keep “1/6G”. The altered form is only in the sample table and the body of the contrasts file (F1).")
WITHDRAWN.append(("An array in OSD-148 (GSM1036010) said to contradict its recorded sex",
                  "The female-specific transcript is absent, but so are the Y-chromosome genes. The array is anomalous, not mislabelled; no correction is justified."))

# ---- B6 widened by the second check
_f = _get("B6")
_f["title"] = "Three samples contain RNA of both sexes"
_f["studies"] = [240, 566]
_f["what"] = (f"""{osd(240)}: <code>Mmus_BAL-TAL_DSKN_FLT_Rep8_F8</code> is recorded female and is female by Xist, but also expresses Y-chromosome genes at about 17% of the male level (15 to 30% male RNA by two methods).
    Every other library of OSD-240 and its sister study OSD-241 read from the same lane is female, and carry-over between libraries moves far less than this. {osd(566)} (adrenal gland): samples 1 (recorded female) and 8 (recorded male)
    each express both Xist and Y-chromosome genes; every other sample of the study expresses exactly one of the two.""")
_f["evidence"] = ["OSD-240: in the raw count table Ddx3y (ENSMUSG00000069045) and Kdm5d (ENSMUSG00000056673) read 502 and 307 in F8, against 0 to 2 and 1 to 9 in every other column.",
                  ("table", ["OSD-566 sample", "Recorded", "Xist, counts per million", "Y genes (sum of four), counts per million", "Reading"],
                   [["1", "Female", "203", "210", "mixture, mostly male material"], ["8", "Male", "421", "112", "mixture, about half female"],
                    ["2 and 3 (female controls)", "Female", "929 and 1,108", "0", "female"], ["4 and 9 (male controls)", "Male", "0.1 and 0.4", "292 and 266", "male"]]),
                  "In OSD-566 the same pattern is present in the raw reads, so it arose before sequencing."]
_f["check"] = ["OSD-240: open <code>GLDS-240_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv</code> and read the two rows named above.",
               "OSD-566: in <code>GLDS-567_rna_seq_Normalized_Counts_GLbulkRNAseq.csv</code> look up Xist (ENSMUSG00000086503) and Ddx3y (ENSMUSG00000069045) in the columns named 1 and 8: both are expressed there; in every other column one of the two is high and the other under about 25."]
_f["fix"] = ["A quality note on the three samples: “RNA contains both male and female material”. No change to the recorded sex. Analyses that use sex as a factor should exclude them."]
_f["conf"] = "<b>High</b> for OSD-566 (processed counts and raw reads). <b>Medium to high</b> for OSD-240, where a check on the raw reads was inconclusive."

# ---- new findings from the second sex-label check
add(id="C15", sec="C", studies=[539, 516, 160], origin="deposit", title="Recorded sex contradicted by the sex genes in three further studies",
    what=f"""Beyond the blood study of finding A2, a scan of every study with a recorded sex found six samples in three studies whose record contradicts their own sex genes.
    Each was confirmed a second time from the raw data.""",
    evidence=[("table", ["Study", "Samples", "Recorded", "What the data show", "Proposed action"],
               [[osd(539), "Donor 4: GSM6238903, GSM6238904, GSM6238905 (three replicates)", "Female",
                 "Male. Y-gene total 394 to 457 per million and XIST at 0 to 0.23, like the three male donors (361 to 465; 0 to 0.18). The two female donors read 0 to 0.14 and 154 to 401. Raw reads agree. The paper and deposit state three male and three female donors; the data hold four male and two female.",
                 "Sex to Male, with a note; authors to say which donor this is"],
                [osd(516), "367477 and 367478 (Source Name 79 and 80)", "Male (donor M2)",
                 "Female. XIST 23.3 and 14.2 per million with Y genes at 0.2 and 0.1; no Y-gene read in about 126,000 raw reads each, where male samples have 22 and 25.",
                 "Sex to Female; donor probably F2, to be confirmed by the authors"],
                [osd(160), "GSM1499565 (<code>…_4T1-Tumor_shamIR_IsoCTRL_Rep1</code>)", "Female",
                 "Male-like. In NASA's processed table (log2 scale) the Y gene Ddx3y reads 8.9, against 9.5 to 10.1 in male controls and 3.1 to 3.7 in the other eleven tumours; Xist reads 6.4, against 10.8 to 11.9 in the other eleven, which are all clearly female. The original array files agree.",
                 "A flag; the correct value is not knowable from public data"]])],
    check=["OSD-539: in <code>GLDS-539_rna_seq_Normalized_Counts_GLbulkRNAseq.csv</code> find XIST (ENSG00000229807) and RPS4Y1 (ENSG00000129824). Columns GSM6238903 to GSM6238905 look like the male donors' columns; <code>s_OSD-539.txt</code> says Female.",
           "OSD-516: the same two genes in columns 367477 and 367478 of <code>GLDS-516_rna_seq_Normalized_Counts_GLbulkRNAseq.csv</code>.",
           "OSD-160: in <code>GLDS-160_array_normalized_expression_probeset_GLmicroarray.csv</code> filter Xist (1436936_s_at) and Ddx3y (1426438_at). The named column reads 6.4 and 8.9; every other column reads 10.8 to 11.9 and 3.1 to 3.7."],
    fix=["As in the table. For OSD-539 and OSD-516 the run sheet, sample table and comparison groups that use sex or donor follow from the same field.",
         "For OSD-539 and OSD-160 the same labels are in the GEO deposit (GSE206008 and GSE61208); OSD-516 was deposited with NASA directly. The laboratories should be told in all three cases."],
    conf="<b>High</b> that the six samples contradict their record (processed data and raw data agree). Which donor or animal each sample really is can only come from the laboratories.",
    pending="Donor identity for OSD-539 and OSD-516, and the specimen behind the OSD-160 array, need confirmation from the depositing laboratories.")

add(id="F5", sec="F", studies=[478, 513, 515, 463, 464, 512, 525], origin="nasa_record", title="Leading zeros lost from animal tag numbers",
    what="""Four-character animal tags that begin with a zero have lost it in seven studies: OSD-478 (4 rows), 513 (3), 515 (3), 463, 464, 512 and 525 (2 each). For example 0162 appears as 162 and 0777 as 777.
    No animal is misidentified, but automatic matching of the same animal across studies fails on these rows.""",
    check=["Compare the tag column for animal RR-23_V1 in <code>s_OSD-463.txt</code> (162) and in <code>s_OSD-576.txt</code> (0162)."],
    fix=["Store tags as four-character text in all studies."], conf="<b>High.</b> Formatting only.")

add(id="F6", sec="F", studies=[432], origin="deposit", title="A study with both sexes records no sex",
    what=f"""{osd(432)} (thymic lymphomas, 40 arrays; GEO {geo('GSE71975')}) records no sex in NASA's record, in the original deposit or in the paper. By Xist and Y-chromosome genes the arrays split cleanly into 20 female-like and 20 male-like, with none in between.
    More generally, 33 studies record sex only as an experimental factor and not as a sample characteristic, so tools that read only the characteristic find no sex.""",
    check=["Open <code>s_OSD-432.txt</code>: there is no sex column. In the GEO series matrix compare the Xist probe A_52_P113537 and the Ddx3y probe A_51_P402994 across the 40 arrays: two groups of 20."],
    fix=["A note that sex was not recorded by the submitters, with the inferred values offered as inferred; the authors could supply the true values. A per-array list is in the repository."],
    conf="<b>High</b> for the split. The inferred values are not authoritative.")

# ---- what still needs confirmation from outside (shown as its own line in the finding)
_get("A1")["pending"] = "Which of the six leaf libraries are flight and which are ground (the organ of every library is established). We ask that the depositing laboratory confirm before the record is changed."
_get("A2")["pending"] = "Whether the 6-hour and 24-hour labels are also exchanged for 44 arrays, and the donor (age) of each array. Both are hypotheses until the depositing laboratory supplies its barcode sheet; our proposed relabelling gives both readings and should be treated as a proposal."
_get("C4")["pending"] = "The correct identifiers, from the animal archive's own record."
_get("C11")["pending"] = "The substrain itself. We establish only that the two records conflict and that one contradicts its own protocol text; we propose no value."
_get("A3")["pending"] = "What tissue the ten samples contain, if the laboratory's dissection records can say."
_get("A8")["pending"] = "Which form of correction the authors prefer (flip the values, or restate the direction)."

# ---- evidence files in the supplement, per finding
EV = {
 "A1": "v4_plant_root_leaf/claims/V4-A.md to V4-D.md; x3_samples_second_check/claims/X3-A.md; lead_checks/04_osd217_organs.*, 05_osd217_counts.*",
 "A2": "v1_blood_labels/claims/V1-A.md to V1-E.md; v1_blood_labels/proposed_relabelling.csv; x1_sex_second_check/claims/X1-J.md",
 "A3": "v2_tissue_identity/claims/V2-B.md; x2_tissue_second_check/claims/X2-F.md, X2-G.md; report_build/thymus_markers_OSD-244.csv",
 "A4": "v2_tissue_identity/claims/V2-E.md; x2_tissue_second_check/claims/X2-F.md, X2-H.md; report_build/thymus_markers_OSD-515.csv",
 "A5": "v2_tissue_identity/claims/V2-A.md; x2_tissue_second_check/claims/X2-I.md",
 "A6": "v6_identifiers/claims/V6-D.md; x4_fields_second_check/claims/X4-D.md",
 "A7": "x3_samples_second_check/claims/X3-D.md",
 "A8": "v8_crew_file_video_qpcr/claims/V8-A.md, V8-B.md; x4_fields_second_check/claims/X4-M.md",
 "A9": "x3_samples_second_check/claims/X3-G.md",
 "B1": "v2_tissue_identity/claims/V2-C.md; x2_tissue_second_check/claims/X2-A.md",
 "B2": "v2_tissue_identity/claims/V2-D.md; x2_tissue_second_check/claims/X2-B.md",
 "B3": "v2_tissue_identity/claims/V2-D.md; x2_tissue_second_check/claims/X2-B.md, X2-C.md",
 "B4": "v2_tissue_identity/claims/V2-E.md",
 "B5": "v2_tissue_identity/summary.md; x2_tissue_second_check/claims/X2-E.md",
 "B6": "v3_sex_labels/claims/V3-C.md; x1_sex_second_check/claims/X1-F.md",
 "C1": "v6_identifiers/claims/V6-A.md; v6_identifiers/osd665_corrected_columns.csv; lead_checks/03_osd665_shift.*",
 "C2": "v6_identifiers/summary.md; x4_fields_second_check/claims/X4-A.md",
 "C3": "v6_identifiers/summary.md; x4_fields_second_check/claims/X4-C.md",
 "C4": "v6_identifiers/summary.md; x4_fields_second_check/claims/X4-B.md",
 "C5": "v6_identifiers/claims/V6-B.md; x4_fields_second_check/claims/X4-F.md",
 "C6": "v6_identifiers/claims/V6-B.md; x4_fields_second_check/claims/X4-F.md",
 "C7": "v4_plant_root_leaf/claims/NEW-1_OSD-416_root_samples_labelled_leaf.md; x3_samples_second_check/claims/X3-B.md",
 "C8": "x3_samples_second_check/claims/X3-C.md",
 "C9": "v7_metadata_values/claims/V7-B.md; x4_fields_second_check/claims/X4-H.md",
 "C10": "v7_metadata_values/claims/V7-D.md",
 "C11": "v6_identifiers/claims/V6-C.md; x4_fields_second_check/claims/X4-E.md",
 "C12": "v7_metadata_values/claims/V7-F.md; v7_metadata_values/date_problems.csv; x4_fields_second_check/claims/X4-G.md",
 "C13": "v8_crew_file_video_qpcr/claims/V8-D.md; x4_fields_second_check/claims/X4-L.md",
 "C14": "v8_crew_file_video_qpcr/claims/V8-C.md; x4_fields_second_check/claims/X4-N.md",
 "C15": "v3_sex_labels/claims/V3-A.md, V3-D.md; v3_sex_labels/sex_calls.csv; x1_sex_second_check/claims/X1-B.md, X1-C.md, X1-D.md",
 "D1": "v5_duplicates/claims/V5-A.md; lead_checks/01_live_records.*",
 "D2": "v5_duplicates/duplicate_scan.csv; x3_samples_second_check/claims/X3-E.md",
 "D3": "v5_duplicates/claims/V5-B.md to V5-D.md; v5_duplicates/duplicate_scan.csv; x3_samples_second_check/claims/X3-F.md",
 "E1": "v7_metadata_values/claims/V7-G.md; x4_fields_second_check/claims/X4-J.md, X4-I.md; x4_fields_second_check/summary.md",
 "E2": "v7_metadata_values/summary.md; x3_samples_second_check/claims/X3-H.md",
 "F1": "v7_metadata_values/claims/V7-A.md; v7_metadata_values/name_damage.csv; lead_checks/02_osd714_osd665.*",
 "F2": "v7_metadata_values/claims/V7-C.md; v7_metadata_values/gravity_factor_values.csv",
 "F3": "v7_metadata_values/summary.md; x4_fields_second_check/claims/X4-K.md",
 "F4": "v7_metadata_values/claims/V7-E.md; v7_metadata_values/unit_problems.csv; x4_fields_second_check/claims/X4-I.md",
 "F5": "v6_identifiers/claims/V6-B.md; v6_identifiers/identifier_conflicts.csv; lead_checks/03_osd665_shift.*",
 "F6": "v3_sex_labels/claims/V3-E.md; x1_sex_second_check/claims/X1-H.md",
}
for f in F:
    f["ev"] = EV[f["id"]]

KIND = {"A": "Changes a published result", "B": "Sample to be flagged", "C": "Record value to correct", "D": "Cross-reference to add",
        "E": "Tooling", "F": "Convention or formatting"}
_order = "ABCDEF"
F.sort(key=lambda f: (_order.index(f["sec"]), int(f["id"][1:])))

KIND_SHORT = {"A": "Result", "B": "Sample", "C": "Record", "D": "Cross-reference", "E": "Tooling", "F": "Convention"}
ORIGIN_SHORT = {"deposit": "Original deposit", "lab": "Sample as collected", "nasa_record": "NASA record", "nasa_proc": "NASA processing",
                "nasa_service": "NASA web service", "convention": "Convention"}


# ============================================================================ revision 3: OSD-719 settled
add(id="A10", sec="A", studies=[719], origin="nasa_proc",
    title="The run sheet assigns raw files to the wrong samples, so eight columns hold another sample's data",
    effect="Sex is wrong for four processed columns and radiation group for four; the comparison tables use mixed groups",
    what=f"""{osd(719)} (mouse blood, mixed-field radiation against sham, both sexes, 12 samples; files named GLDS-641). NASA publishes two tables that say which raw read file belongs to which sample:
    the assay table of the study's metadata, and the run sheet that drives the processing. For eight of the twelve samples they name different files.
    The processed tables follow the run sheet; the samples' own sex genes follow the assay table. Each of those eight columns therefore carries the data of a different sample.""",
    evidence=[("table", ["Sample", "Recorded group", "Raw file in the assay table", "Raw file in the run sheet", "Whose data the processed column holds"],
               [["10, 11, 12", "Female, irradiated", "D32_S9, D36_S10, D48_S6", "the same", "its own"],
                ["15", "Male, irradiated", "D42_S2", "the same", "its own (see the note on sample 15)"],
                ["<b>16</b>", "Male, irradiated", "D56_S3", "<b>D29_S11</b>", "sample 18 (female, sham)"],
                ["<b>17</b>", "Male, irradiated", "D60_S4", "<b>D33_S7</b>", "sample 19 (female, sham)"],
                ["<b>18</b>", "Female, sham", "D29_S11", "<b>D45_S8</b>", "sample 20 (female, sham)"],
                ["<b>19</b>", "Female, sham", "D33_S7", "<b>D65_S5</b>", "sample 23 (male, sham)"],
                ["<b>20</b>", "Female, sham", "D45_S8", "<b>D73_S1</b>", "sample 24 (male, sham)"],
                ["<b>22</b>", "Male, sham", "D57_S12", "<b>D56_S3</b>", "sample 16 (male, irradiated)"],
                ["<b>23</b>", "Male, sham", "D65_S5", "<b>D60_S4</b>", "sample 17 (male, irradiated)"],
                ["<b>24</b>", "Male, sham", "D73_S1", "<b>D57_S12</b>", "sample 22 (male, sham)"]]),
              """<b>The processing used the run sheet.</b> NASA's trimming reports give the number of reads behind each processed sample, and NASA's file list gives the size of each raw file.
              With the run sheet's assignment, bytes per read are nearly constant across the twelve samples (38.9 to 45.8; spread 4%). With the assay table's assignment they range from 31.5 to 70.5 (spread 25%).
              For example the processed sample 17 has 40,409,724 reads; the file the assay table gives it is 1.27 GB, while the file the run sheet gives it is 1.81 GB.""",
              """<b>The samples' own sex genes side with the assay table.</b> In the processed tables, columns 16 and 17 (recorded male) express Xist at 1,540 and 110 per million with no Y-chromosome genes,
              and columns 19 and 20 (recorded female) express Y genes at 120 and 95 with Xist at 0.2. In the raw files that the assay table assigns to 16 and 17 there are Y-chromosome reads and no Xist; in the file it assigns to 20, Xist reads and no Y.
              With the assay table's assignment, all eight samples agree with their recorded sex.""",
              """<b>Consequence.</b> As processed, the “male, irradiated” group contains two female sham animals, and the “male, sham” group contains two irradiated animals.
              Every comparison of irradiated with sham, and every comparison by sex, in <code>GLDS-641_rna_seq_differential_expression_GLbulkRNAseq.csv</code> uses mixed groups.""",
              """<b>A separate point, sample 15.</b> Both tables give it the same file, and that file is female by Xist and by the absence of Y reads (processed and raw), while the record says male.
              After the columns are put right, the irradiated group would hold four females and two males where the design has three of each."""],
    how="""A scan of recorded sex against sex genes first flagged five columns. A second, blind check tested the raw reads, found that the files carry the recorded sex, and proposed that the processed columns had been re-associated.
    We then compared NASA's two tables line by line, which identifies the cause, and tested it with NASA's own read counts and file sizes.""",
    alt="""<b>Wrong sex labels?</b> That was the first reading; the raw files contradict it for four of the five columns. <b>A fault in the assay table instead of the run sheet?</b> Then the processed columns would be correctly labelled, and samples 16, 17, 19 and 20 would contradict their recorded sex, as sample 15 does; with the assay table everything but sample 15 is consistent.""",
    check=["Open <code>GLDS-641_rna_seq_bulkRNASeq_v2_runsheet.csv</code> and read the column <code>read1_path</code> for samples 16 to 24.",
           "Open the assay table <code>a_OSD-719_transcription-profiling_rna-sequencing-(rna-seq)_illumina.txt</code> from the metadata archive and read Raw Data File for the same samples. Eight differ.",
           "In <code>GLDS-641_rna_seq_Normalized_Counts_GLbulkRNAseq.csv</code> look up Xist (ENSMUSG00000086503) and Ddx3y (ENSMUSG00000069045): columns 16 and 17 are female-like, 19 and 20 male-like, against the recorded sex."],
    fix=["Correct the run sheet so that each sample has the raw file the assay table gives it, and re-run the processing; or, equivalently, relabel the eight processed columns (16 holds sample 18, 17 holds 19, 18 holds 20, 19 holds 23, 20 holds 24, 22 holds 16, 23 holds 17, 24 holds 22) and recompute everything that depends on groups: the sample table, contrasts and differential-expression tables, including the ribosomal-RNA-removed versions.",
         "Until then, a notice on the study that its comparison tables use mixed groups.",
         "Ask the depositing laboratory about sample 15."],
    conf="""<b>High</b> that the two tables disagree (it can be read off them) and that the processing followed the run sheet (NASA's own read counts and file sizes). <b>High</b> that the assay table is the correct one, from the sex genes of eight samples; the depositor's sample sheet would make it certain.""",
    pending="Confirmation, from the depositor's own sample sheet, that the assay table's assignment of files is the right one; and the sex or identity of sample 15.")
_get("A10")["ev"] = "v3_sex_labels/claims/V3-A.md; x1_sex_second_check/claims/X1-A.md; lead_checks/06_osd719_columns.*"
F.sort(key=lambda f: (_order.index(f["sec"]), int(f["id"][1:])))
SECTIONS[0] = ("A", SECTIONS[0][1], "In these ten cases a published table in the repository gives a different answer from the one the data support. "
               "They are the findings we would ask to be looked at first.")
