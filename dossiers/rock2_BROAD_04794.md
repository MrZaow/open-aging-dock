# Tier 1 Primary Audit: ZSTK-474 (`BROAD_04794`) vs. ROCK2 (`CHEMBL2973`)

## Executive Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging regimens)
- **Summary:** Although ZSTK-474 scores favorably in silico against ROCK2 (`-9.89 kcal/mol`), it is an unapproved, cytotoxic oncology pan-Class I PI3K/mTOR inhibitor (`IC50` 4.6–49 nM) with zero experimental evidence of ROCK2 engagement and dose-limiting Grade 3 diarrhea in Phase I solid-tumor trials.

---

## 1. Compound Identity & Commercial / Regulatory Status
- **Name / IDs:** ZSTK-474 (`BROAD_04794`, `CHEMBL586702`, PubChem CID `11647372`)
- **CAS Number:** `475110-96-4` (verified via PubChem)
- **SMILES:** `FC(F)c1nc2ccccc2n1-c1nc(N2CCOCC2)nc(N2CCOCC2)n1` (MW `417.4` g/mol, `XLogP = 2.3`, `RotatableBondCount = 4`, `QED = 0.6361`)
- **Commercial / OTC Availability:** **None.** ZSTK-474 is an investigational oncology candidate (Zenyaku Kogyo; ChEMBL `max_phase = 2.0`, `oral = false` flag in ChEMBL metadata, no FDA/EMA approval). Available solely as a research reagent, not as an approved drug or OTC supplement.

---

## 2. Target Novelty & In Silico Docking vs. ROCK2
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`).
- **Docking Profile:** Consensus score `-9.89 kcal/mol` (`conf1 = -9.622 kcal/mol`, `conf2 = -10.159 kcal/mol`; `14` contacts, `1` polar; `max_tanimoto = 0.1714`), interacting with residues `ALA119_A, ALA231_A, ARG100_A, ASP232_A, GLU170_A, GLY101_A, ILE98_A, LEU221_A, LYS121_A, MET169_A`. No MD simulation data (`md_verdict: null`).
- **PubMed & ChEMBL Novelty:**
  - `CHEMBL586702` has **0 recorded bioactivities** against `CHEMBL2973` (ROCK2) in ChEMBL.
  - Pre-fetched `pubmed_novelty` returned `0` hits; targeted PubMed queries for ZSTK-474 with `ROCK2/ROCK1/aging/senescence` returned only 2 indirect oncology/PI3K papers (`PMID:37277510` on PI3K p110δ binding modes; `PMID:33905554` on PI3K pathway proteomics in cabazitaxel-resistant prostate cancer). No experimental validation of ROCK2 inhibition or geroprotection exists.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
ZSTK-474 is a potent, ATP-competitive **pan-Class I PI3K inhibitor** (`CHEMBL3559703`, `PMID:16622124`, `PMID:17711503`) with substantial mTOR cross-reactivity—creating unavoidable primary-pathway toxicity far below any hypothetical ~56 nM (estimated from `-9.89 kcal/mol`) ROCK2 affinity:
- **PI3Kδ (`CHEMBL3130`):** `IC50 = 4.6 nM`
- **PI3Kα (`CHEMBL2499` / `CHEMBL4005`):** `IC50 = 8.6 nM` / `16.0 nM`
- **PI3Kβ (`CHEMBL3145`):** `IC50 = 44.0 nM`
- **PI3Kγ (`CHEMBL3267`):** `IC50 = 49.0 nM`
- **mTOR (`CHEMBL1075134` / `CHEMBL2842`):** `IC50 = 45.0 nM` / `350.0 nM`
- **Cellular Antiproliferative Activity:** `LNCaP` `IC50 = 210.0 nM` (`CHEMBL612518`), `MDA-MB-468` `EC50 = 3200.0 nM` (`CHEMBL614335`); induces PUMA/BIM-mediated apoptosis and PARP cleavage (`PMID:36849535`).

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Clinical Safety
- **Clinical Trials (Completed Phase 1 Oncology):**
  - `NCT01280487` (`n = 39`, Neoplasms, daily oral dosing for 21 days per 28-day cycle; no results posted on ClinicalTrials.gov).
  - `NCT01682473` (`n = 20`, Japanese patients with advanced solid malignancies; Arm 1: 5/2 dosing, Arm 2: 21/7 dosing; no results posted on ClinicalTrials.gov).
- **PK & Oral Bioavailability (`%F` / `Cmax`):** Preclinical rodent models show rapid oral absorption (`PMID:29175554`), and Phase I clinical oncology abstracts report oral dose escalation (`75–175 mg/day`) with dose-related increases in `Cmax` and `AUC0-24`, modest accumulation by Day 21 vs. Day 1, and three active circulating metabolites. However, **exact human absolute `%F` and unbound plasma `Cmax` values are not disclosed** in public peer-reviewed literature or ClinicalTrials.gov results.
- **Clinical Safety & Toxicity:**
  - **Dose-Limiting Toxicity (DLT):** Grade 3 diarrhea was the primary DLT in Phase I dose escalation (2/6 evaluable patients at `175 mg/day`; 3/21 at `150 mg/day`), establishing `150 mg/day` (21 days on / 7 days off) as the MTD/RP2D.
  - **Adverse Events & Class Risks:** High gastrointestinal toxicity burden (~46% diarrhea, ~23% nausea, ~18% vomiting, ~13% anorexia), rash (~10%), fatigue (~10%), and pan-PI3K/mTOR class liabilities (metabolic/glucose dysregulation via PI3Kα, immune suppression via PI3Kδ/γ, transient transaminase elevations, and pro-apoptotic cytotoxicity; `PMID:36849535`, `PMID:29688429`).

---

## 5. Conclusion
ZSTK-474 (`CAS 475110-96-4`) is rejected for ROCK2 aging repurposing (`REJECTED_CLINICAL_SAFETY`). Its nanomolar pan-Class I PI3K (`IC50` 4.6–49 nM) and mTOR (`IC50` 45 nM) inhibition, pro-apoptotic cytotoxicity, Phase I Grade 3 diarrhea DLTs, lack of regulatory approval/OTC status, and unverified ROCK2 activity preclude safe chronic or intermittent geroprotective deployment.