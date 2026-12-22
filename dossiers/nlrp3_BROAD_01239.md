# Primary Scientific Audit: CPI-1205 (`nlrp3_BROAD_01239`) vs. NLRP3

## 1. Executive Summary & Regimen Classification
- **Candidate**: CPI-1205 (lirametostat; `BROAD_01239`; `CHEMBL4297463`; PubChem CID `78320408`; CAS `1621862-70-1`)
- **Target**: NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`; `CHEMBL1741208`; UniProt `Q96P20`)
- **Verdict**: `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification**: **`INTERMITTENT_PULSE_ONLY`** (with **`CHRONIC_DAILY_CANDIDATE` explicitly ruled out**). CPI-1205 is a potent, nanomolar catalytic inhibitor of the epigenetic methyltransferase EZH2 (`IC50 = 2.2 nM`, `EC50 = 28.0–32.0 nM`; `PMID:27739677`, `PMID:32551002`) with no published NLRP3 experimental data (`0` PubMed hits) and no publicly disclosed human `Cmax` or `%F` values across its completed Phase 1/2 oncology trials. While computationally novel and stable in MD against NLRP3 (`-9.748 kcal/mol`, RMSD `0.903 Å`), chronic daily dosing would cause profound off-target PRC2/H3K27me3 depletion across healthy tissues.

---

## 2. Computational Binding & PubMed Novelty
- **Structure-Based Metrics**: Consensus docking score of **`-9.748 kcal/mol`** (`conf1_kcal = -9.783`, `conf2_kcal = -9.713`), `15` binding contacts (`4` polar) spanning `ALA227_A`, `ALA228_A`, `ARG351_A`, `ARG578_A`, `ASP662_A`, `GLN624_A`, `GLU629_A`, `ILE411_A`, `ILE574_A`, and `LEU628_A`. MD classifies CPI-1205 as `STABLE_BINDER` (`md_rmsd_mean_A = 0.903 Å`, `md_interaction_kcal = -45.97 kcal/mol`).
- **Scaffold Novelty**: `max_tanimoto = 0.2308` vs. known NLRP3 ligands.
- **Literature Novelty**: NCBI PubMed query `(CPI-1205 OR lirametostat) AND (NLRP3 OR inflammasome)` returned **`0` publications**. Literature linking CPI-1205 (`PMID:30338896`, `PMID:29473431`, `PMID:27739677`, `PMID:32551002`) focuses exclusively on EZH2 inhibition in oncology; no direct NLRP3 biochemical or cellular assay exists in ChEMBL or PubMed.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
In ChEMBL (`CHEMBL4297463`, Max Phase `1.0`), CPI-1205 exhibits extreme potency on epigenetic histone methyltransferases (`PMID:27739677`, `PMID:32551002`):
- **EZH2 (`CHEMBL2189110`)**: Wild-type biochemical `IC50 = 2.2 nM` and `31.0 nM`; Y641F mutant `IC50 = 3.1 nM` and `22.0 nM`; SPA affinity `IC50 = 2.0 nM`; cellular H3K27me3 reduction in HeLa (72 h) `EC50 = 28.0–32.0 nM`; target residence time `4.5 hr`.
- **EZH1**: Biochemical `IC50 = 52.0 nM`.
- **Oncology Cell Growth**: `KARPAS-422` (EZH2 Y641N mutant lymphoma, `CHEMBL2366368`) `GI50 = 436.0 nM`, `TGI = 97.0%`.
- **CYP Panel (`CHEMBL4765232`)**: CYP3A4 `0.0%`, CYP2D6 `9.5%`, CYP1A2 `15.0%`, CYP2C8 `41.0%` inhibition. No ChEMBL hERG data are available.
- **Selectivity Risk**: Achieving micromolar/sub-micromolar exposure to engage NLRP3 (`Q96P20`) would massively exceed the `2.2–32.0 nM` EZH2 and `52.0 nM` EZH1 inhibitory thresholds, causing systemic H3K27me3 chromatin loss.

---

## 4. Pharmacokinetics, Oral Bioavailability & Human Exposure Gap
- **Physicochemical Profile**: MW `518.6 Da`, `XLogP = 4.3`, `7` rotatable bonds, `QED = 0.4746`.
- **Preclinical PK (`CHEMBL4765232`, `PMID:27739677`)**:
  - **Oral Bioavailability (`%F`)**: `100.0%` in Balb/c mouse (100 mg/kg PO, pH 3–4; total `Cmax = 67360.0 nM`, unbound `fCmax = 1.41 uM`), `44.6%` in Sprague-Dawley rat (25 mg/kg PO; `Cmax = 5880.0 nM`), and `46.2%` in Beagle dog (5 mg/kg PO; `Cmax = 1240.0 nM`).
  - **Protein Binding & Clearance**: `PPB = 89.9%–97.9%`; in vivo `CL = 23.5–241.67 mL/min/kg` and hepatic microsomal `CLH = 73.9–159.0 uL/min`.
- **Human PK Gap**: Consistent with rapid first-pass/systemic clearance, Phase 1b/2 ProSTAR (`NCT03480646`) required **`800 mg TID`** (`2400 mg/day`) or CYP3A-boosted **`400 mg BID + cobicistat 150 mg BID`**. However, numerical human `%F`, `Cmax`, and unbound `fCmax` are **not posted** in `NCT02395601`, `NCT03525795`, or `NCT03480646`, preventing quantitative `fCmax / NLRP3 IC50` margin assessment.

---

## 5. Clinical Safety, CAS Verification & Commercial Status
- **Completed Clinical Trials**: `NCT02395601` (Phase 1, B-cell lymphomas; no posted results), `NCT03525795` (ORIOn-E, Phase 1 solid tumors + ipilimumab; no posted results), and `NCT03480646` (ProSTAR, Phase 1b/2 mCRPC + enzalutamide/abiraterone; posted results).
- **Clinical Safety Findings (`NCT03480646`)**: High frequency of GI and constitutional events across combination arms (diarrhoea `82`, fatigue `82`, nausea `58`, decreased appetite `35`, vomiting `22`, arthralgia `32`), alongside serious events including pneumonia (`2`), UTI (`2`), cerebrovascular accident (`2`), acute coronary syndrome (`1`), congestive cardiac failure (`1`), and malignant neoplasm (`1`), confounded by advanced mCRPC and anti-androgen/cobicistat co-administration. No FDA black-box warning exists because the drug remains unapproved.
- **Commercial / OTC Availability**: CAS `1621862-70-1` is verified. CPI-1205 is an investigational oncology drug (no FDA approval, **not OTC**), available solely as a research reagent.

---

## 6. Critical Next Steps to Resolve Audit
1. Measure direct biochemical/cellular **NLRP3 (`Q96P20`) `IC50` / IL-1β inhibition** for CPI-1205 (`CHEMBL4297463`).
2. Obtain human unbound `fCmax` from `400–800 mg` dosing cohorts (`NCT02395601` / `NCT03480646`) and evaluate whether any NLRP3 efficacy window exists below EZH2 (`IC50 = 2.2 nM`) / EZH1 (`IC50 = 52.0 nM`) chromatin-depleting exposures; if not, escalate to `REJECTED_CLINICAL_SAFETY`.