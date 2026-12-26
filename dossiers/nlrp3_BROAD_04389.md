# Primary Audit — Tipifarnib (`R115777` / `Zarnestra`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict & Regimen Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging/inflammaging repurposing)*  
**Identifiers:** CAS `192185-72-1` | PubChem `CID 159324` | ChEMBL `CHEMBL289228` (*S*-enantiomer `CHEMBL243659`) | InChIKey `PLHJCIYEEKOWNM-HHHXNRCGSA-N` | `C27H22Cl2N4O` (`489.41 g/mol`)  
**SMILES:** `Cn1cncc1[C@@](N)(c1ccc(Cl)cc1)c1ccc2c(c1)c(-c1cccc(Cl)c1)cc(=O)n2C`  
**Docking/MD:** Consensus ΔG `-9.748 kcal/mol` (`conf1` `-10.536`, `conf2` `-8.960`); `max_tanimoto 0.1919`; `QED 0.3629`; 10 contacts (3 polar); MD `STABLE_BINDER` (`RMSD 1.25 Å`, interaction `-35.33 kcal/mol`).

---

## Executive Summary

Tipifarnib is an investigational, **non-approved** oral oncology **farnesyltransferase inhibitor (FTI)** (`max_phase 3.0`, `first_approval = null` in ChEMBL) that docks into the canonical MCC950/NP3-146 allosteric NACHT pocket of NLRP3 (`PDB:7ALV`, UniProt `Q96P20`). Despite stable MD behavior and a novel direct-binding hypothesis, it fails translational audit decisively:

1. **Severe Controlled-Trial Myelosuppression:** In randomized Phase 3 AML maintenance vs. observation (`NCT00093470` / E2902, `PMID:34773794`), SAEs hit **72.2% (52/72) vs. 11.6% (8/69)**, driven by serious thrombocytopenia (**50.0% vs. 8.7%**), leukopenia (**40.3% vs. 2.9%**), and neutropenia (**34.7% vs. 0%**).
2. **Inverted Free-Concentration Window:** Human FTase **`IC50 = 0.86 nM`** (`Ki = 0.50 nM`, `CHEMBL2094108`, `PMID:11196150`) gives **77.8% FTase occupancy at 50 mg PO** (`Cmax,u = 1.75 nM`) and **97.5% at 600 mg fed** (`Cmax,u = 19.5 nM`), whereas nominal consensus docking `Kd = 71.6 nM` (298 K) / `135.3 nM` (310 K) yields only `0.14–0.27× Kd` even at toxic oncology doses.
3. **Prior Art on IL-1β Pathway:** Direct NLRP3 binding is unpublished (`0` records on `CHEMBL1741208`), **but** Ras-independent LPS/TLR4-induced IL-1β suppression (`PMID:16352705`) and MKD/NALP3 cytokine rescue (`PMID:21430599`, `PMID:24073415`) are already reported.

---

## 1. Novelty & Structural Pocket Audit

| Level | Status | Verified Citations & Key Findings |
| :--- | :--- | :--- |
| **Direct NLRP3 binding** | **Novel / Untested** | `0` ChEMBL records on `CHEMBL1741208`; no SPR, ITC, ATPase, or MCC950-competition assay published. |
| **LPS/TLR4 → IL-1β** | **Published** | `PMID:16352705` (*JPET* 2006): Inhibited LPS-induced IL-1β, TNF-α, IL-6, MCP-1, MMP-9 (not IL-8) in THP-1, primary human PBMCs, and mice via partial p38 & TLR4-specific IκBα/p65 NF-κB blockade—**independent of Ras farnesylation**; inactive against TNF-α, IL-1α, or TLR2. |
| **MKD / NALP3-IL-1β** | **Published** | `PMID:21430599` (2011) & `PMID:24073415` (2013): Attenuated IL-1β release in MKD-model RAW 264.7 cells and patient monocytes (+geraniol) via mevalonate flux redirection to GGPP, not direct NALP3 binding. |
| **Aging / Vascular / Liver** | **Preclinical** | `PMID:23672878`: Reduced aortic plaque/calcification in uremic ApoE⁻/⁻ mice. `PMID:32251961`: Protected against ConA hepatitis (`10 mg/kg IP`). `PMID:40098903`: Peptide FTI `PD083176` modulated PANoptosis in ALF. |

**`PDB:7ALV` Pocket Mapping (`2.835 Å`, ligand `RM5` `C20H27ClN2O5S`, UniProt `Q96P20`):**  
All 10 docked residues lie directly inside the **canonical MCC950/NP3-146 allosteric NACHT pocket** (NACHT `220–536`, Walker A `226–234`): `ARG351_A` (2.82 Å to `RM5`), `ARG578_A` (2.93 Å), `ALA228_A` (2.98 Å; 3.97 Å to ADP), `PHE575_A` (3.35 Å), `ALA227_A` (3.36 Å; 3.73 Å to ADP), `ILE411_A` (3.48 Å), `PHE410_A` (3.54 Å), `GLN624_A` (4.02 Å), `GLY226_A` (4.59 Å; 4.91 Å to ADP), `ASP662_A` (4.81 Å).

**SAR / Electrostatic Caveat:** `max_tanimoto = 0.1919` reflects a non-acidic scaffold, **creating electrostatic mismatch**: `RM5` binds cationic `ARG351`/`ARG578` via an **anionic sulfonylurea**, whereas tipifarnib is a **diprotic base** (`pKa1 = 6.1`, `pKa2 = 3.3`, 5 aromatic rings, `LogP = 4.41`, ChEMBL `ALogP = 5.50`, **1 Ro5 violation**, `QED = 0.36`). Scoring functions often overpredict binding for rigid lipophilic polyaromatics by 1–3 log units. Benchmark `CHEMBL1741208` inhibitors achieve sub-nM cellular potency without FTase risk (e.g., `NT-0796`, `CHEMBL5409389`, `IC50 = 0.32 nM` human PBMCs; `CHEMBL5419955`, `0.07 nM` THP-1).

---

## 2. ChEMBL Pharmacology & Off-Targets (`CHEMBL289228`)

| Target (ChEMBL ID) | Potency | Notes / Source |
| :--- | :--- | :--- |
| **FTase, human** (`CHEMBL2094108`) | **`IC50 = 0.86 nM`** (lamin B), `7.9 nM` (K-RasB); **`Ki = 0.50 nM`** | Peptide-competitive (`PMID:11196150`, `CHEMBL1136429`, `CHEMBL1149326`) |
| **FTase, bovine** (`CHEMBL2095178`) / **PFT** (`CHEMBL2111381`) | `IC50 = 0.57–0.65 nM` / `17.0 nM` | `CHEMBL1136695`; *P. falciparum* (`CHEMBL1141933`) |
| **Tumor growth / *T. cruzi*** | `IC50 = 1.7 nM` (HT1197), `7.4 nM` (RPMI-6666); `EC50 = 24 nM` (HCT-116), `4.0 nM` (*T. cruzi*) | `CHEMBL614836`, `CHEMBL2366187`, `CHEMBL394`, `CHEMBL368` (`PMID:19239254`) |
| **GGTase-I** (`CHEMBL2095164` / `CHEMBL2096987`) | `10,000` to `>50,000 nM` (human); `1,100 nM` (bovine) | >1,200× selective vs. FTase (`CHEMBL3217471`) |
| **CYPs (HLM `Ki`, `fu_mic = 0.726`)** | `2C9 0.35`, `2C19 0.75`, `3A4 1.05`, `2C8 1.15`, `2B6 2.90 µM` | `PMID:38807307`; ChEMBL `CYP3A4 IC50 = 1.7 µM` (`CHEMBL340`) |
| **P-gp1 / ABCB1** (`CHEMBL4302`) | Substrate (`4.4×` EC50 shift) | `PMID:16222147` (`CHEMBL5678796`) |
| **HEK293 / HepG2 `CC50`** | `8.09 µM` / `30.0 µM` | Acute viability misses myeloid/FTase toxicity (`CHEMBL614818`, `CHEMBL395`) |
| **NLRP3** (`CHEMBL1741208`) / **hERG** (`CHEMBL240`) | **No data** | Absent from ChEMBL |

---

## 3. Human Oral PK & Free-Concentration Math

Sources: PBPK (`PMID:38807307`, `PMC11330181`, `DOI:10.1002/psp4.13165`), PopPK `n=1,083` (`PMID:16842381`), `[¹⁴C]`-AMS (`PMID:12065441`), Phase I (`PMID:10673536`).

| PK Parameter | Verified Human Value | Note |
| :--- | :--- | :--- |
| **BCS / Solubility / `Papp`** | **BCS Class 2**; `S_0 = 0.812 µg/mL` (`1.66 µM`); Caco-2 `13.3 × 10⁻⁶ cm/s` | Poor pH-dependent solubility (dose/sol. `790` at 600 mg vs `66` at 50 mg) |
| **Oral `%F` / `fa` / First-Pass** | **`F = 34.0 ± 10.0%`** (25 mg IV vs 50 mg PO); PopPK `26.7%`; `fa = 0.92 ± 0.09` | **~63% first-pass gut/liver extraction** (`fg·fh ≈ 0.37`) |
| **`CL` / `Vss` / `t1/2`** | `35 L/h` (HV), `21.9 L/h` (cancer); `Vss = 126 L` (`1.54 L/kg`); `CL_R ≈ 0` | Biphasic `t1/2 ≈ 5 h` & **`16 h`**; SS in 2–3 d, minimal BID accumulation |
| **Mass Balance & Enzymes** | Feces `79.8±12.9%` (6% parent, ~30% 3 oxid. metab.); Urine `13.7±6.2%` (10% gluc.) | **UGT1A4 (`fm 60.5%`) + CYP3A4 (`fm 36.4%`)**; CYP2D6 null (`PMID:16544144`) |
| **Protein Binding (`fu`)** | **`0.0078`** HV (99.22% HSA-bound); **`0.0062`** cancer (99.38%) | `B:P = 0.74`; severely restricts free plasma exposure |
| **Food / ARA / DDIs** | High-fat `AUC 1.26–1.48×`; **ranitidine `0.42×`**, **omeprazole `0.58×`** (600 mg) | **Itraconazole** `AUC 2.14×` / `Cmax 1.82×`; **rifampicin** `0.15×` / `0.22×`; weak perpetrator (`<1.25×`) |
| **Organ Impairment (600 mg BID d5)** | **HI:** mild `1.64×`, mod `2.67×`, **severe `5.14×` AUC**; RI: `1.01–1.32×` | Severe HI markedly elevates toxicity risk |
| **BBB / CNS** | `TPSA 64.2 Å²`, `HBD 1`, `MW 489.4`, `LogP 4.41`, **P-gp substrate** | `ABCB1 1236C>T` AUC `5,303 vs 3,619 ng·h/mL` (`P=0.047`, `PMID:15122075`); no quantitative human CSF `Kpuu` verified |

**`Cmax,u` vs. Affinity** (`MW 489.41`, `fu_HV = 0.0078`; `ΔG = RT·ln(Kd)` gives consensus **`Kd = 71.6 nM` [298 K] / `135.3 nM` [310 K]**; `conf1` `18.9/37.7 nM`, `conf2` `270.6/485.7 nM`):

| Dose / State | Total `Cmax` | **`Cmax,u` (HV)** | `/ FTase IC50 (0.86 nM)` | FTase Occ. (`Ki 0.5 nM`) | `/ Kd_pred (71.6 nM)` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 50 mg fasted (obs) | `110 ng/mL` (`225 nM`) | **`1.75 nM`** | **`2.0×`** | **77.8%** | `0.024×` |
| 100 mg fasted (obs) | `260 ng/mL` (`531 nM`) | **`4.14 nM`** | **`4.8×`** | **89.2%** | `0.058×` |
| 600 mg fasted (sim) | `879 ng/mL` (`1,796 nM`) | **`14.0 nM`** | **`16.3×`** | **96.6%** | `0.196×` |
| 600 mg fed (sim) | `1,078–1,223 ng/mL` (`2.20–2.50 µM`) | **`17.2–19.5 nM`** | **`20.0–22.7×`** | **97.2–97.5%** | **`0.240–0.273×`** |

*Delivery note:* Formulation/phytosome tricks cannot rescue this failure: `fa = 0.92` already, and the ceiling is **mechanism-based toxicity**. Microdosing below `FTase IC50` (`Cmax,u < 0.8 nM`) drops predicted NLRP3 occupancy to `<1%`.

---

## 4. Clinical Safety, Regulatory & Commercial Status

| Domain | Verified Evidence | Risk |
| :--- | :--- | :--- |
| **Myelosuppression (DLT)** | **`NCT00093470` (Ph3 AML vs. obs.):** SAEs **72.2% (52/72) vs 11.6% (8/69)**; serious plt↓ **50.0% vs 8.7%**, WBC↓ **40.3% vs 2.9%**, neut↓ **34.7% vs 0%**, anemia **12.5% vs 2.9%**, FN `2/72 vs 0/69`. **`NCT03719690` (AIM-HN, 600 mg BID):** SAEs **47.5% (28/59)** (pneumonia `9`, FN `3`, sepsis `3`); anemia `49.2%`, neutropenia `33.9%`. **`NCT02464228` (`PMID:38991123`, 300 mg BID):** SAEs **58.5% (38/65)**, FN `12.3%`, 1 Rx-related death. **`PMID:17378913` (`n=673`):** AUC → Gr≥3 neutropenia **`OR 1.69` (1.47–1.95)**, thrombocytopenia **`OR 1.41` (1.21–1.63)**. Concentrates in bone marrow (`PMID:11523024`). HV studies capped doses over hematologic risk (`PMID:38807307`). | **CRITICAL** |
| **CNS / Neurotoxicity** | Gr3 neuropathy DLT at 1,300 mg BID (`PMID:10673536`); AUC-linked CNS (`OR 1.05`) & peripheral neuropathy (`OR 1.10`) (`PMID:17378913`); serious confusion `2/72` (`NCT00093470`); FAERS: confusional state (`3`), dizziness (`3`), gait disturbance (`2`), fall (`3`). | **MOD–HIGH** |
| **GI & Renal** | Nausea (`27–29%`), vomiting (`22%`), diarrhea (`28%`, `OR 1.14`), GI inflamm. (`OR 1.13`). Creatinine↑ **30.2% (19/63)** (`NCT02383927`), AKI SAEs (`2/59` AIM-HN; `5/63` `NCT02383927`), `OR 1.18`. | **MOD** |
| **DILI / Hepatic** | No AUC-linked AST/ALT/bilirubin signal in `n=673` (`PMID:17378913`); hyperbilirubinemia DLT in chemo combo (`PMID:19092853`); severe HI `5.14×` AUC. | **LOW–MOD** |
| **hERG / QTc / Cardiac** | No ChEMBL hERG or TQT data. QTc signal of `L-778,123` not class-wide (`PMID:12214290`). Isolated ACS (`1/72`, `NCT00093470`), bradycardia/palpitations (`1/14` each, `NCT02779777`). | **UNCERTAIN** |
| **GHS / Repro / Chronic** | ECHA C&L: `H302`, `H315`, `H319`, `H335`, **`H373` (STOT RE 2 — organ damage on repeated exposure)**. Essential FTase blockade (lamin A/B, mitosis) poses reproductive/teratogenic risk. | **HIGH** |

**Regulatory & Access (90 CT.gov Trials):** **Not FDA/EMA-approved, not OTC, no generic** (CAS `192185-72-1` sold only as research chemical; 179 PubChem SIDs). Failed Phase 3 trials: pancreatic cancer (`NCT00005648`, `PMID:15084616`), CRC (`PMID:15459217`, mOS 174 vs 185 d, `P=0.376`), AML vs. BSC (`NCT00093990`, `PMID:19470696`, mOS 107 vs 109 d), AML remission (`NCT00093470`, `PMID:34773794`). AIM-HN (`NCT03719690`, updated 2024-06-21) showed `ORR 20.0%` (`95% CI 10.03–33.72%`, high-VAF mHRAS HNSCC vs. 55% in `NCT02383927`, `PMID:33750196`). *(Note: `PMID:42210414` casually cites "approval" of tipifarnib, contradicting `PMID:38807307`, ChEMBL `first_approval = null`, and empty OpenFDA Drugs@FDA/NDC/label records.)*

**Conclusion:** **Reject (`REJECTED_CLINICAL_SAFETY`).** Even exploratory *de novo* follow-up on the `PDB:7ALV` quinolinone core would require removing the Zn²⁺-chelating 1-methylimidazole to abolish FTase toxicity; validated NLRP3 chemotypes (`NT-0796`, dapansutrile) remain far superior.