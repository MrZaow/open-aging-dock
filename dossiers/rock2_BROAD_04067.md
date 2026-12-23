## Executive Summary & Verdict
- **Candidate:** Sonidegib (`BROAD_04067`, `CHEMBL2105737`, phosphate salt `CHEMBL3137317`, PubChem `CID:24775005`, CAS `956697-53-3` / `1218778-76-7`)
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, `UniProt:O75116`, EC `2.7.11.39`)
- **Final Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotective repurposing)

Despite a strong consensus docking score (`-9.983 kcal/mol`) and structural novelty relative to known ROCK2 ligands (`max_tanimoto = 0.2418`), sonidegib is a prescription oncology drug (Odomzo, FDA-approved for basal cell carcinoma) carrying an **FDA Boxed Warning for severe embryo-fetal toxicity** (`black_box_warning: 1` in ChEMBL), potent nanomolar **Smoothened (SMO)** inhibition (`IC50 = 2.5 nM`), and an extreme **~28-day terminal elimination half-life**. Chronic or intermittent systemic dosing in an aging population poses unacceptable teratogenic, musculoskeletal, and stem-cell/tissue-homeostasis risks from persistent Hedgehog pathway ablation.

---

## 1. Computational Docking & Structural Profile
- **Binding Energy:** Consensus `-9.983 kcal/mol` (`conf1_kcal = -10.366`, `conf2_kcal = -9.601`), corresponding to an approximate theoretical mid-nanomolar affinity (~48 nM at 298 K, unvalidated by MD; `md_verdict = null`).
- **Pocket Interactions:** `14` total contacts (`4` polar) spanning ROCK2 ATP-binding / hinge residues (`ALA102_A`, `ALA119_A`, `ARG100_A`, `ASP218_A`, `ASP232_A`, `GLU170_A`, `GLY101_A`, `GLY99_A`, `ILE98_A`, `LEU221_A`).
- **Physicochemical Properties (`CID:24775005`):** MW `485.5 g/mol`, high lipophilicity (`XLogP = 5.8`), `5` rotatable bonds, `QED = 0.4934`.

---

## 2. Target Novelty & ChEMBL Pharmacology
- **PubMed & Literature Novelty:** Direct NCBI E-utilities lookups returned `HTTP 500`, so literature cross-checking was conducted via web search and ChEMBL bioactivity queries. No published direct biochemical inhibition of ROCK2 (`CHEMBL2973`) or ROCK2-mediated geroprotection studies were identified for sonidegib; existing literature mentions ROCK2 and Hedgehog/SMO only in separate or collateral tumor microenvironment/fibrosis cross-talk contexts.
- **ChEMBL Bioactivity (`CHEMBL2105737` / `CHEMBL3137317`):**
  - **ROCK2 (`CHEMBL2973`):** `0` recorded bioactivities (`activities: []`).
  - **Primary On-Target — Smoothened (`CHEMBL5971` / `CHEMBL6080`):** Potent antagonism with `Ki = 6.0 nM` (`CHEMBL2105737`) and `IC50 = 2.5 nM` human SMO / `1.3 nM` mouse SMO (`CHEMBL3137317`).
  - **Sonic Hedgehog Pathway (`CHEMBL5387`):** Functional `IC50 = 5.5 nM`.
  - **Other ChEMBL Assays:** Weak `HDAC6` (`CHEMBL1865`) inhibition (`14.05%`); Caco-2 (`CHEMBL614058`) cytotoxicity `CC50 = 2260.0 nM` (`2.26 uM`); ADMET (`CHEMBL612558`) `LD50 = 50.0 uM`; negative growth rates in HEK-293T (`CHEMBL3706568`, `-0.95`) and U2OS (`CHEMBL615023`, `-0.44`).

---

## 3. Human Pharmacokinetics, Bioavailability & Exposure Margin
- **Clinical Dosing & Commercial Status:** Prescription-only (`Launched`; not OTC), indicated at `200 mg` orally once daily on an empty stomach (1 h before or 2 h after meals; ClinicalTrials.gov includes `NCT01350115`, `NCT01764776`, `NCT04806646`, `NCT03434262`, `NCT01487785`).
- **Oral Bioavailability (`%F`) & Food Effect:** Very low absolute oral bioavailability (~`6%–7%` in mass balance studies) due to poor aqueous solubility and first-pass metabolism. A high-fat meal increases `Cmax` and AUC by **7- to 8-fold**, creating high exposure-variability risk.
- **Human `Cmax` & Unbound Fraction:**
  - Single `200 mg` oral dose: `Cmax ≈ 160 ng/mL` (~`330 nM` total) in patients (~`104 ng/mL` in healthy volunteers).
  - Steady state (`200 mg` QD, reached in ~4 months): `Cmax = 1030 ng/mL` (`≈ 2.12 uM` total; `Cmin = 890 ng/mL`; `AUC0-24h = 22 ug*h/mL`).
  - Plasma protein binding: **>97%** (`fu < 0.03`, concentration-independent), yielding steady-state unbound `Cmax,u < 63.6 nM` (single-dose `Cmax,u < 9.9 nM`).
- **Selectivity Window Failure:** Steady-state `Cmax,u` (`< 64 nM`) barely approaches theoretical docking affinity (~`48 nM`) while exceeding Smoothened `IC50` (`2.5 nM`) by >25-fold—guaranteeing complete systemic Hedgehog blockade before meaningful ROCK2 engagement.

---

## 4. Clinical Safety & Regimen Assessment
- **FDA Boxed Warning:** Severe **embryo-fetal toxicity** and teratogenicity. Females require pregnancy testing and contraception for **20 months** post-dose (no breastfeeding for 20 months); males require condoms and no blood/semen donation for **8 months** post-dose.
- **Extreme Tissue Retention:** Terminal half-life `t1/2 ≈ 28 days` prevents washout even under an `INTERMITTENT_PULSE_ONLY` schedule, causing prolonged systemic SMO inhibition, musculoskeletal adverse effects (muscle spasms, elevated CPK), alopecia, dysgeusia, and impairment of stem-cell-dependent tissue regeneration.
- **Conclusion:** Unacceptable safety and selectivity profile for aging/geroprotection (`REJECTED_CLINICAL_SAFETY`).