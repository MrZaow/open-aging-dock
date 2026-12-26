# Primary Scientific Audit — LCQ908 (Pradigastat) vs. NLRP3 (`CHEMBL1741208`)

**Task Key:** `primary_audit:nlrp3_BROAD_02465` | **Compound:** LCQ908 (Pradigastat, `CHEMBL2364624`) | **Phase:** Phase 3 (unapproved/investigational)
**Overall Verdict:** `UNCERTAIN_NEEDS_DATA` *(Strong prior for false positive — **Deprioritize / Do Not Advance**)*
**Regimen & Safety Fit Classification:** **`REJECTED_CLINICAL_SAFETY` for chronic healthy-aging repurposing** *(driven by dose-limiting, mechanism-based GI toxicity [55–100% diarrhea] and ultra-long `t1/2` of ~125–150 h preventing clean pulsatile dosing — **NOT** due to QTc, DILI, cytotoxicity, or black-box organ toxicity)*.

---

## 1. Executive Summary

LCQ908 (**pradigastat**, Novartis) is a potent, selective, clinical-stage **diacylglycerol *O*-acyltransferase 1 (DGAT1)** inhibitor (`CHEMBL6009`, human `IC50 = 55–78 nM`) that reached Phase 3 for familial chylomicronemia syndrome (FCS) before its extension (`NCT01589237`) and a cardiovascular Phase 2 study (`NCT01474434`) were terminated. Despite a favorable rigid docking score against NLRP3 (`consensus_kcal = -9.288 kcal/mol`), **four independent red flags undermine repurposing LCQ908 as a direct NLRP3 inhibitor**:

1. **Zero direct NLRP3 evidence + failed MD stability:** No PubMed/EuropePMC, ChEMBL (`CHEMBL1741208`), or patent evidence supports direct LCQ908–NLRP3 binding. Crucially, explicit MD simulation yields **`UNSTABLE_EJECTED`** (`RMSD_mean = 5.107 Å`, `E_int = -24.62 kcal/mol`), indicating the rigid pose is physically unstable.
2. **Severe free-concentration mismatch:** At the highest clinical dose (**40 mg QD**), steady-state total `Cmax,ss` is `2,170 ng/mL` (`4.76 µM`), but human plasma protein binding exceeds **99%** (`PMID:25627776`; rat `99.7%`, `CHEMBL4304790`), capping unbound `Cmax,u ≤ 47.6 nM` (upper bound `fu = 0.01`; `~14.3 nM` assuming rat-analog `fu = 0.003`). That exposure is right at the on-target DGAT1 `IC50` (`55 nM`) yet **far below** even an uncalibrated hypothetical `Kd` converted from rigid docking (`285.3 nM` at 310 K; `Cmax,u/Kd_hyp = 0.05–0.17`), and orders of magnitude below the expected weak affinity of an MD-ejected ligand.
3. **Major on-target DGAT1 confounding:** DGAT1 inhibition suppresses macrophage lipid droplets (LDs), altering lysosomal/mitochondrial ROS and *indirectly* attenuating NLRP3 pyroptosis in infection (`PMID:42988825`, tested with A922500/T863, not LCQ908). Cellular IL-1β readouts would therefore suffer severe phenotypic confounding.
4. **Prohibitive GI tolerability & PK accumulation for geroprotection:** Although classical systemic toxicity flags are negative (negative thorough QTc, negative human photosensitivity RCT, no DILI signal, `HEK293 CC50 > 20 µM`), **diarrhea occurs in 54.5–100%** of treated subjects (e.g., 85.7–88.2% in `NCT01474434`/`NCT01811472`), so severe that Anji Pharma repurposed pradigastat for **functional constipation** (`NCT04620161`). Combined with `t1/2 ≈ 125–150 h` (10–17× accumulation; 5 half-lives ≈ 26–31 days), neither chronic daily nor intermittent pulse dosing is viable for healthy aging.

---

## 2. Compound Identity, Physicochemical Profile & Access

| Property / Identifier | Verified Value | Source |
| :--- | :--- | :--- |
| **INN / Codes** | Pradigastat / LCQ908, LCQ-908, LCQ908-NXA | ChEMBL `CHEMBL2364624`, FDA SRS |
| **CAS Registry Number** | **`956136-95-1`** (free acid); **`956136-98-4`** (Na salt) | FDA SRS & Wikidata (`Q27088438`) |
| **FDA UNII / DrugBank** | `2U23G6VNUZ` (acid), `X0EWE8TT2H` (Na) / `DB12866` | FDA SRS (`EG8451N155` = glucuronide) |
| **PubChem / EPA CompTox** | CID `53387035` (acid), `53387034` (Na) / `DTXSID401026085` | FDA SRS cross-references |
| **InChIKey** | `GXALXAKNHIROPE-QAQDUYKDSA-N` | ChEMBL `CHEMBL2364624` |
| **SMILES (verified match)** | `O=C(O)C[C@H]1CC[C@H](c2ccc(-c3ccc(Nc4ccc(C(F)(F)F)nc4)cn3)cc2)CC1` | Task JSON = ChEMBL |
| **Formula / MW / Heavy Atoms** | `C25H24F3N3O2` / **`455.48 Da`** / 33 | ChEMBL |
| **aLogP / LogD7.4 / pKa** | **`6.65`** (1 Ro5 violation) / **`3.6–3.8`** / **`4.1`** (acid) | ChEMBL `CHEMBL3301361`, `CHEMBL4304790` |
| **PSA / HBD / HBA / RotB / QED** | `75.11 Å²` / 2 / 4 / 6 / **`0.44`** (task: `0.435`) | ChEMBL |
| **Aqueous Solubility** | `1.1 µM` (pH 7.4); `<5.0 µM` (pH 6.8) | ChEMBL `CHEMBL3301361`, `CHEMBL4304790` |
| **Permeability / Efflux** | PAMPA `logPe = -5.0`; Caco-2 A→B `8.1`, B→A `2.3 ×10⁻⁶ cm/s` (ER `0.28`) | ChEMBL `CHEMBL4304790` |
| **Regulatory / Orphan Status** | **Not FDA/EMA approved**; FDA Orphan `335711`; EU Orphan `EU/3/12/1036` | FDA SRS |
| **Lab / OTC / Generic Access** | **No OTC / no generic.** Investigational research compound only; specialty chemical supply only (exact vendor SKUs/pricing not confirmed via API). | Regulatory status (`CT.gov`, FDA SRS) |

---

## 3. Target Novelty, Structural Audit & Pharmacology (SAR)

### 3.1 Literature & Database Novelty Check
- **Direct LCQ908–NLRP3 link:** **0** PubMed hits for `(LCQ908 OR pradigastat) AND (NLRP3 OR inflammasome OR pyroptosis OR IL-1beta OR caspase-1 OR MCC950 OR NEK7)`; **0** EuropePMC patent hits (`SRC:PAT`); **0** ChEMBL bioactivities on `CHEMBL1741208`. Eleven EuropePMC full-text records co-mention both terms (`PMC11951287`, `PMC12583499`, `PMC9033871`, `PMC12262077`, `PMC13122323`, etc.), all broad metabolic/cardiovascular/NAFLD/pancreatitis reviews discussing lipid-lowering agents and inflammation independently.
- **Indirect DGAT1–NLRP3 pathway overlap:** A 2026 study (`PMID:42988825`, `PMC13740289`) showed that DGAT1-dependent LD accumulation in *Klebsiella pneumoniae*-infected macrophages promotes lysosomal dysfunction and mitochondrial ROS, facilitating **NLRP3 inflammasome activation and pyroptosis**; pharmacological DGAT1 blockade (**A922500** and **T863** — *not* LCQ908) attenuated pyroptosis. Conversely, LCQ908 (`1 µM`) protected pancreatic β-cells from palmitate-induced apoptosis (`PMID:32737468`). Critically, DGAT1 inhibition also carries **bidirectional aging risks**: it disrupts protective LD buffering of autophagy-released fatty acids, causing acylcarnitine mitochondrial lipotoxicity (`PMID:28697336`), and triggers **lipid peroxidation, ROS, GPX4 depletion, and ferroptosis** in cancer cells (`PMID:41812065`, 2026).

### 3.2 Structural Docking & MD Audit (`Q96P20`, NLRP3)
All 10 contacted residues map exactly to human NLRP3 (`UniProt Q96P20`, 1,036 aa): `ALA227`/`ALA228` sit inside the **Walker A nucleotide-binding motif (residues 226–234)**, `PRO352`/`ILE411`/`LEU413` occupy the NACHT domain (220–536), and `PHE575`/`ARG578`/`GLN624`/`SER626`/`GLU629` occupy the adjacent C-terminal helical region corresponding to the canonical **MCC950/CRID3 allosteric pocket** (exemplified by PDB `7ALV`, `2.835 Å`, `PMID:34687713`, ligand `RM5`, and PDB `7PZC`, `3.9 Å`, `PMID:35114687`).

- **Rigid docking:** `consensus = -9.288 kcal/mol` (`conf1 = -9.713`, `conf2 = -8.864`), 13 contacts, 3 polar contacts.
- **Chemotype novelty:** `max_tanimoto = 0.2234` vs. known NLRP3 inhibitors (e.g., sulfonylurea **MCC950**, `CHEMBL3183703`, human MDM/THP-1 `IC50 = 5.0–8.1 nM`; `RM5` in `7ALV`).
- **MD failure:** **`UNSTABLE_EJECTED`** (`RMSD_mean = 5.107 Å`, `E_int = -24.62 kcal/mol`). Physically, LCQ908 lacks the central acidic sulfonylurea/urea pharmacophore anchor required to bridge Walker A (`ALA227/228`) and `ARG578`, while its rigid lipophilic *trans*-cyclohexyl acetic acid (`aLogP = 6.65`, pKa `4.1`) loses pose stability and leaves the pocket in explicit solvent.

### 3.3 Known ChEMBL Pharmacology & Off-Target Panel (`CHEMBL2364624`, 50 Records)

| Target / Assay | Organism | Value / Potency | Document / Source |
| :--- | :--- | :--- | :--- |
| **DGAT1 (`CHEMBL6009`, primary)** | Human (Sf9 recomb.) | **`IC50 = 55.0 nM`** (`pChEMBL 7.26`) | `CHEMBL4304790` (`PMID:31413796`), `CHEMBL6087471` (`PMID:39726379`) |
| **DGAT1 (`CHEMBL6009`, cellular)** | Human (HEK293) | **`IC50 = 66.0 nM`** (`pChEMBL 7.18`) | `CHEMBL5143597` |
| **DGAT1 (enzymatic comparator)** | Mammalian/human | **`IC50 = 78.24 ± 8.16 nM`** | `PMID:33347980` |
| **DGAT1 (`CHEMBL1075284`)** | Mouse (C2C12 cells) | **`EC50 = 71.0 nM`** (`pChEMBL 7.15`) | `CHEMBL4304790` |
| **HDAC6 (`CHEMBL1865`)** | Human | 2.89–17.5% inh. (inactive/weak) | `CHEMBL4808148` |
| **OAT3 / OATP1B1 / OATP1B3 / BCRP** | Human cell lines | `IC50 = 0.973 / 1.66 / 3.34 / 5.0 µM` | `PMID:25740267` |
| **NLRP3 (`CHEMBL1741208`)** | Human | **No data (0 assays)** | ChEMBL |
| **Cytotoxicity (HEK293) / RBC Hemolysis** | Human | `CC50 > 20,000 nM` / `HC10 > 20.0 µM` | `CHEMBL4513161` (CO-ADD) |
| **Antimicrobial / SARS-CoV-2 panel** | Multi-species | `MIC > 20 µM`; inactive at `10–20 µM` | `CHEMBL4513161`, `CHEMBL4495564`, `CHEMBL4495565` |
| **3T3 NRU Phototoxicity (preclinical)** | Mouse (BALB/c 3T3) | **`PIF = 56.0`** *(disproved in humans)* | `CHEMBL4304790` (`PMID:31413796`) |

---

## 4. Quantitative Human Oral PK, Delivery & Free-Concentration Math

- **Absorption & Bioavailability (`%F`):** Despite `aLogP = 6.65` and low buffer solubility (`1.1 µM` at pH 7.4), human radiolabeled AME + IV/PO PK comparison indicates **near-complete oral absorption and bioavailability** (`PMID:27855567`). Single-dose oral absorption is slow (`median Tmax ≈ 10 h`, `PMID:25854859`; `1–10 h` at steady state, `PMID:25889044`). Food increases `Cmax`/`AUC` by only `+8% to +41%` (`+30%` popPK pooled across 13 studies — **not clinically significant**, `PMID:25963481`). **No phytosome, liposomal, or sublingual formulation is needed.** (Rat `F = 83%`, IV `CL = 1.0 mL/min/kg`, `Vd = 0.1 L/kg`, `t1/2 = 5.1 h`; `CHEMBL4304790`).
- **Metabolism & Elimination:** Minimal oxidative (CYP) metabolism (`HLM` & human hepatocyte `CLint < 3.0`, `CHEMBL3301361`; `PMID:27855567`). Slow conjugation to a **stable acyl glucuronide (`M18.4`)** via **UGT1A1, UGT1A3 (~55% in vitro), and UGT2B7** (`PMID:26189431`, `PMID:27855567`); `M18.4` is detected only at very low levels in human plasma. Eliminated very slowly via **biliary/fecal excretion**; **renal excretion is negligible** (`PMID:25627776`, `PMID:27855567`). Severe hepatic impairment doubles AUC (`GMR 1.99`, `Cmax 2.74`, `CL/F 0.50`, `PMID:25633714`); severe renal impairment increases `Cmax` 41% / `AUC` 18% (`PMID:25627776`).
- **Half-life & Accumulation:** **`t1/2 ≈ 125–150 h` (`5.2–6.3 days`)** (`125 h` in `CHEMBL4304790`; `~150 h` in `PMC4337059`), reaching steady state by Day 14 with **10- to 17-fold accumulation** (`PMID:25854859`).
- **Plasma Protein Binding (`fu`) & BBB:** Human PPB **`>99%`** (`fu < 0.01`, `PMID:25627776`); rat PPB `99.7%` (`fu = 0.003`, `CHEMBL4304790`). No human CSF/brain exposure data exist; the carboxylic acid anion (`pKa 4.1`), `PPB > 99%`, `MW 455.5`, and `PSA 75.1 Å²` predict **low passive CNS/BBB penetration**.

### Free-Concentration vs. Potency Table (MW `455.48 Da`; FCS Day 21 Steady State, `PMID:25889044` / `PMC4337059`)

| Oral Regimen | Total `Cmax,ss` (ng/mL) | Total `Cmax,ss` (nM / µM) | `Cav,ss` (nM) | `Cmax,u` (`fu = 0.01`, upper) | `Cmax,u` (`fu = 0.003`, rat analog) | `Cmax,u / DGAT1` (`55 nM`) | `Cmax,u / Kd_hyp`* (`285 nM`, 310 K) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **10 mg QD** (`n=4`) | `296 ± 111` | `650 nM` (`0.65 µM`) | `566 nM` | `≤6.5 nM` | `~1.9 nM` | `0.12` / `0.04` | **`0.02` / `0.01`** |
| **20 mg QD** (`n=6`) | `950 ± 572` | `2,086 nM` (`2.09 µM`) | `1,647 nM` | `≤20.9 nM` | `~6.3 nM` | `0.38` / `0.11` | **`0.07` / `0.02`** |
| **40 mg QD** (`n=6`) | `2,170 ± 1,300` | `4,764 nM` (`4.76 µM`) | `3,650 nM` | **`≤47.6 nM`** | **`~14.3 nM`** | **`0.87` / `0.26`** | **`0.17` / `0.05`** |

*\*Uncalibrated thermodynamic upper-limit estimate $\Delta G = RT \ln K_d$ for `consensus = -9.288 kcal/mol` (`155.5 nM` at 298 K; `285.3 nM` at 310 K). Because MD yields **`UNSTABLE_EJECTED`**, true NLRP3 `Kd` is expected to be `>>10 µM`, giving `Cmax,u / Kd << 0.005`.* Note `Imax,u / IC50` at 40 mg QD (`fu = 0.01`) is `≤0.049` (OAT3), `≤0.029` (OATP1B1), `≤0.014` (OATP1B3), `≤0.010` (BCRP) — consistent with the **negative clinical rosuvastatin DDI** (`PMID:25740267`).

---

## 5. Clinical Trial Portfolio, Safety & Regimen Assessment

### 5.1 Key Clinical Trials (11 total on ClinicalTrials.gov; Novartis + Anji Pharma)

| NCT ID | Phase / n | Indication / Status | Key Efficacy & GI / Safety Signals |
| :--- | :---: | :--- | :--- |
| **`NCT01514461`** | Ph 3 (`n=45`) | FCS, 12 wk — Completed | Fasting TG: `-28.8%` (`20 mg`, `p=0.0538`), `-40.9%` (`40 mg`, `p=0.0182`). Diarrhea: **80.0%** (`20 mg`), **71.4%** (`40 mg`) vs 66.7% PBO; nausea 28.6–33.3%; vomiting 28.6–40.0% vs 0% PBO; 1 SAE hepatic enzyme increase (`40 mg`). |
| **`NCT01589237`** | Ph 3 (`n=38`) | FCS ext. — **TERMINATED** | Stopped after interim analysis: anticipated Part B benefit did not justify extension. Part A diarrhea: 11/12 (`20 mg`), 5/10 (`40 mg`). |
| **`NCT01474434`** | Ph 2 (`n=41`) | CAD + HTG — **TERMINATED** | Stopped post-Part A Cohort 1 interim analysis. Diarrhea: **15/17 (88.2%)** C1 & **21/24 (87.5%)** C2 vs 5.9% & 33.3% PBO; nausea 52.9–54.2%; vomiting 25.0–35.3%. |
| **`NCT01811472`** | Ph 2 (`n=52`) | NAFLD, 24 wk — Completed | MRI liver fat: `-1.69%` (`5/10 mg`, `p=0.313`), `-2.89%` (`10/20 mg`, `p=0.0457`, below `-5.2%` powered effect). Diarrhea: **54.5%** (`5/10 mg`), **85.7%** (`10/20 mg`) vs 35.0% PBO; nausea 52.4% (`10/20 mg`). |
| **`NCT01387958`** | Ph 2 (`n=32`) | HCV, 14 d — **TERMINATED** | Futility (`PMID:27788579`). GI AEs predominant; **no hepatic AEs**. |
| **`NCT04620161`** | Ph 2 (`n=181`) | Functional constipation (Anji) | Completed Apr 2022 (`20/40 mg QD × 4 wk`); no posted results. Exploits on-target diarrhea as efficacy. |
| **`NCT00901979`** | Ph 2 (`n=693`) | T2DM, 12 wk — Completed | No posted results on CT.gov; largest trial cohort. |

*(Additional completed Phase 1/2 PK studies: `NCT01146522` [`PMID:25889044`, 6/6 = **100%** diarrhea], `NCT01594957` hepatic impairment, `NCT01558323` renal impairment, `NCT01594983` non-FCS sHTG.)*

### 5.2 Structured Safety & Toxicity Matrix

| Safety Domain | Finding / Quantitative Data | Risk Level | Source |
| :--- | :--- | :---: | :--- |
| **GI Tolerability (On-target)** | Diarrhea **54.5–100%**, nausea **29–54%**, vomiting **25–40%**, abd. pain **33–67%** at `10–40 mg QD` | **HIGH (Dose-limiting)** | `NCT01474434`, `NCT01811472`, `NCT01514461`, `PMC4337059` |
| **Cardiac / hERG / QTc** | **Negative TQT** at `115 mg IV` (~4× therapeutic `Cmax,tot ≈ 19 µM`, `Cmax,u ≤ 191 nM`); no QTcF prolongation | **LOW** | `PMID:27274009` |
| **DILI / Hepatotoxicity** | No clinical DILI signal (0 hepatic AEs in HCV; 1/14 enzyme elevation SAE at `40 mg` FCS). Caveat: acyl glucuronide `M18.4` is formed slowly (low plasma levels). | **LOW–MODERATE (Monitor)** | `PMID:27788579`, `PMID:27855567`, `NCT01514461` |
| **Phototoxicity** | Preclinical 3T3 NRU **PIF = 56**; **negative human RCT** up to `40 mg/day` (vs. ciprofloxacin PI `1.61`, `p<0.001`) | **LOW (Clinically cleared)** | `CHEMBL4304790`, `PMID:27471837` |
| **Cytotoxicity / Hemolysis** | `HEK293 CC50 > 20 µM`; RBC `HC10 > 20 µM` | **LOW** | `CHEMBL4513161` |
| **CYP / Transporter DDIs** | Minimal CYP metabolism; no clinically relevant DDI with rosuvastatin, warfarin, digoxin, EE/LVG, acetaminophen (`Tmax +1.25 h` post-meal only), probenecid, or atazanavir (`-26% AUC`) | **LOW** | `PMID:25740267`, `24619917`, `25740268`, `25724644`, `26189431` |
| **Metabolic / Ferroptosis Risk** | DGAT1 blockade impairs starvation-autophagy LD buffering & induces lipid peroxidation/ferroptosis in preclinical models | **MODERATE (Theoretical chronic)** | `PMID:28697336`, `PMID:41812065` |
| **Black-Box / Carcinogen. / Repro** | No FDA black-box warning (unapproved); **carcinogenicity & repro/developmental data not disclosed** in public literature | **UNKNOWN** | ChEMBL, FDA SRS, PubMed |

---

## 6. Recommended Action & Gatekeeping Experiments

**Recommendation: Deprioritize / Do Not Advance.** Do not commit wet-lab budget to LCQ908 for NLRP3 unless running a low-cost orthogonal counter-screen across an entire repurposing batch:
1. **Cell-free human NLRP3 assay ONLY** (e.g., purified NACHT ATPase inhibition or SPR/DSF vs. MCC950 positive control, `IC50 ~5–8 nM`, testing up to `30 µM` LCQ908). *Do NOT rely on LPS/ATP macrophage IL-1β assays*, which will yield false positives via DGAT1-mediated LD/ROS modulation (`PMID:42988825`).
2. **Expectation:** Negative (`IC50 > 30 µM`), consistent with **`UNSTABLE_EJECTED`** MD (`5.107 Å`), missing sulfonylurea anchor, and non-viable clinical free-exposure / GI tolerability window.