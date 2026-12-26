<!-- task_key=otc_expansion:natural_enzyme_modulators_food:w6 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 11: `natural_enzyme_modulators_food` (Wave 6)

## 1. Scope & Verification Gates
This Wave 6 dossier curates **15 non-redundant, lesser-explored GRAS flavor/aroma & edible botanical enzyme modulators** (9 FEMA-GRAS flavoring agents + 6 dietary spice/tea/oil bioactives) for Wave 7+ screening. Every entry was live-verified via NCBI PubChem (`pccompound` `esearch`/`esummary` by CAS; single neutral parent, zero isotopes) and cross-checked against ChEMBL REST records (`MW`, `RotB`, SMILES, `CHEMBL` IDs).

- **Filters:** 15/15 meet `MW` 180–560 (`192.17–372.40` Da), `RotB <= 9` (`0–7`), organic `{C,H,N,O}` only. `6-Paradol` (CID `94378`, FEMA 4665) was **dropped** (`RotB = 10`).
- **Exclusions:** Zero industrial dyes/colorants (C.I./FD&C/D&C; no curcumin, crocin, geniposide, carotenoids, anthocyanins), zero plasticizers/packaging additives (benzyl benzoate excluded), zero heavy metals, and zero Wave 1–5 staples (quercetin, resveratrol, EGCG, apigenin, luteolin, berberine, piperine, sulforaphane, NMN/NR, spermidine).
- **PAINS Audit:** `0` catechols, pyrogallols, quinones, chalcones, rhodanines, azo, hydrazone, nitro, Mannich, or halide motifs (`RDKit` unavailable; verified via ChEMBL alert lookup + manual SMILES inspection). Soft caveats: `Nootkatone` (hindered enone), `Spilanthol` (dienamide), `Sesamin` (methylenedioxyphenyl MBI), `Scopoletin` (coumarin).

## 2. Curated Compound Registry

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :---: | :--- | :--- | :--- |
| Sclareolide | 929262 | `C[C@]12CCCC([C@@H]1CC[C@@]3([C@@H]2CC(=O)O3)C)(C)C` | Clary sage; FEMA 3794 | MW 250.38, RotB 0, XLogP 4.3, TPSA 26.3; lipophilic lactone, low aq. solubility; human oral F% unmapped. |
| Nootkatone | 1268142 | `C[C@@H]1CC(=O)C=C2[C@]1(C[C@@H](CC2)C(=C)C)C` | Grapefruit peel; FEMA 3166/4941 | MW 218.33, RotB 1, XLogP 3.9, TPSA 17.1; low rat oral F% (PMID:34162012); beta-CD boosts delivery (PMID:43093475). |
| (+)-Cedrol | 65575 | `C[C@@H]1CC[C@@H]2[C@]13CC[C@@]([C@H](C3)C2(C)C)(C)O` | Cedarwood/juniper; FEMA 4503 | MW 222.37, RotB 0, XLogP 3.9, TPSA 20.2; Form I polymorph aids dissolution (PMID:30852303); oral F% unmapped. |
| (-)-alpha-Bisabolol | 442343 | `CC1=CC[C@H](CC1)[C@](C)(CCC=C(C)C)O` | Chamomile; FEMA 4666 | MW 222.37, RotB 4, XLogP 3.8, TPSA 20.2; poor free-oil lung exposure vs lipid nanocapsules (PMID:28684908). |
| Zingerone | 31211 | `CC(=O)CCC1=CC(=C(C=C1)O)OC` | Cooked ginger; FEMA 3124 | MW 194.23, RotB 4, XLogP 0.8, TPSA 46.5; rat F < 2% (30 mg/kg) via glucuronidation (PMID:38904001); SMEDDS 7.63x F (PMID:33610568). |
| Homoeriodictyol | 73635 | `COC1=C(C=CC(=C1)[C@@H]2CC(=O)C3=C(C=C(C=C3O2)O)O)O` | Yerba Santa; FEMA 4228 (Na) | MW 302.28, RotB 2, XLogP 2.4, TPSA 96.2; chiral (-)-(S) rat PK, phase-II conjugates (PMID:21384439); oral TAS2R (PMID:42230681). |
| Spilanthol | 5353001 | `C/C=C/C=C\CC/C=C/C(=O)NCC(C)C` | Jambu/*A. oleracea*; FEMA 4668 | MW 221.34, RotB 7, XLogP 3.6, TPSA 29.1; Kp,aq 3.31e-3 cm/h (PMID:19808085); 60d oral rat safe 100 mg/kg extract (PMID:37159592). |
| Methyl jasmonate | 5281929 | `CC/C=C\C[C@@H]1[C@H](CCC1=O)CC(=O)OC` | Jasmine tea; FEMA 3410 | MW 224.30, RotB 6, XLogP 1.9, TPSA 43.4; volatile ester cleaved by esterases; human oral PK unmapped. |
| trans,trans-Farnesol | 445070 | `CC(=CCC/C(=C/CC/C(=C/CO)/C)/C)C` | Citrus/neroli oil; FEMA 2478 | MW 222.37, RotB 7, XLogP 4.8, TPSA 20.2; highly lipophilic, low aq. solubility, strong hepatic/tissue partitioning. |
| Sinensetin | 145659 | `COC1=C(C=C(C=C1)C2=CC(=O)C3=C(C(=C(C=C3O2)OC)OC)OC)OC` | Orange peel/*Orthosiphon* PMF | MW 372.40, RotB 6, XLogP 3.0, TPSA 72.5; 0 HBD resists UGT; oral efficacy 25–100 mg/kg mice (PMID:42808518). |
| Sesamin | 72307 | `C1[C@H]2[C@H](CO[C@@H]2C3=CC4=C(C=C3)OCO4)[C@H](O1)C5=CC6=C(C=C5)OCO6` | Sesame seed/oil lignan | MW 354.40, RotB 2, XLogP 2.7, TPSA 55.4; ~0.15% rat lymph recovery (PMID:1856608); CYP forms catechol SC-1/2 (PMID:16597711). |
| Biochanin A | 5280373 | `COC1=CC=C(C=C1)C2=COC3=CC(=CC(=C3C2=O)O)O` | Chickpea/red clover isoflavone | MW 284.26, RotB 2, XLogP 3.0, TPSA 76.0; rat F < 4%, fu=0.015, high CL, enterohepatic cycle to genistein (PMID:17025260). |
| Scopoletin | 5280460 | `COC1=C(C=C2C(=C1)C=CC(=O)O2)O` | Chicory/noni/coffee coumarin | MW 192.17, RotB 1, XLogP 1.5, TPSA 55.8; rat F=5.59–6.62% (PMID:26492227); Soluplus AUC 4.38x, Cmax 8.43x (PMID:28112183). |
| Pinostrobin | 73201 | `COC1=CC(=C2C(=O)C[C@H](OC2=C1)C3=CC=CC=C3)O` | Fingerroot/honey flavanone | MW 270.28, RotB 2, XLogP 3.1, TPSA 55.8; GI-enriched, 30 metabolites, t1/2 0.2–6h (PMID:33324207); HSA Ka=1.03e5/M (PMID:24116089). |
| Hispidulin | 5281628 | `COC1=C(C2=C(C=C1O)OC(=CC2=O)C3=CC=C(C=C3)O)O` | Sage/rosemary flavone | MW 300.26, RotB 2, XLogP 1.7, TPSA 96.2; intact Caco-2 (30 uM); BBB Kin=1.14 mL/min/g (PMID:15231642). |

## 3. Target Potency, ChEMBL Cross-Refs & Free-Concentration Math (`Cmax,u` vs `IC50`/`Ki`)

| Compound (`ChEMBL`/CAS) | Key Enzyme/Target (`IC50`/`Ki`) | `fu` & Exposure / GI-Lumen Math | PMIDs |
| :--- | :--- | :--- | :--- |
| Sclareolide (`CHEMBL304461`/564-20-5) | COX-2/PGE2; amide analogs BuChE `Ki` 1.07–8.49 uM | Systemic `Cmax,u` unmapped; topical/GI focus | 30976671, 36356369, 41240206 |
| Nootkatone (`CHEMBL446299`/4674-50-4) | **CYP2C19** `IC50` 27.31±0.66 uM; NQO1/AMPK; COX-2 | 100 ng/mL = 0.46 uM (<1/59 CYP2C19 IC50) | 26614990, 33460769, 32392744 |
| (+)-Cedrol (`CHEMBL1974890`/77-53-2) | **CYP2B6** `Ki` 0.9 uM, **CYP3A4** `Ki` 3.4 uM; NOX2 | 50 mg/250 mL = 0.90 mM (`1,000x Ki`); enteric risk | 25343299, 33585438 |
| (-)-α-Bisabolol (`CHEMBL1096927`/23089-26-1) | **CYP2D6** `IC50` 2.18 uM; **α7-nAChR** 3.1 uM | 500 ng/mL = 2.25 uM tot; high PPB → `Cmax,u` <0.2 uM | 16137701, 30096653, 21771629 |
| Zingerone (`CHEMBL25894`/122-48-5) | AMPK/Nrf2/HO-1; tyrosinase; CCRF-CEM `EC50` 5.55 uM | F <2%; 100 mg/250 mL = 2.06 mM; SMEDDS `7.63x` | 38904001, 33610568, 33725040 |
| Homoeriodictyol (`CHEMBL490170`/446-71-9) | TAS2R block (10–40%); SGLT-1 +29% @100 uM | Local oral/GI lumen hits uM–mM target range | 16028996, 28192456, 38378185 |
| Spilanthol (`CHEMBL2287714`/25394-57-4) | iNOS/COX-2 via NF-κB; NO/H2S/CO vasodilation | Rapid mucosal flux; low chronic liver signal | 18321049, 31137528, 28117739 |
| Methyl jasmonate (`CHEMBL2139332`/39924-52-2) | Mitochondrial HK/VDAC detachment; ROS axis | Esterase-labile; GI/local or prodrug probe | 18408762, 27186395 |
| trans,trans-Farnesol (`CHEMBL25308`/106-28-5) | **UGT1A1** `IC50` 40–47 uM; Flu NA 81.4 uM | XLogP 4.8; systemic `Cmax,u` <<40 uM | 18078440, 17640272 |
| Sinensetin (`CHEMBL226507`/2306-27-6) | **P-gp** 3.2 uM; **BCRP** 8.3 uM; α-gluc 1.77 mM | 100 mg/250 mL = **1.07 mM** (`~330x` P-gp) | 15240100, 21354800, 23039079 |
| Sesamin (`CHEMBL252915`/607-80-7) | **CYP3A/4F** @1 uM; **Δ5-desat.** `Ki` 155 uM; 2C9/19 | 100 mg/250 mL = 1.13 mM; spares γ-tocopherol | 11061988, 1943494, 41799916 |
| Biochanin A (`CHEMBL131921`/491-80-5) | **hFAAH** `IC50` 2.4 uM (rat 1.4); CYP19* | `fu=0.015` → needs **`Cmax,tot`=160 uM** (45.5 ug/mL) | 20590565, 17025260, 17761019 |
| Scopoletin (`CHEMBL71851`/92-61-5) | **5-LOX** 1.76 uM; AChE 0.27 mM; AR; ACh `Emax` 4 uM | 100 ng/mL = 0.52 uM (`8.43x` Soluplus ≈ 5-LOX) | 23878606, 24101940, 21945033 |
| Pinostrobin (`CHEMBL254613`/480-37-5) | **5-LOX** 0.499 uM (10x NDGA); **BCRP** 8.9–31 uM | `Ka=1.03e5/M`→`fu≈0.016`; 5-LOX needs 31.3 uM tot | 38247498, 24116089, 41155450 |
| Hispidulin (`CHEMBL293776`/1447-88-7) | **FLT3** 0.23–0.44 uM; **MNK2** 252 nM; **DPP-4** 490 nM† | 50 mg/250 mL = 0.67 mM (`~49x` α-gluc 13.7 uM) | 33393294, 33026809, 24955889 |

*Notes:* `*`ChEMBL/`PMID:20413308` lists CYP19 `IC50` 10.2 nM — treat cautiously as a compilation outlier vs cell-based CYP19 suppression at 25 uM (`PMID:17761019`). `†`Porcine DPP-4 (`PMID:29609120`). `Sinensetin` α-gluc `0.66 mg/mL` = `1.77 mM`; α-amylase `1.13 mg/mL` = `3.03 mM` (`Ka` 5.70e4 L/mol, `PMID:33115652`). `Pinostrobin` `fu = 1/(1 + 1.03e5 × 6e-4) = 0.0159` assuming `[HSA] = 600 uM` (serum t1/2 0.2–6 h, fe 0.3–4.6%, `PMID:26626242`).

## 4. Translational PK, Safety & Wave 7+ Prioritization
- **Free-Concentration Reality:** Poor oral `F` (`<2–7%` for zingerone, biochanin A, scopoletin) plus high PPB (`fu ≈ 0.015–0.016`) prevents unformulated systemic `Cmax,u ≥ IC50`. Conversely, **GI-lumen exposure** (`0.67–2.06 mM` at 50–100 mg/250 mL) robustly engages α-glucosidase, P-gp/BCRP, DPP-4, TAS2R, and enterocyte CYPs.
- **Food–Drug Interactions & Safety:** Avoid high-dose **sesamin** with narrow-TI CYP2C9/2C19 drugs (e.g., phenytoin, `PMID:41799916`). Monitor CYP2B6/3A4 with **(+)-cedrol** (`PMID:25343299`), CYP2D6 with **(-)-α-bisabolol** (`PMID:16137701`), and CYP2C19 with **nootkatone** (`PMID:26614990`). **Spilanthol** extract (100 mg/kg/d × 60 d, rats) showed mild AST/ALT rise without histopathology (`PMID:37159592`). **Biochanin A** carries estrogenic/CYP19 caveats; monitor species-specific CYP2A6 metabolism for **scopoletin**.
- **Top Wave 7+ Candidates:** **Hispidulin** (BBB-penetrant, sub-µM MNK2/FLT3/DPP-4, GABA-A `≥50 nM`), **Pinostrobin** (0.499 µM mixed 5-LOX), **Scopoletin** (Soluplus `Cmax 8.43x`), **Sinensetin** (O-methylated stability), and **Zingerone** (FEMA 3124, SMEDDS `7.63x` F).