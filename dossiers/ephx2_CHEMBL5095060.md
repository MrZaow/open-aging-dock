# Tier 1 Primary Audit: Eciruciclib (`CHEMBL5095060`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

## 1. Executive Summary & Regimen Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging prophylaxis).
- **Rationale:** Eciruciclib (`BPI-1178`, CAS `1868086-40-1`, PubChem CID `118687700`) is an investigational Phase 1/2 antineoplastic **CDK4/6 inhibitor** (`IC50 = 0.84 nM` on CDK4/cyclin D1, `CHEMBL1907601`; `IC50 = 1.82 nM` on CDK6/cyclin D1, `CHEMBL2111455`). While it scored `-11.252 kcal/mol` in virtual docking against human sEH (`EPHX2`, `CHEMBL2409`, UniProt `P34913`), it has zero experimental sEH validation, is not approved or commercially/OTC available, lacks published human absolute oral bioavailability (`%F`) or unbound `Cmax` data, and carries unacceptable on-target oncology toxicities—most notably Grade ≥3 neutropenia (`~23% to >35%`), leukopenia, hypertriglyceridemia, and elevated ALT.

---

## 2. Target & Novelty Assessment (`EPHX2` / `CHEMBL2409`)
- **Target:** Human Soluble Epoxide Hydrolase (`EPHX2`, `CHEMBL2409`, UniProt `P34913` / `HYES_HUMAN`), a lipid-signaling and ER-stress-modulating enzyme whose expression and activity increase with tissue aging.
- **Literature & Patent/Trial Novelty:** Zero PubMed co-mentions (`pubmed_novelty = []`) and zero clinical trials linking eciruciclib (`BPI-1178`) to `EPHX2` or aging/longevity indications.
- **Structural & Docking Profile:**
  - `consensus_kcal`: `-11.252 kcal/mol` (`conf1 = -10.939 kcal/mol`, `conf2 = -11.565 kcal/mol`)
  - `max_tanimoto`: `0.1538` (chemically distant from known sEH ligands)
  - `qed`: `0.4085` | Contacts: `18` total, `3` polar (`ASP335_A, ASP496_A, GLN384_A, ILE363_A, LEU408_A, LEU499_A, LYS495_A, MET339_A, MET419_A, MET503_A`)
  - MD simulation status: Not performed (`md_verdict: null`, `md_rmsd_mean_A: null`, `md_interaction_kcal: null`).

---

## 3. ChEMBL Pharmacology & Off-Target Liability
Pre-fetched ChEMBL37 bioactivity data (`chembl_total_nM_records = 5`) confirm that eciruciclib is an ultra-potent primary CDK4/6 inhibitor with cytotoxic/antiproliferative potency in breast cancer lines and no recorded `EPHX2` (`CHEMBL2409`) activity:
- **CDK4/cyclin D1 (`CHEMBL1907601`):** `IC50 = 0.84 nM` (`pChEMBL = 9.08`)
- **CDK6/cyclin D1 (`CHEMBL2111455`):** `IC50 = 1.82 nM` (`pChEMBL = 8.74`)
- **Unchecked kinase/assay (`CHEMBL612545`):** `IC50 = 7.6 nM` (`pChEMBL = 8.12`)
- **MCF7 cell line (`CHEMBL387`):** `IC50 = 210.0 nM` (`pChEMBL = 6.68`)
- **MDA-MB-436 cell line (`CHEMBL4296465`):** `IC50 = 1658.0 nM` (`pChEMBL = 5.78`)

Any systemic concentration required to engage an unvalidated, low-similarity (`max_tanimoto = 0.1538`) off-target such as `EPHX2` would profoundly saturate CDK4/6 (`IC50 = 0.84–1.82 nM`), inducing G1 cell-cycle arrest in normal proliferating tissues.

---

## 4. Pharmacokinetics, Dosing & Commercial Status
- **Physicochemical Properties (PubChem CID `118687700`):** MW `488.6 g/mol`, `XLogP = 3.9`, rotatable bonds `7`.
- **Oral Bioavailability (`%F`) & Unbound `Cmax`:** Orally administered in clinical oncology trials (`200–400 mg/day` tested on 21-days-on/7-off or 28-day continuous cycles in `NCT04282031`). However, ChEMBL flags `oral: False` in structured metadata, and **peer-reviewed human absolute oral `%F`, plasma protein binding (`fu`), and unbound `Cmax` values are not publicly disclosed** (`pubmed_pk_safety = []`). Thus, unbound plasma `Cmax` vs. predicted `EPHX2` affinity cannot be verified.
- **CAS & Commercial Availability:** CAS `1868086-40-1` (`BPI-1178`, Beta Pharma). **Investigational only (`max_phase = 2.0`)**; no FDA/EMA marketing authorization and **no commercial or OTC availability**. Active/unknown-status oncology trials on ClinicalTrials.gov: `NCT04282031` (Phase 1/2, HR+/HER2- breast cancer and advanced solid tumors) and `NCT06362980` (Phase 1, NSCLC + osimertinib).

---

## 5. Clinical Safety & Toxicity Assessment
- **Myelosuppression (Class-Defining On-Target Toxicity):** In `NCT04282031` clinical disclosures, Grade ≥3 treatment-related adverse events were dominated by **decreased neutrophil count / neutropenia (`~23% to >35%` across cohorts)** and **decreased white blood cell (WBC) count**, driven by reversible G1 arrest of bone marrow hematopoietic progenitors via CDK4/6 inhibition.
- **Hepatic & Metabolic Signals:** Grade ≥3 **ALT elevation** (transaminitis/DILI risk signal) and **hypertriglyceridemia** were also reported in clinical cohorts.
- **Conclusion:** Because sub-nanomolar CDK4/6 inhibition (`IC50 = 0.84 nM`) causes severe myelosuppression and hepatic/metabolic AEs at clinically relevant exposures—and because `EPHX2` (`P34913`) inhibition is purely computational without experimental validation—eciruciclib is disqualified for chronic or intermittent aging-prevention repurposing (`REJECTED_CLINICAL_SAFETY`).