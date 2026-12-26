# Tier 1 Primary Audit: LGK-974 (WNT974) vs. NLRP3

**Audit:** `nlrp3_BROAD_02506` | **Target:** NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`) | **Verdict & Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`**

## Executive Summary
LGK-974 (`WNT974`, `CHEMBL3188386`, `CID 46926973`, CAS `1243244-14-5`) is an investigational Phase 2-max **Porcupine (PORCN) inhibitor** (`CHEMBL1255163`, UniProt `Q9H237`, IC50 **0.2–0.4 nM**). Virtual docking predicts binding to the NLRP3 NACHT pocket (`consensus_kcal = -9.472`; naive `Kd,pred` **114 nM**), yet **zero published or ChEMBL data** support direct NLRP3 inhibition. Critically, **PORCN potency exceeds naive `Kd,pred` by 285–570× (and a realistic 1–10 µM hit by 2,500–50,000×)**. At the oncology RDE (**10 mg PO QD**), unbound `Cmax,u` (**~21–25 nM**) is **~5× below `Kd,pred`** yet **53–84× above PORCN IC50** — driving severe pan-Wnt toxicity in humans: **dysgeusia (35–50%)**, **bone fractures (9/20, 45%; 25% Gr 3/4)**, **autopsy-confirmed osteoporotic vertebral collapse**, **hypercalcemia (70%)**, and **BBB destabilization** in vivo. Unsuitable for chronic or intermittent aging regimens.

## 1. Chemical Identity & Structural Verification

| Property | Value | Source |
| :--- | :--- | :--- |
| IDs / CAS | `CHEMBL3188386` · `CID 46926973` · `CHEBI:78030` · `1243244-14-5` | ChEMBL / PubChem |
| InChIKey | `XXYGTCZJJLTAGH-UHFFFAOYSA-N` (exact match across Task/ChEMBL/PubChem) | ChEMBL / PubChem |
| SMILES | `Cc1cc(-c2ncc(CC(=O)Nc3ccc(-c4cnccn4)cn3)cc2C)ccn1` | Exact match |
| IUPAC | 2-[5-methyl-6-(2-methyl-4-pyridinyl)-3-pyridinyl]-N-(5-pyrazin-2-yl-2-pyridinyl)acetamide | PubChem |
| Formula / MW | C23H20N6O / **396.45 g/mol** (Exact mass 396.1699 Da) | ChEMBL / PubChem |
| LogP / TPSA / HBD / HBA / RotB | XLogP3 `1.8` vs ALogP `3.79` / 93.6 Å² / 1 / 6 / 5 (4 aromatic rings) | ChEMBL / PubChem |
| QED / Ro5 / Sol. (pH 6.8) | `0.55` / 0 violations / **210 µM** (~83 µg/mL, 24 h); 1,633 PatentIDs | `CHEMBL4425166` / PubChem |

## 2. Novelty, Literature & ChEMBL Pharmacology
- **Direct NLRP3 novelty:** **0 hits** in strict EuropePMC title/abstract queries (`LGK974|LGK-974|WNT974` AND `NLRP3|inflammasome|pyroptosis`).
- **Pathway confounder (`PMID:28128299`, `PMC5269682`):** LGK-974 suppressed LPS-induced IκB degradation, NF-κB translocation, and `IL-1β`, `IL-6`, `IL-8`, `TNF-α`, `MCP-1`, `COX-2`, and `iNOS` in BEAS-2B and HUVEC cells, but effects were **rescued by ectopic β-catenin and recombinant Wnt3a/Wnt5a** — proving **indirect Wnt/PORCN-mediated NF-κB priming suppression**, not direct NLRP3 inhibition.
- **Aging/lifespan data:** None. Recent inflammation/fibrosis studies use localized delivery (e.g., OA hydrogel, `PMID:40861867`) or in vitro IPF fibroblasts (`PMID:41822191`) to avoid systemic toxicity.

| ChEMBL3188386 Bioactivity (59 records; 0 NLRP3) | Readout | Value | Source |
| :--- | :--- | :--- | :--- |
| Human **PORCN** (`CHEMBL1255163`, STF) | IC50 | **0.4 nM** (pChEMBL 9.40) | `CHEMBL3632565`, `CHEMBL4038310` |
| Human **PORCN** (`AXIN2`, HEK293T / HN30) | IC50 | **0.2 nM / 0.3 nM** | `CHEMBL5523703`; `PMID:24277854`, `PMID:35620969` |
| Human **Wnt-3a** (`CHEMBL1255137`, Wnt-Luc) | IC50 | **0.38 nM** (pChEMBL 9.42) | `CHEMBL5726806` |
| Mouse **PORCN** (`CHEMBL1255164`, STF/TM3) | IC50 | **0.4–0.9 nM** | `CHEMBL3860088`, `CHEMBL4425166`, `CHEMBL5149981` |
| Mouse **SMO/Hedgehog** (`CHEMBL6080`) | % inhib. | Screened at 1 µM | `CHEMBL4196048` |
| **SARS-CoV-2** CPE (Caco-2) / Vero E6 | IC50 / % | 3.27 µM (SI=2) / ~0% at 10 µM | `CHEMBL4303101`, `CHEMBL4495565` |
| **Caco-2** viability (48 h CellTiter-Glo) | CC50 | **7.61 µM** (7,610 nM) | `CHEMBL4303101` |
| MDA-MB-231/468, SW480, HCT-116, MCF-10A (72 h MTS) | IC50 | >100 µM | `CHEMBL4840323` |
| Human **NLRP3** (`CHEMBL1741208`) | Any | **Not tested** (benchmark: NT-0796 `CHEMBL5409389`, IC50 **0.32 nM**) | ChEMBL |

## 3. Structural Docking & SAR Assessment
- **Scores:** `consensus_kcal = -9.472` (`conf1 = -9.777`, `conf2 = -9.167`, Δ 0.610), `contacts = 14`, **`polar = 2`**, `max_tanimoto = 0.241` to known NLRP3 ligands (no MD run).
- **Pocket & artifact risk:** Contacts (`ALA227_A, ALA228_A, ARG578_A, GLN624_A, ILE411_A, PHE575_A, PHE579_A, PRO352_A, THR439_A, THR524_A`) match the canonical NLRP3 **NACHT CRID3/MCC950 pocket** (`PDB:7ALV`, 2.835 Å; `PDB:7PZC`, 3.9 Å; `PMID:41461937`, `PMID:43042108`). However, **2 polar / 14 total contacts** indicates scoring driven by nonspecific hydrophobic/π-stacking of 4 aromatic rings (`Phe575/579, Ile411, Pro352`). In contrast, human **PORCN–LGK974–WNT3A cryo-EM (`PDB:7URD`, 2.92 Å; `PMID:41225132`)** explains sub-nM affinity via a water-mediated H-bond network in the acyl-CoA ER pocket.
- **SAR:** Lacks validated NLRP3 acidic/sulfonylurea/phenol-pyridazine anchors; eliminating PORCN binding requires full scaffold redesign.

## 4. Human & Preclinical PK and Free-Drug Math
No FDA/EMA label exists. PK derives from **NCT01351103 PopPK/E-R (`PMID:35620969`, `PMC9283749`, *Clin Transl Sci* 2022; n=66, 1,098 obs, 5–45 mg)** and **NCT02278133 (`PMID:36811382`, `PMC10020809`, *Oncologist* 2023; n=20, +encorafenib/cetuximab)**.

| PK / ADME Parameter | Value | Context / Source |
| :--- | :--- | :--- |
| Oral `%F` / `Tmax` | **60–100%** (human `%F` undisclosed); `Tmax` 1–3 h (human), 0.25–1 h (animal) | Mouse/rat/dog; `PMID:35620969` |
| Microsomal `CLint` / `t1/2` | HLM **2.0 mL/min/kg** (9.35 h); RLM 3.0 (12.8 h); MLM 22.0 (4.62 h) | 1 µM + NADPH; `CHEMBL3860088` |
| Plasma / SGF stability | Rat plasma **100%** (8 h); SGF **66%** (40 °C, 24 h) | `CHEMBL3860088` |
| Human 2-cmt PopPK | `Ka` 1.60 h⁻¹, `Tlag` 0.412 h, `CL/F` **20.7 L/h**, `Vc/F` **138 L**, `Vp/F` **260 L**, `CLd` 7.11 L/h | IIV 39–100%; `PMID:35620969` |
| Terminal `t1/2` | **~5–8 h** single-agent; 4.74–11.0 h combo (0.6–2.2 h animals) | `PMID:35620969`, `PMID:36811382` |
| Metabolism / CYP DDI | Extensively metabolized **via CYP3A4**; **moderate reversible CYP3A inhibitor** in vitro | `PMID:35620969` |
| Metabolite `LHA333` | Minimal single-agent role; combo `AUCτ` 141–291 h·ng/mL (`t1/2` 7.4–15.0 h) | `PMID:35620969`, `PMID:36811382` |
| Plasma `fu` (implied) | **~0.15–0.18** (~82–85% bound)*; back-calculated from `Cmin,u` 1.1–7.6 nM | `PMID:35620969` |
| 5 mg QD SS (single) | `Cmin` 2.83 ng/mL (7.1 nM); `Cmax` 28.1 ng/mL (**70.9 nM**); `AUC24` 233 h·ng/mL | Modeled SS; `PMID:35620969` |
| **10 mg QD SS (RDE)** | `Cmin` 5.78 ng/mL (14.6 nM); `Cmax` 55.7 ng/mL (**140.5 nM**); `AUC24` 468 h·ng/mL | Modeled SS; `PMID:35620969` |
| 15 mg QD SS (single) | `Cmin` 8.21 ng/mL (20.7 nM); `Cmax` 80.6 ng/mL (**203.3 nM**); `AUC24` 699 h·ng/mL | Modeled SS; `PMID:35620969` |
| COMBO5 / 7.5 / 10 (C1D15) | `Cmax` **51.0 / 93.4 / 42.9 ng/mL** (129 / 236 / 108 nM); `AUCτ` 227 / 384 / 542 h·ng/mL | `PMID:36811382` |
| Skin `AXIN2` / Dysgeusia | `EC50` **0.45 ng/mL** (1.14 nM tot; 0.17–0.20 nM unb); `Cmin > 2.6 ng/mL`; `<25%` Gr≥2 dysgeusia: `Cmax < 118 ng/mL`, `AUC24 < 762 h·ng/mL` | `PMID:35620969` |
| CNS / BBB | No human `Kp,uu`; **disrupts BBB/BTB** (`MFSD2A`↓, `PLVAP`/`Cav1`↑ transcytosis) | Glioma mice; `PMID:36591963` |

*\*`fu` cross-check:* At 5 mg QD (`Cmin` 7.14 nM tot) and scaled 30 mg QD (42.8 nM), `PMID:35620969` reports `Cmin,u` = 1.1–7.6 nM → implied `fu` = **0.154–0.177** (midpoint **0.165**). This converts skin `AXIN2 EC50` (1.14 nM tot) to **0.17–0.20 nM unbound**, matching cellular PORCN IC50 (0.2–0.4 nM). Encorafenib raised 5 mg `Cmax` ~1.8× (CYP3A4 interaction). High oral `%F` means cyclodextrins (`PMID:30290244`) cannot fix systemic toxicity.

**Free-concentration math** (MW 396.45, `fu ≈ 0.165`; `Kd,pred = exp(ΔG/RT)` at 298.15 K, `RT = 0.5924 kcal/mol` → **`114 nM`**, range 68–191 nM):

| Target / Scenario | Potency | 10 mg RDE `Cmax,u` (23.2 nM; 21.1–25.3) | `Cmax,u / Potency` | Est. Dose for 1× |
| :--- | :--- | :--- | :--- | :--- |
| **PORCN (on-target)** | **0.3–0.4 nM** | 23.2 nM | **58–77× ABOVE** | **~0.1–0.2 mg QD** |
| **NLRP3 (naive `Kd,pred`)** | 114 nM | 23.2 nM | **0.20× (5× BELOW)** | **~49 mg QD** |
| **NLRP3 (weak real hit)** | 1,000 nM | 23.2 nM | **0.023× (43× BELOW)** | **~430 mg QD** |
| **NLRP3 (typical VS hit)** | 10,000 nM | 23.2 nM | **0.0023× (430× BELOW)** | **~4,300 mg QD** (>CC50) |

## 5. Clinical Trials & Safety Matrix
- **`NCT01351103` (Ph 1, Completed, n=185, `PMID:33941878`):** 5–30 mg QD, 30/45 mg 4-on/3-off, 5 mg BID ± spartalizumab. MTD not reached; RDE 10 mg QD. **0% RECIST ORR**, 16% SD. `AXIN2`↓ in 94% skin (n=52) & 74% tumor (n=35). AEs: **dysgeusia (50%)**, anorexia (45.7%), nausea (33.0%), fatigue (31.9%), vomiting (30.9%).
- **`NCT02278133` (Ph Ib/II, Ph II halted, n=20, `PMID:36811382`, `PMID:40578933`):** 5/7.5/10 mg QD + encorafenib + cetuximab. **Discontinued** (bone toxicity, ORR 10%).
- **`NCT02649530` (Ph 2 HNSCC, Withdrawn, n=0):** 10 mg QD (*funding withdrawn*).

| Safety Domain | Evidence | Severity |
| :--- | :--- | :--- |
| **Skeletal / Bone** | **9/20 (45%) fractures** (5/20 = 25% Gr 3/4: rib, spinal/lumbar compression, hip, foot, pathological; only 1 bone-met), **5/20 (25%) osteoporosis**, **14/20 (70%) hypercalcemia** (35% Gr 3/4) (`PMID:36811382`). *2026 review `PMID:42399539` cites "5/20" (likely Gr 3/4 subset).* Autopsy (`PMID:40578933`): T10–T11 collapse, **no mets**, thin porous cortex/poor trabeculae. | **DISQUALIFYING** |
| **Taste / GI / Electrolytes** | **Dysgeusia 35–50%** (DLT at 10 mg combo), anorexia 35–46%, nausea 33–45%, vomiting 31–40%, hypophosphatemia 40% (25% Gr 3/4) (`PMID:33941878`, `PMID:36811382`). | **HIGH** |
| **CNS / BBB** | Endothelial `MFSD2A`↓, `PLVAP`/Cav1 transcytosis↑ (`PMID:36591963`). | **HIGH** |
| **Hepatic / Pancreatic** | Gr 4 lipase DLT (`COMBO10`, n=1); 1 ALT/AST deemed unrelated (`PMID:36811382`). | **LOW–MOD** |
| **hERG / QTc** | Quantitative `hERG` IC50 **undisclosed**; ECGs monitored in `NCT02278133`, no QTc signal reported. | **DATA GAP** |
| **CYP / DDI** | Major **CYP3A4 substrate** + **moderate reversible CYP3A inhibitor** (`PMID:35620969`). | **MOD–HIGH** |
| **Cyto / Reprotox** | Caco-2 CC50 **7.61 µM**; non-Wnt lines >100 µM. GLP Ames/reprotox/carc. undisclosed; **embryotoxicity/teratogenicity expected** from pan-Wnt loss. | **HIGH** |

**Regimen Fit: `REJECTED_CLINICAL_SAFETY`** — Fails both chronic daily and intermittent pulse use (4-on/3-off cannot decouple a **>285× inverted PORCN/NLRP3 selectivity ratio**; bisphosphonate rescue is unacceptable in preventive aging).

## 6. Commercial Access & Data Gaps
- **Status:** Investigational only (max Ph 2; **0 approvals**). **Not OTC, not generic, no FDA/EMA label.** Available solely as a **research reagent** (167 PubChem SIDs: MedChemExpress, Selleck, TargetMol, ApexBio, Molport, abcr, AK Scientific; CAS `1243244-14-5`).
- **Gaps:** No NLRP3 IC50; human `%F`, experimental `fu`, mass balance, `hERG` IC50, and GLP reprotox/genotox undisclosed. **Action:** Do **not** run MD or wet-lab NLRP3 repurposing; prioritize selective NLRP3 scaffolds (e.g., NT-0796/MCC950 analogs).