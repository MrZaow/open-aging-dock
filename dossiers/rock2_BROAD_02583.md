# Tier 1 Primary Audit: Lumacaftor (`BROAD_02583`) vs ROCK2 (`CHEMBL2973`)

## 1. Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` (strictly conditional on experimental ROCK2 validation; **unsuitable** as a `CHRONIC_DAILY_CANDIDATE` for aging due to hepatotoxicity/DILI monitoring requirements, blood pressure elevation, and strong CYP3A induction in polymedicated older adults).
- **Summary Rationale:** Lumacaftor (`CHEMBL2103870`, CAS `936727-05-8`, PubChem CID `16678941`) is an FDA-approved (2015) oral CFTR corrector (`max_phase = 4.0`, `black_box_warning = 0`) with complete novelty against Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`) and low structural similarity to known ROCK2 ligands (`max_tanimoto = 0.2442`). Although static consensus docking is strong (`-11.008 kcal/mol`), explicit-solvent MD classifies it as `MARGINAL_BINDER` (`RMSD = 3.535 Å`, interaction energy `-30.81 kcal/mol`), and zero biochemical ROCK2 potency data exist.

---

## 2. Target & Literature Novelty (PubMed & ChEMBL)
- **Target Aging Relevance (`ROCK2`, `CHEMBL2973`, UniProt `O75116`):** Genetic disruption of ROCK1/ROCK2 in cardiomyocytes promotes autophagy and reduces age-related cardiac fibrosis (`PMID:30848941`), and ROCK2 signaling regulates cellular senescence and fibrosis (`PMID:41839244`, `PMID:41033616`).
- **Novelty Check:** Both pre-fetched PubMed evidence and live PubMed/Europe PMC queries confirm **0 publications** linking lumacaftor directly to ROCK2, ROCK1, or cellular senescence. (Note: `PMID:40551045` / `NCT05968612` describes experimental lumacaftor monotherapy in heart failure brain perfusion/memory, unrelated to ROCK2.)
- **ChEMBL Bioactivity (`CHEMBL2103870`, 133 records):** Contains **zero** experimental `IC50`/`Ki` measurements on `ROCK2` (`CHEMBL2973`).

---

## 3. Structural & MD Binding Assessment
- **Static Docking:** Strong consensus score (`-11.008 kcal/mol`; conf1 `-11.112`, conf2 `-10.903`) with 14 contacts (4 polar) engaging ROCK2 ATP-pocket residues (`ILE98_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `ALA119_A`, `LYS121_A`, `LEU123_A`, `ASP218_A`, `LEU221_A`, `ASP232_A`), including catalytic `LYS121` and DFG `ASP218`.
- **MD Stability Penalty:** MD classifies the complex as `MARGINAL_BINDER` with elevated ligand RMSD (`3.535 Å`, exceeding the `3.0 Å` stability threshold) and modest interaction energy (`-30.81 kcal/mol`), indicating the static docking score likely overestimates true binding affinity.

---

## 4. Pharmacology, Off-Targets & Human Pharmacokinetics
- **Primary & Off-Target Profile (`CHEMBL2103870`):**
  - **CFTR (`CHEMBL4051`):** Functional `EC50 = 80.0–2,600 nM` (`Kd = 47,800–72,800 nM`).
  - **PXR / NR1I2 (`CHEMBL3401`):** Potent activation (`AC50 = 200 nM` and `1,000 nM`), driving strong CYP3A induction.
  - **CYP Enzymes & Broad Panel:** Weak inhibition of **CYP2C8** (`CHEMBL3721`, `IC50 = 12,000 nM` / `12 uM`) and **CYP2C9** (`CHEMBL3397`, `IC50 = 32,000 nM` / `32 uM`); **CCKBR** (`CHEMBL298`, `AC50 = 10 uM`), **ADORA3** (`CHEMBL256`, `AC50 = 15 uM`), **PDE4D** (`CHEMBL288`, `AC50 = 15 uM`), and **hERG/KCNH2** (`CHEMBL240`, `AC50 = 30 uM`).
- **Oral Bioavailability (`%F`) & PK:** Absolute human oral `%F` is not established (no IV formulation due to low aqueous solubility, MW `452.4`, XLogP `4.4`); ChEMBL preclinical ADMET reports `%F = 30%–50%`. Administration with a fatty meal increases `Cmax` and `AUC` ~2-fold (`PMID:40551045`; `Tmax ~4 h`, `t1/2 ~26 h`, predominantly fecal elimination).
- **Unbound Plasma `Cmax` vs Predicted Affinity:** At therapeutic dosing (400 mg q12h fed in Orkambi), total steady-state `Cmax` reaches `~35 ug/mL` (`~77 uM`). However, plasma protein binding is `~99%` per FDA/EMA labels (and ChEMBL ADMET records `Fu = 0.000032–0.000045` in ultra-high-binding assays). Taking `fu = 0.01` gives unbound `Cmax ~ 770 nM` (`~2.5–3.5 nM` if using ChEMBL `Fu`). While a theoretical `-11.008 kcal/mol` affinity (`Kd ~ 8.5 nM`) would appear achievable at `770 nM` free drug, MD instability (`MARGINAL_BINDER`) casts major doubt on sub-micromolar ROCK2 engagement.

---

## 5. Clinical Safety & Commercial Availability
- **Safety Profile (FDA/EMA Orkambi Label; `NCT01768663`, `NCT01888393`, `NCT02875366`, `PMID:42031572`):**
  - **DILI / Hepatotoxicity:** Elevated ALT/AST and bilirubin; serious/fatal hepatic decompensation in cirrhosis/portal hypertension; requires baseline and quarterly LFT monitoring in year 1.
  - **DDI Liability:** Strong CYP3A inducer (via PXR `CHEMBL3401`), reducing efficacy of CYP3A substrates and hormonal contraceptives.
  - **Cardiovascular:** Modest increases in systolic/diastolic blood pressure and treatment-emergent hypertension; low clinical QT/hERG risk (`CHEMBL240 AC50 = 30 uM`).
- **CAS & Availability:** CAS `936727-05-8` verified. Prescription-only FDA/EMA-approved drug (Orkambi, lumacaftor/ivacaftor; **not OTC**), commercially available as pure chemical reference standard for in vitro testing.

## 6. Recommended Next Step
Perform an in vitro biochemical `ROCK2` (`CHEMBL2973`) kinase `IC50`/`Kd` assay (`0.01–30 uM`) before any cellular senescence work, given the `MARGINAL_BINDER` MD result.