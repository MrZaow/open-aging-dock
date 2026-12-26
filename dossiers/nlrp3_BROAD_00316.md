# Primary Audit Dossier — AMG-319 (`BROAD_00316`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for `CHRONIC_DAILY_CANDIDATE` and unsuitable for `INTERMITTENT_PULSE_ONLY` aging/NLRP3 repurposing)*  
**Primary Target (Known):** PI3Kδ (`CHEMBL3130`; IC50 = 18 nM biochemical, fIC50 = 1.7 nM human whole blood)  
**Aging Target (Screen):** NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`, 1,036 aa)  

---

## 1. Executive Summary

AMG-319 (`ACP-319`, `CAS 1608125-21-8`, `CHEMBL4303596`, `CID 68947304`) is a discontinued, Phase 2 investigational, ATP-competitive, highly selective **PI3Kδ inhibitor** (Amgen → Acerta Pharma/AstraZeneca). Although in silico docking/MD against NLRP3 produced an apparently favorable score (−9.563 kcal/mol consensus; MD `STABLE_BINDER`, RMSD 2.571 Å, −34.52 kcal/mol) and high scaffold novelty versus sulfonylurea NLRP3 inhibitors (Tanimoto 0.1573), **zero experimental evidence** links AMG-319 directly to NLRP3 binding or inhibition (`0` ChEMBL records on `CHEMBL1741208`; `0` title/abstract hits on EuropePMC).

Translationally, AMG-319 **fails decisively on human clinical safety and target-selectivity grounds**:
1. **Immune-related toxicity (monotherapy Phase IIa terminated):** In `NCT02540928` (`EudraCT 2014-004388-20`, `PMID:35508656`), **12/21 (57.1%)** AMG-319–treated HNSCC patients discontinued due to rapid-onset irAEs (median onset 9 days), including **Grade 4 colitis requiring colectomy**, diarrhea (28% vs. 1% placebo), rash (25% vs. 4%), and transaminitis (14% vs. 0%), forcing termination for safety reasons.
2. **hERG blockade & clinical QTcF prolongation:** GLP whole-cell patch-clamp hERG **IC50 = 8.4 µM**; conscious NHP telemetry showed ΔQTc up to **+67 ms**; and human Phase 1 (`NCT01300026`) showed **QTcF prolongation >30–60 ms in 11/16 (68.8%) patients at ≥200 mg** (and 12/28 overall; `PMID:40394954`). The free-exposure hERG safety margin (`IC50 / Cmax,u`) is **<30× at every human dose tested (25–400 mg)**.
3. **Unavoidable PI3Kδ over-engagement:** Human free `Cmax,u` ranges from **0.27–2.1 µM** across 25–400 mg QD, which is **159× to 1,249× above** AMG-319's human whole-blood PI3Kδ `fIC50` (1.7 nM). No plausible dose achieves selective NLRP3 engagement without saturating systemic PI3Kδ and depleting colonic IL-10⁺ ST2⁺ regulatory T cells.

---

## 2. Chemical Identity, Physicochemistry & Stereochemistry Check

| Property | Value | Source |
| :--- | :--- | :--- |
| Preferred Name / Aliases | AMG-319, AMG319, ACP-319, ACP319 | PubChem / ChEMBL |
| Disambiguation Warning | Distinct from Vanderbilt M1 PAM `VU319`/`VU0467319` (also labeled `ACP-319` in `PMID:39197083`, `PMID:40132023`) | EuropePMC |
| CAS / UNII / ChEMBL / PubChem | `1608125-21-8` / `19DG7G1U5Q` / `CHEMBL4303596` / `CID 68947304` | PubChem / ChEMBL |
| InChIKey | `KWRYMZHCQIOOEB-LBPRGKRZSA-N` | PubChem |
| IUPAC Name | *N*-[(1*S*)-1-(7-fluoro-2-pyridin-2-ylquinolin-3-yl)ethyl]-7*H*-purin-6-amine *(9H-purin-6-amine tautomer in `PMID:25469863`)* | PubChem / ChEMBL |
| Formula / MW | `C21H16FN7` / 385.41 Da (exact mass 385.145 Da) | ChEMBL / PubChem |
| XLogP / ALogP | 3.3 (PubChem) / 4.28 (ChEMBL) | PubChem / ChEMBL |
| TPSA / HBD / HBA / RotB | 92.3 Å² / 2 / 7 (PubChem) or 6 (ChEMBL) / 4 | PubChem / ChEMBL |
| QED / Ro5 Violations / Arom. Rings | 0.48 / 0 / 5 *(NP-likeness −1.27)* | ChEMBL |
| Stereochemistry Verification | Task SMILES (`C[C@H](Nc1ncnc2nc[nH]c12)...`), ChEMBL (`C[C@H](Nc1ncnc2[nH]cnc12)...`), and PubChem (`C[C@@H](C1=...)NC4=...`) all encode the same **(1*S*)** enantiomer; `@`/`@@` inversion reflects substituent ordering and purine `7H`/`9H` tautomerism | Manual CIP check + APIs |
| Co-crystal Structure | `PDB 4WWN` (ligand `3VC`, human PI3Kγ + AMG-319, 2.7 Å; `PMID:25469863`) | RCSB PDB |

---

## 3. Target Novelty & Pharmacology (NLRP3 vs. On-Target Kinases)

### 3.1 Literature & Database Novelty Check (`NLRP3`, `CHEMBL1741208`)
* **ChEMBL direct bioactivity:** `0` entries for `CHEMBL4303596` on `CHEMBL1741208` (out of 2,478 NLRP3 records). For benchmark context, CRID3/MCC950 (`CHEMBL3183703` / `CHEMBL4288808`) exhibits **IC50 = 5.0–13.0 nM** in human monocyte-derived macrophage / THP-1 IL-1β assays and **29.0 nM** in human PBMCs (ChEMBL).
* **EuropePMC / PubMed novelty:** `0` hits when restricting `("AMG 319" OR "AMG-319" OR "AMG319" OR "ACP-319") AND (NLRP3 OR inflammasome OR pyroptosis OR IL-1beta OR caspase-1)` to title/abstract. Broader full-text queries returned 40–86 hits, but top hits are pan-cancer bioinformatics signatures (e.g., GDSC drug-sensitivity correlations), PI3K reviews (`PMID:34127844`, `PMID:35326722`), or β-coronavirus studies (`PMID:43070694`) that co-mention PI3K/AMG-319 alongside cell-death terms without testing AMG-319 on NLRP3.
* **Indirect pathway biology (confounder):** Upstream PI3K/AKT signaling can modulate NLRP3 priming/activation in macrophages and airway inflammation (e.g., `PMID:39834584`, `PMID:40806341`, `PMID:39519189`), and AMG-319 showed anti-inflammatory efficacy in mouse LPS acute lung injury (`PMID:33773208`) and TDI-induced asthma (`PMID:33711354`). Any cellular IL-1β suppression by AMG-319 would therefore be **severely confounded by upstream PI3Kδ blockade**.

### 3.2 Structural Pose & Binding-Site Assessment (In Silico Only)
* **UniProt `Q96P20` verification:** All 10 contacted residues match canonical human NLRP3 (1,036 aa; NACHT domain aa 220–536): `ALA227`, `ALA228` (inside the **Walker A / P-loop motif `GAAGIGKT`**, residues 220–240 = `HTVVFQGAAGIGKTILARKMM`), `ARG351`, `MET408`, `ILE411`, `ILE574`, `ARG578`, `GLU629`, `MET661`, `ASP662`.
* **Interpretation:** This site overlaps the canonical inactive-state NACHT/Walker A allosteric cavity targeted by CRID3/MCC950 (`PDB 7PZC`, `PMID:35114687`, 3.9 Å; `PDB 7ALV`, `PMID:34687713`, 2.835 Å; reviewed in `PMID:36669831`).
* **Docking/MD metrics:** Consensus **−9.563 kcal/mol** (conf1 −9.185, conf2 −9.941), 14 contacts / 2 polar, MD `STABLE_BINDER` (RMSD 2.571 Å, interaction energy −34.52 kcal/mol). However, empirical scoring functions are **not calibrated free energies**, and a planar 5-aromatic-ring quinolinylpurine can form nonspecific hydrophobic/π-stacking contacts in enclosed nucleotide/allosteric pockets without true affinity.
* **Illustrative (uncalibrated) ΔG → Kd:** At 298.15 K (`R = 1.987×10⁻³ kcal/mol·K`), −9.563 kcal/mol corresponds mathematically to **~98 nM** (range 52–185 nM for conf2/conf1) — strictly a theoretical upper-bound ceiling requiring experimental validation.

### 3.3 Full ChEMBL & Secondary Pharmacology Profile (`CHEMBL4303596`)

| Target | ChEMBL ID | Assay / Species | Potency / Result | Selectivity vs. PI3Kδ | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **PI3Kδ (p110δ)** | `CHEMBL3130` | Recombinant Sf9 (biochem) | **IC50 = 18.0 nM** (pChEMBL 7.75) | 1× | `CHEMBL4428047` (`PMID:27411843`) |
| **PI3Kδ (HWB)** | `CHEMBL3130` | Human whole blood (anti-IgD pAKT) | **IC50 = 10.9 nM** *(16 nM in `PMID:25469863`)*; **fIC50 = 1.7 nM** | — | `CHEMBL4428047` / `PMID:25469863` |
| **PI3Kδ (mouse B-cell)** | `CHEMBL2216745` | BALB/c B cells (pAKT Ser473) | **IC50 = 1.5 nM** (pChEMBL 8.82) | — | `CHEMBL4428047` |
| **Human B-cell prolif.** | `CHEMBL5314312` | Anti-IgM/CD40L proliferation | **IC50 = 8.6 nM** (pChEMBL 8.07) | — | `CHEMBL4428047` |
| **PI3Kγ (p110γ)** | `CHEMBL3267` | Recombinant Sf9 | IC50 = **850 nM** (pChEMBL 6.07) | 47× | `CHEMBL4428047` |
| **PI3Kβ (p110β)** | `CHEMBL3145` | Recombinant Sf9 | IC50 = **2,700 nM** (pChEMBL 5.57) | 150× | `CHEMBL4428047` |
| **PI3Kα (p110α)** | `CHEMBL4005` | Recombinant Sf9 | IC50 = **33,000 nM** (pChEMBL 4.48) | 1,833× | `CHEMBL4428047` |
| **hERG (Kv11.1)** | — | GLP HEK293 patch clamp (33–35 °C) | **IC50 = 8.4 µM (8,400 nM)** | **467×** *(biochem)* | `PMID:40394954` |
| **CYP3A4 / CYP2D6** | `CHEMBL340` / `CHEMBL289` | Inhibition (midazolam, LC-MS) | IC50 **>27,000 nM** (both) | >1,500× | `CHEMBL4428047` |
| **Human PXR** | `CHEMBL3401` | Activation at 2 µM / 10 µM | 3% / 8% (minimal induction risk) | — | `CHEMBL4428047` |
| **HDAC6** | `CHEMBL1865` | Enzymatic screen (10 µM) | −12.9% to +17.7% (inactive) | — | `CHEMBL4808148` |
| **SARS-CoV-2 / 3CL-Pro** | `CHEMBL4303835` / `CHEMBL4523582` | Caco-2/Vero-6 (10 µM), 3CL-Pro (20 µM) | −2.3% to +6.9% (inactive) | — | `CHEMBL4303101` / `CHEMBL4495564` |

*(No acute cytotoxicity noted at 10 µM in silkworm BmNPV screening, `PMID:30939726`.)*

---

## 4. Oral Bioavailability, ADME & Human Clinical Pharmacokinetics

### 4.1 ADME & Delivery Profile
* **Absorption & solubility:** Excellent aqueous equilibrium solubility at pH 7.4 (**>200 µg/mL**, 72 h) and high apparent permeability (LLC-PK1 `Papp = 30 µcm/s`, `CHEMBL4428047`). SD rat oral bioavailability **`F = 54%`** (2 mg/kg PO). **Audit flag:** `CHEMBL6071150` (`PMID:39180946`) reports `F = 54.0%` annotated as "human," which duplicates the exact rat figure from `CHEMBL4428047` — treat as unverified carryover, not an independent human IV/PO absolute bioavailability study.
* **Clearance & metabolism:** Low intrinsic turnover in both rat and human liver microsomes (**CL <14 mL/min/g**); rat IV clearance **5.0 mL/min/kg** (unbound CL 45 mL/min/kg; `CHEMBL4428047`). **Human plasma half-life `t1/2 = 3.8–6.6 h`** (Phase 1 `NCT01300026`, *Blood* 2013;122(21):678, cited in `PMID:35508656`). Specific human Phase I/II metabolic enzyme phenotyping (UGT/SULT/CYP/aldehyde oxidase) and metabolite ID are **not publicly indexed** — data gap.
* **Plasma protein binding (`fu`):** Human **`fu = 0.135` (13.5%)** used in Amgen's clinical QTc translation (`PMID:40394954`, Table 3); **`fu = 0.16`** in ultracentrifugation at 5 µM (rat `fu = 0.12`; `CHEMBL4428047`).
* **CYP/DDI liability:** Low reversible inhibition of CYP3A4/CYP2D6 (`IC50 > 27 µM`) and minimal PXR activation (≤8% at 10 µM). Time-dependent CYP inhibition, BSEP inhibition, and transporter (P-gp/BCRP/OATP) profiles are **not disclosed**.
* **CNS / BBB penetration:** Uncharacterized (no `Kpuu,brain` or CSF data). Five aromatic rings, TPSA 92.3 Å², and 2 HBDs lie near the upper boundary for passive CNS penetration (`PMID:39519189` notes poor BBB optimization as a broad PI3Kδi challenge).
* **Formulation verdict:** Oral absorption is **not** a barrier — no phytosome, liposomal, or sublingual delivery is needed. The barrier is systemic toxicity.

### 4.2 Free-Concentration Math vs. Human Clinical Exposure (`NCT01300026`, `PMID:40394954` Table 3)

Using MW = 385.41 Da, `fu = 0.135` (Amgen clinical), GLP `hERG IC50 = 8.4 µM`, human whole-blood `PI3Kδ fIC50 = 1.7 nM`, and `PI3Kγ IC50 = 850 nM`:

| Oral Dose (QD) | n | `Cmax,tot` (µg/mL) | `Cmax,tot` (µM) | `Cmax,u` Pub. (µM)* | `Cmax,u` Calc. (`fu`=0.135 / 0.16) | `Cmax,u / PI3Kδ fIC50` (1.7 nM) | `Cmax,u / PI3Kγ IC50` (850 nM) | `hERG IC50 / Cmax,u` (Target ≥30×) | Est. hERG Block (Hill=1) | QTcF Shift >30–60 ms |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **25 mg** | 6 | 0.77 | 2.00 | 0.30 | 0.27 / 0.32 µM | **159×** | 0.32× | **28.0×** (fail) | 3.4% | 0/6 |
| **50 mg** | 3 | 2.00 | 5.19 | 0.70 | 0.70 / 0.83 µM | **412×** | 0.82× | **12.0×** (fail) | 7.7% | 1/3 |
| **100 mg** | 3 | 3.47 | 9.00 | 1.2 | 1.22 / 1.44 µM | **715×** | 1.43× | **7.0×** (fail) | 12.5% | 0/3 |
| **200 mg** | 3 | 5.53 | 14.35 | 1.9 | 1.94 / 2.30 µM | **1,139×** | 2.28× | **4.4×** (fail) | 18.4% | 1/3 |
| **300 mg** | 3 | 6.06 | 15.72 | 2.1 | 2.12 / 2.52 µM | **1,249×** | 2.50× | **4.0×** (fail) | 20.0% | **3/3** |
| **400 mg** | 10 | 5.97 | 15.49 | 2.1 | 2.09 / 2.48 µM | **1,230×** | 2.46× | **4.0×** (fail) | 20.0% | **7/10** |

*\*Group mean free `Cmax` as reported in `PMID:40394954` Table 3 (0.27 µM exact at 25 mg rounds to 0.30 µM in source). Note nonlinear exposure plateau above 200 mg.*

**Critical dose-realism takeaway:** Even hypothetically targeting the uncalibrated docking `Kd` (~98 nM free) requires **~58× above PI3Kδ `fIC50`**, and achieving 90% NLRP3 occupancy (~980 nM free) requires **~576× above PI3Kδ `fIC50`** while driving **`hERG IC50 / Cmax,u` down to ~8.6×** — unacceptable for non-life-threatening aging prevention.

---

## 5. Clinical Trial Portfolio & Safety Audit

### 5.1 Registered Human Trials (AMG-319 / ACP-319)

| Trial ID | Sponsor / Phase | Indication / Regimen | n | Status | Key Safety / Efficacy Finding |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `NCT01300026` | Amgen / Phase 1 | R/R lymphoid malignancies; AMG-319 25–400 mg QD | 28 | COMPLETED | Near-complete pAKT inhibition & >50% nodal regression at 400 mg; MTD not formally reached, but Grade ≥3 irAEs after days 40–60 (`Blood` 2013;122:678) & **QTcF +30–60 ms in 12/28 (11/16 ≥200 mg)** (`PMID:40394954`) |
| `NCT02540928` (`EudraCT 2014-004388-20`) | Cancer Research UK / Phase 2a | Neoadjuvant HNSCC (placebo-controlled); 400 mg → 300 mg QD, 20–29 d | 35 *(21 active)* | **TERMINATED** ("Safety Reasons") | **12/21 (57.1%) discontinued for irAEs** (9/15 at 400 mg; 3/6 at 300 mg; median onset **9 days**); **Gr4 colitis requiring colectomy**; diarrhea 28% vs. 1%, rash 25% vs. 4%, transaminitis 14% vs. 0% (`PMID:35508656`) |
| `NCT02328014` | Acerta Pharma / Phase 1/2 | R/R B-cell NHL; acalabrutinib 100 mg BID + ACP-319 25/50/100 mg BID | 40 | COMPLETED | **Serious AEs 22/40 (55.0%; 5/6 at 100 mg BID)**; 4/22 deaths in Part 2; serious immune-mediated hepatitis 2/22 (9.1%), AST↑ 3/40, ALT↑ 2/40; other: diarrhea 62.5%, ALT↑ 47.5%, AST↑ 40.0%, rash 35.0% *(confounded by acalabrutinib combo & NHL)* (`PMID:35200084`) |
| `NCT02157324` | Acerta Pharma / Phase 1 | CLL; acalabrutinib + ACP-319 | 12 | ACTIVE_NOT_RECRUITING | No results posted on ClinicalTrials.gov |

*(Two additional registry hits, `NCT03219047` and `NCT02717611`, do not list AMG-319/ACP-319 as an active arm intervention.)*

### 5.2 Structured Safety Matrix

| Safety Domain | Risk Level | Verified Evidence & Regulatory Context |
| :--- | :---: | :--- |
| **GI / Autoimmune Colitis** | **CRITICAL** | Human Gr4 colitis + colectomy (`PMID:35508656`); diarrhea 28% monotherapy, 62.5% combo. Mechanism: loss of colonic IL-10⁺ ST2⁺/Helios⁻ pTregs & expansion of pathogenic Th17/Tc17 cells (`PMID:35508656`, `PMID:41054010`). |
| **hERG / QTc Prolongation** | **CRITICAL** | GLP hERG IC50 = 8.4 µM; NHP unrestrained telemetry ΔQTc **+9 / +27\* / +67\* ms** at 10 / 30 / 100 mg/kg (`Cmax,tot` 2.07 / 7.45 / 15.8 µg/mL; `Emax` 7 h); missed by restrained ECG! Clinical QTcF +30–60 ms in **11/16 at ≥200 mg** (`PMID:40394954`). |
| **DILI / Hepatotoxicity** | **HIGH** | Monotherapy transaminitis 14% vs. 0% placebo (`PMID:35508656`); combo serious immune-mediated hepatitis 9.1% (Part 2), ALT↑ 47.5%, AST↑ 40.0% (`NCT02328014`). Class boxed warnings for hepatotoxicity in idelalisib (16%). |
| **Non-clinical Mortality** | **HIGH** | 4-week NHP repeat-dose high-dose group (100 mg/kg) underwent **unscheduled necropsy** prior to Day 28 (`PMID:40394954`, Table 2). |
| **Infections / Immunosuppression** | **HIGH (Class)** | FDA boxed warnings: fatal/serious infections in 48% (idelalisib, *Zydelig*) and 31% (duvelisib, *Copiktra*); treatment-related mortality 15% (duvelisib). Contrasts with **leniolisib** (*Joenja*, no boxed warning), which normalizes hyperactive PI3Kδ in APDS rather than suppressing healthy baseline immunity. |
| **Cutaneous / Pulmonary** | **HIGH** | Rash 25% monotherapy (`PMID:35508656`), 35% combo (`NCT02328014`). Class pneumonitis boxed warning: 4% idelalisib, 5% duvelisib; intestinal perforation (idelalisib). |
| **Reproductive / Oncogenicity** | **DATA GAP (Class Alert)** | No AMG-319-specific carcinogenicity/repro studies published; FDA labels for duvelisib and leniolisib carry **embryo-fetal toxicity** warnings. |
| **CYP / DDI** | **LOW** | CYP3A4/2D6 IC50 >27 µM; PXR ≤8% at 10 µM (`CHEMBL4428047`). |

### 5.3 Why Intermittent Dosing Does **Not** Rescue AMG-319
Although Eschweiler et al. (`PMID:35508656`) showed intermittent dosing reduced colitis in murine tumor models (and proposed it for **solid-tumor immunotherapy**), it is **non-viable for AMG-319 aging/NLRP3 repurposing**: (1) **QTc/hERG liability is `Cmax,u`-driven and acute**, occurring after a *single* dose in NHP telemetry and persisting with any pharmacologically active exposure; (2) treatment-naive/non-lymphoma patients experienced severe irAEs far more rapidly (median 9 days) than heavily pretreated lymphoma patients (`PMID:34127844`, `PMID:35508656`); and (3) intermittent dosing still leaves sustained off-target PI3Kδ blockade incompatible with chronic anti-inflammaging safety.

---

## 6. Lab Access, Regulatory Status & Recommendations

* **Regulatory / Commercial Status:** Investigational Phase 2 small molecule (**never FDA/EMA approved**; development halted/deprioritized). **Not available OTC** and **no cheap generic** exists. Confirmed `CAS 1608125-21-8` (`UNII 19DG7G1U5Q`); exists in repurposing screening collections (e.g., Fraunhofer 5,632-compound library, `CHEMBL4303101`/`CHEMBL4808148`) and as a specialty research reagent only (no commercial clinical supply).
* **OpenAgingLab Recommendation:** **REJECT AMG-319 (`BROAD_00316`) for clinical repurposing and in vivo aging studies.** Only if pursuing *de novo* scaffold exploration of quinolinylpurines against NLRP3, run a low-cost orthogonal biochemical validation first (SPR/DSF on purified NLRP3 NACHT + THP-1 IL-1β counter-screen in *PIK3CD*-knockout cells to exclude PI3Kδ artifacts). Progression would require complete redesign removing **both** PI3Kδ potency (>1,000× shift) and hERG liability (`IC50 > 30–100 µM`).

---

## Key Verified References
* `PMID:25469863` (DOI `10.1021/jm501624r`): Cushing TD et al., *J. Med. Chem.* 2015;58:480–511 (`PDB 4WWN`).
* `PMID:27411843` (DOI `10.1021/acs.jmedchem.6b00827`): Gonzalez-Lopez de Turiso F et al., *J. Med. Chem.* 2016;59:7252 (`CHEMBL4428047`).
* `PMID:35508656` (`PMC9132770`, DOI `10.1038/s41586-022-04685-2`): Eschweiler S et al., *Nature* 2022;605:741–746 (`NCT02540928`).
* `PMID:40394954` (`PMC12092930`, DOI `10.1111/cts.70249`): Henderson KA, Ether N, Vargas HM, *Clin. Transl. Sci.* 2025;18:e70249.
* `PMID:35200084` (DOI `10.1080/10428194.2022.2043301`): Barr PM et al., *Leuk. Lymphoma* 2022;63:1728–1732 (`NCT02328014`).
* Lanasa MC et al., *Blood* 2013;122(21):678 (DOI `10.1182/blood.V122.21.678.678`; `NCT01300026`).
* `PMID:34127844` (`PMC9297732`): Vanhaesebroeck B et al., *Nat. Rev. Drug Discov.* 2021;20:741–769.
* `PMID:41054010` (`PMC12501401`): Lim EL et al., *Eur. J. Immunol.* 2025;55:e70069.
* `PMID:35114687` (`PDB 7PZC`), `PMID:34687713` (`PDB 7ALV`), `PMID:36669831` (`PMC10121800`).
* OpenFDA labels: `Zydelig` (idelalisib), `Copiktra` (duvelisib), `Joenja` (leniolisib).