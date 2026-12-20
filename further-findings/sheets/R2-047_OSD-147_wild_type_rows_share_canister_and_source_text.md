# R2-047, Wild-type rows: canister-position wrong on 6 of 10, source text on 8, tissue text on 10

*Finding R2-047 of the second report (dated 20 December 2026). It is not in the first report. Status after testing: **stands**.*

| | |
|---|---|
| Public id | R2-047 |
| Working id (needed only to find the evidence files) | TP11 |
| Studies | [OSD-147](https://osdr.nasa.gov/bio/repo/data/studies/OSD-147) |
| Seriousness | 2 |
| Where the error is | NASA's record |
| What is built on it | no NASA processed table |
| Script on the live record | [OSD-147_wild_type_rows_share_canister_and_source_text.py](../../verification-kit/OSD-147_wild_type_rows_share_canister_and_source_text.py) |
| Evidence sheets | [TP11.md](../evidence/third-batch/plants/claims/TP11.md), [LP19.md](../evidence/label-reading/verification_P/claims/LP19.md) |

## What is wrong

In NASA's sample table for OSD-147, all ten wild-type rows carry the canister and source description of the first wild-type flight row (FA1) and the tissue-source text of the ARG1-knockout rows (ARG1: Altered response to gravity-1). 'Parameter Value[Canister and Position]' is 'A1' on all ten, though six of these samples came from BRIC A PDFU-2, BRIC B PDFU-1 or BRIC B PDFU-2 (BRIC: Biological Research in Canisters; PDFU: Petri Dish Fixation Unit); 'Comment[Source description]' reads 'space_flown' and 'Dragon,ISS; BRIC-A PDFU-1' on all ten, including the five ground controls, and is right only for FA1 and FA1.2; and 'Comment[Sample description]' says all ten were derived from the ARG1 knockout line. GEO and NASA's own Original Submitted Sample Names give each sample's own canister, and GEO gives the wild-type tissue source.

## Where

Study OSD-147, sample table s_OSD-147.txt, columns 'Parameter Value[Canister and Position]', 'Comment[Source description]' and 'Comment[Sample description]'; the 10 wild-type rows of 18 (Source Names FA1, FA1.2, FA2, FB1, FB2, GCA1, GCA1.2, GCA2, GCB1, GCB2; Sample Names Atha_Col-0_HypocotylCC_WT_FLT_Rep1 to Rep5 and Atha_Col-0_HypocotylCC_WT_GC_Rep1 to Rep5; GEO GSM2152569 to GSM2152578). Of these 10 wild-type rows, 'Parameter Value[Canister and Position]' is wrong on 6 (FA2, FB1, FB2, GCA2, GCB1, GCB2), 'Comment[Source description]' on 8 (all except FA1 and FA1.2) and 'Comment[Sample description]' on 10; the 8 ARG1-knockout rows are right in all three columns.

## What NASA's record says

On all ten wild-type rows: Parameter Value[Canister and Position] 'A1'; Comment[Source description] 'wildtype_space_flown_solid media plates; BRIC-17; Dragon,ISS; BRIC-A PDFU-1'; Comment[Sample description] 'tissue source: derived from hypocotyls of SALK_024542C plants (ARG1 T-DNA insertion knockout plants)'. The same rows' Comment[Original Submitted Sample Name] names the canister, for example 'FLIGHT BRIC B PDFU-1 303 WT' (FB1) and 'GROUND BRIC B PDFU-2 340 WT' (GCB2). On the eight ARG1-knockout rows the canister follows the PDFU in the name (for example 'A3' for 'FLIGHT BRIC A PDFU-3 305 ARG1 KO Rep1').

## What the independent source says

GEO series GSE81442, records GSM2152569 to GSM2152578, read on 19 December 2026 (UTC) (the same ten records are also listed in series GSE95388, the HSFA2-knockout series of OSD-205; a GEO sample can belong to more than one series), matched to NASA's rows through the accession in each row's raw file name: titles include 'FLIGHT BRIC A PDFU-2 302 WT' (GSM2152571), 'FLIGHT BRIC B PDFU-1 303 WT' (GSM2152572), 'FLIGHT BRIC B PDFU-2 304 WT' (GSM2152573), 'GROUND BRIC A PDFU-2 332 WT' (GSM2152576), 'GROUND BRIC B PDFU-1 339 WT' (GSM2152577) and 'GROUND BRIC B PDFU-2 340 WT' (GSM2152578). The five ground controls' source names read 'wildtype_ground_control_solid media plates; BRIC-17; OES chamber:' followed by their own PDFU (for example 'BRIC-A PDFU-1' for GSM2152574). All ten records have 'tissue source: derived from hypocotyls of WT plant'.

## Where the error is, in our judgement

**NASA's record.**

Basis: NASA's own files contradict each other.

**Basis note.** On the same rows, NASA's own Comment[Original Submitted Sample Name] names each sample's BRIC, PDFU and whether it flew, and NASA's Factor Value[Genotype] is 'Wild Type'; GEO agrees with both.

## How we know

GEO and NASA's own Original Submitted Sample Names agree with each other on every wild-type row, and the eight knockout rows in the same table agree with GEO in all three fields; only the wild-type rows differ, each repeating one value.

## What is built on it

No NASA processed table uses this value. The groups in the SampleTable file GLDS-147_array_SampleTable.csv follow Factor Value[Genotype] and Factor Value[Spaceflight], which are right. Anyone who models a canister or position effect from Parameter Value[Canister and Position] would give six samples the wrong canister or position.

## Tests

| Test | Result |
|---|---|
| First check | Confirmed: of the 10 wild-type rows, the canister and position differ from the GEO title on 6, the source description on 8 and the tissue source on 10; the 8 knockout rows agree with GEO in all three fields. |
| Blind check | A separate run of the tool, asked to compare these three fields of the wild-type rows with GEO and not told what we had found, reported the same rows (canister 6 of 10, source description 8 of 10, tissue source 10 of 10) and the same corrected values. |
| Defence review | Stands. 6 of 10 canister values contradict the same row's Original Submitted Sample Name. The defence review's objection: these are not factors, and the groups are unaffected. |
| Script on the live record | Run on 20 December 2026 (UTC) against NASA's live service: all 10 wild-type rows share canister 'A1', and the 5 wild-type ground rows carry the flown sample's source description. Finding reproduced. |

## Limits

None.

## Check it yourself

1. Open s_OSD-147.txt from the OSD-147 metadata archive and filter Factor Value[Genotype] = 'Wild Type': Parameter Value[Canister and Position] reads 'A1' on all ten rows, while Comment[Original Submitted Sample Name] reads, for example, 'GROUND BRIC B PDFU-2 340 WT' on GCB2.
2. On the same ten rows, Comment[Sample description] names the ARG1 knockout line (SALK_024542C), and Comment[Source description] reads 'space_flown' and 'Dragon,ISS' on the five ground-control rows.
3. In GEO (www.ncbi.nlm.nih.gov/geo), open sample GSM2152578: title 'GROUND BRIC B PDFU-2 340 WT', source 'wildtype_ground_control_solid media plates; BRIC-17; OES chamber: BRIC-B PDFU-2', 'tissue source: derived from hypocotyls of WT plant'.

## Correction requested

In s_OSD-147.txt, on wild-type rows named here by Source Name: column 'Parameter Value[Canister and Position]', present value 'A1', to 'A2' for FA2 and GCA2, 'B1' for FB1 and GCB1, 'B2' for FB2 and GCB2. Column 'Comment[Source description]', present value 'wildtype_space_flown_solid media plates; BRIC-17; Dragon,ISS; BRIC-A PDFU-1', to the GEO source name of the same sample, for FB1 and FB2 in the word order of the other flight rows: FA2 (GSM2152571) 'wildtype_space_flown_solid media plates; BRIC-17; Dragon,ISS; BRIC-A PDFU-2'; FB1 (GSM2152572) 'wildtype_space_flown_solid media plates; BRIC-17; Dragon,ISS; BRIC-B PDFU-1' and FB2 (GSM2152573) 'wildtype_space_flown_solid media plates; BRIC-17; Dragon,ISS; BRIC-B PDFU-2' (GEO writes these two 'wildtype_solid media plates; BRIC-17; Dragon,ISS; BRIC-B PDFU-1space_flown_' and 'wildtype_solid media plates; BRIC-17; Dragon,ISS; BRIC-B PDFU-2space_flown_', as written); GCA1 and GCA1.2 (GSM2152574, GSM2152575) 'wildtype_ground_control_solid media plates; BRIC-17; OES chamber: BRIC-A PDFU-1'; GCA2 (GSM2152576) 'wildtype_ground_control_solid media plates; BRIC-17; OES chamber: BRIC-A PDFU-2'; GCB1 (GSM2152577) 'wildtype_ground_control_solid media plates; BRIC-17; OES chamber: BRIC-B PDFU-1'; GCB2 (GSM2152578) 'wildtype_ground_control_solid media plates; BRIC-17; OES chamber: BRIC-B PDFU-2'. Column 'Comment[Sample description]', present value 'tissue source: derived from hypocotyls of SALK_024542C plants (ARG1 T-DNA insertion knockout plants)', to 'tissue source: derived from hypocotyls of WT plant' on all ten wild-type rows. No processed table needs to be regenerated.

## Open for the depositing laboratory

Nothing.

## Script and evidence

Script on the live record: [OSD-147_wild_type_rows_share_canister_and_source_text.py](../../verification-kit/OSD-147_wild_type_rows_share_canister_and_source_text.py). Evidence sheets: [TP11.md](../evidence/third-batch/plants/claims/TP11.md), [LP19.md](../evidence/label-reading/verification_P/claims/LP19.md).

---

The analysis was carried out with Argus (argus.obvix.io), an AI-assisted research tool. Each entry of seriousness 1 or 2 was written from NASA's files and the archive records by one run of the tool and then checked statement by statement against them by a separate run, before release. Each such entry gives a check that a person can do without it. Tests and limits: [how-it-was-tested/METHODS.md](../../how-it-was-tested/METHODS.md). Contact: Karan Prasad, connect@obvix.io.
