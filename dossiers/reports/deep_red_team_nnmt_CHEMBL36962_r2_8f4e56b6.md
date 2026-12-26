<!-- task_key=deep_red_team:nnmt_CHEMBL36962:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `CHEMBL36962` vs. Nicotinamide *N*-Methyltransferase (NNMT)

**Verdict:** `DOWNGRADE_RISK` (reversing Round 1 `PROMISING_NOVEL`)  
**Candidate:** `CHEMBL36962` | **IUPAC:** 2-(8-chloro-1,2,3,4-tetrahydroquinolin-6-yl)acetic acid  
**SMILES:** `O=C(O)Cc1cc(Cl)c2c(c1)CCCN2` | **InChIKey:** `DYKVUGYTSFVGRF-UHFFFAOYSA-N` | **Formula:** `C11H12ClNO2`  
**Target:** Human NNMT (`CHEMBL2346486`, UniProt `P40261`, 264 aa) | **Docking:** `consensus_kcal = -8.695 kcal/mol` (`md_verdict = null`)  
**Physicochemical (ChEMBL):** MW `225.67 Da`, HA `15`, ALogP `2.33`, PSA `49.33 Å²`, HBD `2`, HBA `2`, RTB `2`, Ro5 violations `0`, Ro3 `Y`, QED `0.81`  
**Data-access caveat:** PubChem REST returned `HTTP 429` during both pre-fetch and re-verification; `CID 44284966` (from Round 1) was therefore not independently re-queried. Compound identity, activities, analogs, and descriptors were verified directly via ChEMBL, CrossRef, EuropePMC, RCSB PDB, UniProt, and ClinicalTrials.gov.

---

## 1. Executive Rebuttal of Round 1 Premise

Round 1 rated `CHEMBL36962` as `PROMISING_NOVEL` claiming *"0 off-targets and 0 PubMed hits"* and *LE ~0.58*. Direct multi-database verification refutes every core assumption:

1. **False novelty / hidden legacy pharmacology:** `CHEMBL36962` is **not** an uncharacterized fragment. It has **4 in vivo bioactivity records** in `CHEMBL1130455` (Kohno et al., *Bioorg Med Chem Lett* 1997, 7(12):1519–1524; `DOI:10.1016/S0960-894X(97)00262-X`, 19 citations) as the **C2-unsubstituted parent** of Kyorin Pharmaceutical's experimental DMARD **IRA-378** (`CHEMBL446092`, *(S)*-2-CF₃ analog). Close series analogs exhibit **60–71% B-cell/IgM immunosuppression at 2 µM** and **potently block bone resorption** — with **zero human target deconvolution**. "Zero off-targets" merely reflects missing counter-screens (`0` biochemical target records, `0` mechanism records, `0` drug warnings in ChEMBL).
2. **Probable docking protonation/desolvation artifact:** At physiological pH 7.4, the unsubstituted arylacetic acid (`pKa ≈ 4.2`) is **99.94% ionized (`-CH2COO⁻`)**. Placing a monoanion inside NNMT's nicotinamide pocket directly against **`ASP197 OD1`** (an H-bond acceptor to nicotinamide's neutral `-CONH2` at `2.98 Å` in `PDB:3ROD`) and **`ASP167`** creates severe anion–anion repulsion and desolvation penalty. Empirically, **0 of 65 active `-COOH` NNMT ligands** in ChEMBL (`≤10 µM`) are small-molecule NAM-site acids; the only 2 small-molecule `-COOH` analogs tested are **inactive (`IC50 > 25,000 nM`)**.
3. **Unproven PK & chronic vascular-aging risk:** No human PK, trials, or FDA/EMA label exist. Sensitivity modeling indicates **sub-therapeutic free coverage** at fragment potencies (`Cmax,u/IC50 = 0.0007–0.133`) overlapping the series' **2 µM immunosuppressive activity**. Moreover, `PMID:43017801` (*Circ Res* 2026) warns that endothelial NNMT knockdown **accelerates vascular aging** in mice.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Audit

| Asset / Patent Family | Assignee / Source | Key Date / Status (as of Dec 2026) | Structural Scope & Overlap w/ `CHEMBL36962` | FTO Impact |
| :--- | :--- | :--- | :--- | :--- |
| **`DOI:10.1016/S0960-894X(97)00262-X`** (`CHEMBL1130455`) | Kohno et al. (Kyorin Pharm.) | Pub. June 1997 (public domain) | Discloses `CHEMBL36962` verbatim + 14 analogs incl. IRA-378 (`CHEMBL446092`) | **Blocks CoM novelty**; establishes prior art |
| **`HU222522B1`** | Kyorin Pharmaceutical Co., Ltd. | Pub. 28 Aug 2003 (20-yr term expired) | Tetrahydroquinolinylacetic acid derivatives for pharmaceutical use | **No active CoM block** (expired legacy family) |
| **`EP0083222A1`** | Historical anti-inflammatory filing | Legacy pre-1990 prior art | Quinolylacetic / 4-oxo-THQ-propionic acids (anti-inflammatory/analgesic) | Prior art; expired |
| **`US3567732A`** | Legacy process patent | Expired | 4-oxo-8-chloro-1,2,3,4-THQ synthetic intermediate | Prior art; expired |
| **`WO2018183668A1` / `US11401243B2` / `US12071409B2` / `US20200102274A1`** | UT System / Ridgeline Therapeutics | Active (filed ~2018; granted US 2022/2024) | Quinoline-derived NNMT inhibitors (amino-quinolinium / 5-amino-1MQ series) | Low direct overlap w/ THQ-acetic acid; **claim-chart required** if optimizing to aromatic quinolines |
| **`WO2021025975A1`** (`PMID:33859793`) | Eli Lilly and Company | Pub. Feb 2021 (active) | Pyrimidine-5-carboxamide NNMT inhibitors (e.g., `CHEMBL4791213`, `IC50 = 74 nM`) | Distinct chemotype; **clear FTO** |
| **`WO2022211627A1` / `WO2025149628A1` / `WO2025129168A1`** | Recent NNMT PCT filings | Pub. 2022–2025 (active) | Heterocyclic / piperidine / triazolone NNMT inhibitors | Distinct scaffolds; monitor national phases |

**FTO conclusion:** **NOT `PATENT_BLOCK`**. Composition-of-matter for `CHEMBL36962` itself is public domain (no proprietary CoM exclusivity possible, limiting commercial investability unless scaffold-hopped into a novel neutral carboxamide/quinoline derivative — which must then navigate UT/Ridgeline's active quinoline claims).

---

## 3. ChEMBL Close-Analog SAR, Off-Targets & NNMT Chemotype Benchmark

### 3.1 Legacy THQ-Acetic Acid Series (`sim >= 0.53`, ChEMBL)

| ChEMBL ID | Tanimoto | C2 / C8 Mod | Document (Yr) | Rat Adjuvant Arthritis (`CHEMBL376`) | Mouse Vasc. Perm. Ratio (`CHEMBL375`, 100 mg/kg PO)* | Other Bioactivity |
| :--- | :---: | :--- | :--- | :--- | :---: | :--- |
| **`CHEMBL36962`** | **1.000** | **2-H, 8-Cl** | `CHEMBL1130455` (1997) | **27%** (10), **20%** (50), **55%** (100 mg/kg) | **1.44** | *No biochemical targets tested* |
| **`CHEMBL37601`** | **0.700** | 2-H, 8-COOH | `CHEMBL1130454` (1997) | **50%** edema suppression | — | Companion DMARD series |
| `CHEMBL284504` | 0.578 | 2-Me, 8-Cl | `CHEMBL1130455` (1997) | **42%** (12.5), **56%** (25 mg/kg) | **1.94** | **60% IgM-PFC inhib. at 2 µM** (`CHEMBL613116`) |
| `CHEMBL39470` | 0.542 | rac-2-CF₃, 8-Cl | `CHEMBL1130455` (1997) | **36%** (12.5), **45–46%** (25 mg/kg) | **1.48** | **71% IgM-PFC inhib. at 2 µM** (`CHEMBL613116`) |
| **`CHEMBL446092`** (IRA-378) | 0.542 | *(S)*-2-CF₃, 8-Cl | `CHEMBL1130455` (1997) | **25%** (6.3), **34%** (12.5), **60%** (25 mg/kg); bone score **2.5**† | **1.62** | **IL-1β bone Ca²⁺: 24/78/97%**; **PTH: 41/61/94%** at 0.4/2/10 µg/mL (`1.4–34 µM`) |
| `CHEMBL431909` | 0.542 | *(R)*-2-CF₃, 8-Cl | `CHEMBL1130455` (1997) | **3%** (12.5), **20%** (25 mg/kg) | **1.50** | Markedly weaker → **stereoselective target** |
| `CHEMBL36712` | 0.531 | 2-*n*-Pr, 8-Cl | `CHEMBL1130455` (1997) | **32%** (12.5), **47%** (25 mg/kg) | **1.59** | IgM-PFC tested (null value) |
| `CHEMBL36975` / `CHEMBL37202` | 0.591 / 0.571 | 2-diMe / des-Cl | `CHEMBL1130455` (1997) | — | 1.22 / 1.06 | — |

*\*Ratio = [inhib. rate of compound 100 mg/kg PO] / [inhib. rate of diclofenac-Na 25 mg/kg PO]. †Bone damage score at 25 mg/kg vs. diclofenac-Na (`CHEMBL1034`) = 4.3 at 0.5 mg/kg.*  
Diclofenac (`CHEMBL139`, comparator scaffold) inhibits human COX-2 (`5–50 nM`) and COX-1 (`12–150 nM`) and carries ChEMBL **Black Box Warnings** for **gastrointestinal toxicity, cardiotoxicity, and neurotoxicity**. Crucially, **none** of the 13 `sim >= 0.50` analogs have ChEMBL hERG, CYP, Ames, DILI, or human enzyme selectivity data.

### 3.2 Structural Biology & Empirical NNMT Chemotype Falsification

Direct atomic-distance measurements on human NNMT (`P40261`) crystal structures:
- **`PDB:3ROD`** (2.72 Å, nicotinamide `NCA` + `SAH`): `ASP197 OD1`–`NCA N7` = **2.98 Å** (H-bond acceptor), `SER213 OG`–`O7` = **2.77 Å**, `SER201 OG`–`O7` = **3.43 Å**, `TYR204 CE1`–`N1` = **3.39 Å**, `LEU164 O`–`C2` = **3.46 Å**, `ASP167 CB`–`N7` = **4.11 Å**, `ALA198 CB`–`N7` = **3.44 Å**.
- **`PDB:5YJF`** (2.49 Å, JBSNF-000088/`8WO` + `SAH`): `SER201 OG`–`O1` = **2.44 Å**, `SER213 OG`–`N2` = **2.66 Å**, `TYR204 CD2`–`C2` = **3.40 Å**, `ASP167 CB`–`N2` = **3.81 Å**, `ASP197 OD1`–`N2` = **4.52 Å**.

Across **391 `IC50`/`Ki`/`Kd` records** on `CHEMBL2346486`:
- **65 unique `-COOH` compounds active `≤10 µM`:** **63/65 (96.9%)** are **SAM/SAH α-amino-acid bisubstrates** (e.g., `CHEMBL4553052`, `Ki = 0.19 nM`; `CHEMBL5408922`, `Ki = 1.2 nM`, `PMID:37523719`) where `-COO⁻` occupies the distant SAM methionine pocket; **2/65** are large macrocyclic peptides (`CHEMBL5274948` `230 nM`, `CHEMBL5276952` `240 nM`).
- **Only 2 small-molecule `-COOH` ligands (<45-char SMILES):** `CHEMBL5182629` & `CHEMBL5183425` (`PMID:34424711`) — **both inactive (`IC50 > 25,000 nM`)**.
- **Active NAM-site small molecules** are **neutral carboxamides or cationic quinolines**: `CHEMBL4791213` (`IC50 = 74 nM`, `PMID:33859793`), `CHEMBL4218848` (`512 nM`, `PMID:29433927`), JBSNF-000088/`CHEMBL4206972` (`IC50 = 2,365 nM` ChEMBL; `~1.8 µM` hNNMT in `PMID:29483571`), and 5-amino-1MQ (`~1.2 µM`). Moreover, `PMID:40209950` (*J Biol Chem* 2025) shows NAM-site leads act via **enzymatic N-methylation turnover** to potent charged products — a mechanism unavailable to an anionic arylacetic acid.

---

## 4. Structural Alerts, Reactive Metabolites & Assay Interference

- **ChEMBL automated alerts:** `0` flags (RDKit unavailable locally; manual med-chem review below identifies two major liabilities missed by PAINS filters).
- **Acyl glucuronide liability (DILI / hypersensitivity):** Unsubstituted primary arylacetic acids (`-CH2COOH`) undergo UGT-mediated Phase II conjugation to reactive 1-β-*O*-acyl glucuronides (acyl migration → covalent protein adducts → idiosyncratic DILI). Blocking α-position (or amide/bioisostere replacement) is standard mitigation.
- **Ortho-chloro-1,2,3,4-THQ cyclic aniline (Ames / GSH / DILI):** Secondary cyclic anilines undergo CYP oxidation/aromatization to quinolinium ions and electrophilic **quinone imine / iminium** intermediates (GSH depletion, covalent binding, ICH M7 **mutagenicity risk**). Notably, Kyorin blocked C2 oxidation with `-CF₃` in IRA-378 (`CHEMBL446092`).
- **Assay interference:** Low colloidal-aggregation/PAINS risk (`MW 225.7`, `ALogP 2.33`, `LogD₇.₄ est. ≈ -0.87`), though carboxylate metal/buffer shifts and weak aniline UV/autofluorescence at `>100 µM` require **orthogonal LC-MS/MS `MNA` readout** plus SPR/ITC.

---

## 5. Quantitative PK / Free-Concentration Math & Aging Feasibility

From `consensus_kcal = -8.695 kcal/mol` (`T = 298.15 K`): implied `Kd = 423.2 nM` (`pKd = 6.37`, `LE = 0.580 kcal/mol/HA`, `LLE = 4.04`). **No human PK exists** for `CHEMBL36962` (`0` ClinicalTrials.gov hits). As an **explicitly labeled acidic arylacetic-acid class benchmark**, FDA-labeled immediate-release **diclofenac 50 mg PO** (`MW 296.15`) gives total `Cmax = 1.5–1.6 µg/mL` (`5.07–5.40 µM`), `>99%` protein bound → **`Cmax,u ≤ 50.7–54.0 nM`** (`fu = 0.01`, or `25–27 nM` at `fu = 0.005`). Because `CHEMBL36962` has lower lipophilicity (`ALogP 2.33`), we show a `fu` sensitivity matrix:

| Total Exposure Scenario (MW 225.67) | Assumed `fu` | `Cmax,u` (nM) | `Cmax,u / Kd` (dock `423 nM`) | `Cmax,u / IC50` (realist. `10 µM`) | `Cmax,u / IC50` (frag `100 µM`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Class benchmark `1.5 µg/mL` (`6.65 µM`, 50 mg PO-like) | `0.01` | `66` | `0.16×` | `0.007×` | `0.0007×` |
| Class benchmark `1.5 µg/mL` (`6.65 µM`) | `0.05` | `332` | `0.79×` | `0.033×` | `0.0033×` |
| Class benchmark `1.5 µg/mL` (`6.65 µM`) | `0.10` | `665` | `1.57×` | `0.066×` | `0.0066×` |
| Class benchmark `1.5 µg/mL` (`6.65 µM`) | `0.20` | `1,329` | `3.14×` | `0.133×` | `0.0133×` |
| Theoretical `10 mg/kg` (`44.3 µM`, `Vd=1 L/kg`, `F=1`) | `0.05` | `2,215` | `5.23×` | `0.221×` | `0.0221×` |

**Interpretation:** Even at generous `fu = 0.20`, therapeutic exposure (`≥1× IC50`) **fails by 7.5×–75×** for realistic fragment potency (`10–100 µM`). Worse, **series IgM-PFC immunosuppression occurs at `2 µM`** — directly overlapping or below realistic NNMT engagement. For **chronic systemic aging indications**, both **immunosuppression/GI/renal/DILI liabilities** and **endothelial vascular-aging risk** (`PMID:43017801`, *Circ Res* 2026: endothelial NNMT loss drives arterial stiffness via LMNA–HSF1–HSP70/90) strongly disfavor chronic exposure versus tissue-restricted or pulsed oncology/metabolic strategies (`PMID:40702186`, *Nature* 2025).

---

## 6. FTO & Liability Summary Table + Mandatory Go/No-Go Gates

| Dimension | Risk Level | Verified Evidence & Finding | Required Remediation / Counter-Screen |
| :--- | :---: | :--- | :--- |
| **FTO / CoM Patent** | Low (block) / **High (novelty)** | `HU222522B1` (2003, expired) & `DOI:10.1016/S0960-894X(97)00262-X` (1997) = public domain; active UT/Lilly filings (`US11401243B2`, `WO2021025975A1`) cover distinct cores | No CoM upside as-is; scaffold-hop & run formal claim chart vs. UT/Ridgeline quinolines |
| **Target Validation / Biophysics** | **CRITICAL** | 99.94% ionized `-COO⁻` vs. `ASP197 OD1` (`2.98 Å`, `3ROD`); 0/65 ChEMBL active `-COOH` hits are NAM-site small molecules; `md_verdict = null` | ≥100 ns explicit-solvent MD (**ionized `-CH2COO⁻`**) + recombinant hNNMT LC-MS/MS `MNA` assay (± `SAM`) + ITC/SPR |
| **Off-Target / Immunosuppression** | **HIGH** | Uncharacterized legacy anti-arthritic target; `CHEMBL284504`/`CHEMBL39470` inhibit IgM-PFC 60–71% at `2 µM`; IRA-378 blocks IL-1β/PTH bone Ca²⁺ release | Human **COX-1/COX-2**, PGE2, IgM-PFC/T-B cell, SafetyScreen44, & methyltransferase paralogs (**INMT** `PMID:40211327`, PNMT, HNMT, GNMT, COMT) |
| **AMES / Reactive Metabolite / DILI** | **HIGH** | Unsubstituted `-CH2COOH` (acyl glucuronide) + cyclic *o*-Cl aniline THQ (quinone imine / iminium / ICH M7 Ames risk) | **Ames ± S9**, HLM/RLM + **GSH trapping**, **UGT acyl-glucuronide `t½`**, HSA covalent binding, HepG2/hepatocyte DILI, BSEP |
| **hERG / QT / Renal** | Moderate–Low (untested) | Zero data; monoanion lowers baseline hERG risk, but metabolites & basic impurities untested; acidic OAT1/OAT3 DDI risk | Manual patch-clamp **hERG** (`IC50 > 30 µM`), Nav1.5/Cav1.2, **OAT1/OAT3** uptake/inhibition |
| **PK / Unbound Margin & Chronic Aging** | **HIGH** | No human PK; `Cmax,u/IC50` `0.0007–0.133×` at `10–100 µM`; endothelial NNMT loss impairs vascular aging (`PMID:43017801`) | Do **not** progress for chronic systemic aging; pivot to neutral carboxamide chemotype (e.g., non-anionic `CONH2` bioisostere) with pulsed/tissue-targeted profile |