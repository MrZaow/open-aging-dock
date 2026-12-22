## Executive Summary & Verdict
**Verdict:** `UNCERTAIN_NEEDS_DATA`  
**Regimen Fit:** `INTERMITTENT_PULSE_ONLY` *(conditional on experimental ROCK2 validation and PK/AT1 deconvolution; not suitable for unmonitored `CHRONIC_DAILY_CANDIDATE` dosing, and insufficient evidence of intrinsic toxicity for `REJECTED_CLINICAL_SAFETY`)*

**Pomisartan** (`CHEMBL1742417`, `BIBR 363`, PubChem `CID 3050407`, CAS `144702-17-0`) is a discontinued Phase 2 Boehringer Ingelheim benzimidazole-biphenyl **angiotensin II type 1 ($\text{AT}_1$) receptor antagonist** that shows strong in silico docking to **Rho-associated protein kinase 2 (ROCK2)** (`CHEMBL2973`, `UniProt:O75116`), with a consensus score of **-10.042 kcal/mol** (`conf1: -10.151 kcal/mol`, `conf2: -9.933 kcal/mol`) and high scaffold novelty (`max_tanimoto = 0.1828`). However, there are **zero experimental ROCK2 bioactivity records** (`0` nM records in ChEMBL), **no molecular dynamics verification** (`md_verdict: null`), and **no published human oral bioavailability (%F) or unbound plasma $C_{\max}$** values to evaluate whether clinically tolerated exposures could engage ROCK2 over dominant $\text{AT}_1$ antagonism.

---

## 1. Target Relevance & PubMed Novelty
- **Target Biology:** ROCK2 (`CHEMBL2973`, `UniProt:O75116`) is a validated druggable kinase (`CHEMBL2005186`, Phase 4 ROCK2 inhibitor) increasingly implicated in cellular senescence, fibrotic remodeling, and SASP regulation (`PMID:41839244`, `PMID:41033616`, `PMID:40960571`).
- **Novelty Check:** Targeted PubMed and EuropePMC searches for `pomisartan` and its developmental code `BIBR 363` / `BIBR 363 CL2` returned **0 publications** linking pomisartan to `ROCK2` (`UniProt:O75116`), aging, or senescence. Cross-talk between RAS/$\text{AT}_1$ blockade and Rho/ROCK signaling is indirect; direct ROCK2 kinase inhibition by pomisartan is **computationally novel and experimentally unconfirmed**.
- **Binding Pose Assessment:** Docking predicts `12` total contacts across hinge/P-loop/DFG-adjacent residues (`ALA102_A`, `ALA119_A`, `ARG100_A`, `ASP218_A`, `ASP232_A`, `GLY101_A`, `GLY99_A`, `ILE98_A`, `LEU123_A`, `LEU221_A`), but only **1 polar contact** in a hydrophobic, highly aromatic scaffold (`5` aromatic rings, `XLogP = 5.9`, `ALogP = 6.52`, `QED = 0.2941`), elevating non-specific lipophilic binding risk until MD and biochemical `IC50`/`Ki` assays are performed.

---

## 2. ChEMBL Pharmacology & Off-Target Liability
- **ChEMBL Bioactivity:** `CHEMBL1742417` has **0 quantitative nM bioactivity records**, `0` curated mechanism rows, and `0` indication rows in ChEMBL (`max_phase = 2.0`, `withdrawn_flag = False`).
- **Dominant Known Target ($\text{AT}_1$ Receptor):** Legacy preclinical literature (Wienen et al., *Pharmacol Res* 1995; 31(1):53–60 and 32(6):337–344) characterizes pomisartan (`BIBR 363`) as a potent, selective non-peptide $\text{AT}_1$ antagonist (`Ki ≈ 1.6 nM`, `IC50 ≈ 0.26 µM`) with prolonged antihypertensive activity (>48 h in preclinical models).
- **Off-Target Implication:** Even if pomisartan inhibits ROCK2 in the sub-micromolar or micromolar range, **nanomolar $\text{AT}_1$ receptor blockade (`Ki ≈ 1.6 nM`) will dominate in vivo pharmacology**, restricting maximum tolerated systemic dosing due to blood-pressure lowering and RAAS perturbation.

---

## 3. Human Oral Bioavailability (%F), PK & Exposure vs. Affinity
- **Physicochemical & ChEMBL PK Flags:** `MW = 490.61 g/mol` (`C31H30N4O2`), `PSA = 72.94 Å²`, `HBD = 1`, `HBA = 5`, `RotatableBonds = 6`, `num_ro5_violations = 1` (`ALogP = 6.52` / `XLogP = 5.9`), `oral = False` in ChEMBL metadata.
- **Human PK Gap:** While a Phase 1 single-/multiple-rising-dose PK/PD abstract of `BIBR 363 CL2` in healthy volunteers was reported (Hecht et al., *Clin Pharmacol Ther* 1996; 59(2):163) and the compound progressed to Phase 2, **exact human oral `%F`, clinical dose, and unbound plasma $C_{\max}$ remain unpublished** (`0` records on ClinicalTrials.gov). By structural analogy to lipophilic benzimidazole ARBs (e.g., telmisartan), high plasma protein binding (>99%) and substantial hepatobiliary/first-pass clearance are expected, meaning **unbound plasma $C_{\max}$ cannot yet be verified** against any putative ROCK2 `IC50`/`Ki`.

---

## 4. Clinical Safety, CAS Verification & Commercial Availability
- **Safety Profile:** No black-box warning, DILI, hERG, or carcinogenicity failure is publicly documented for pomisartan; development was discontinued in Phase 2 in a crowded sartan landscape. However, ARB class liabilities apply: **hypotension, dizziness, hyperkalemia** (ARB meta-analysis RR `1.88`, 95% CI `1.07–3.33`, `PMID:34022072`), **renal hemodynamic impairment**, and **embryo-fetal toxicity** (pregnancy contraindication across sartans). Because of these chronic hemodynamic/RAAS liabilities and unverified ROCK2 selectivity, chronic daily dosing is inappropriate (`INTERMITTENT_PULSE_ONLY` at best, contingent on experimental de-risking).
- **CAS & Availability:** Verified CAS **`144702-17-0`** (`UNII-7539319JYI`). **Not approved and not OTC**; commercially available **only as a research reagent** (e.g., MedChemExpress `HY-106123`, `CS-0024905`, `TS-08611`).

---

## 5. Required Next Experiments
1. Biochemical ROCK2 (`UniProt:O75116`) `IC50`/`Ki` assay and counter-screen against ROCK1 and kinome panel.
2. MD simulation (`md_verdict`) of the `CHEMBL1742417`–`CHEMBL2973` complex given single polar contact and high `ALogP` (`6.52`).
3. Human hepatocyte stability, plasma protein binding (`fu`), and hERG `IC50` determination before considering in vivo translation.