# Primary Scientific Audit: Frevecitinib (`CHEMBL6068013`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Verdict
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** **`INTERMITTENT_PULSE_ONLY`** *(provisional; `CHRONIC_DAILY_CANDIDATE` is ruled out due to unverified ROCK2 activity, undisclosed systemic PK, and potent pan-JAK off-target risk; systemic oral use could warrant `REJECTED_CLINICAL_SAFETY` if pan-JAK immunosuppression/cytopenia cannot be avoided).*
- **Target:** Rho-associated protein kinase 2 (**ROCK2**, `CHEMBL2973`, UniProt `O75116`), a validated fibrotic/senescence-adjacent kinase targeted clinically by belumosudil (`PMID:35535812`).
- **Candidate:** **Frevecitinib** (`CHEMBL6068013`, `KN-002`, `VR-588`, PubChem CID `67123870`, CAS `1299417-07-4`), MW `415.46` g/mol, `XLogP = 0.9` (ChEMBL `alogp = 2.13`), TPSA `101.22` Å², 0 Ro5 violations, QED `0.5102`.

---

## 2. Docking & Structural Novelty
- **Predicted Affinity:** Consensus `-10.147 kcal/mol` (`conf1 = -10.21 kcal/mol`, `conf2 = -10.084 kcal/mol`), `12` contacts (`2` polar) engaging the ROCK2 ATP-binding pocket (`ALA102_A, ALA231_A, ARG100_A, ASP218_A, ASP232_A, GLY101_A, LEU123_A, LEU221_A, LYS121_A, MET169_A`).
- **Scaffold Novelty:** Low Tanimoto similarity (`max_tanimoto = 0.1782`) to known `CHEMBL2973` ligands, driven by its cyanoacetyl-piperidine pan-JAK hinge scaffold rather than an established ROCK2 pharmacophore.
- **PubMed Novelty:** **0 PubMed records** (`0` PMIDs) link Frevecitinib (`KN-002` / `VR-588`) to ROCK2, aging, senescence, or longevity.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
- **ChEMBL Bioactivity Coverage:** `0` quantitative `IC50`/`Ki`/`Kd` records (`chembl_total_nM_records = 0`) and `0` curated mechanism entries in ChEMBL for `CHEMBL6068013` (`max_phase = 2.0`, `oral = false`, `parenteral = false`, `topical = false`).
- **Known Primary Targets (Literature / ERS Congress Data):** Frevecitinib is a **lung-selective pan-JAK inhibitor** developed by Kinaset Therapeutics for inhaled respiratory disease, with low-nanomolar biochemical potency across all four JAK isoforms:
  - **JAK2:** `IC50 ~0.7 nM`
  - **JAK3:** `IC50 ~2.1 nM`
  - **JAK1:** `IC50 ~4.2 nM`
  - **TYK2:** `IC50 ~6.0 nM`
  - **Whole-blood cellular pSTAT:** `IC50 ~29 nM` (IL-2/JAK1/3) and `~62 nM` (IL-6/JAK2/TYK2).
- **Target Validation Gap:** There is **no experimental `IC50` or `Ki`** demonstrating inhibition of ROCK2 (`O75116`). Docking at `-10.147 kcal/mol` likely reflects generic ATP-pocket complementarity of a kinase hinge binder rather than selective ROCK2 engagement over `0.7–6.0 nM` pan-JAK activity.

---

## 4. Human Pharmacokinetics, Oral Bioavailability (%F) & Exposure Gap
- **Route of Administration:** Developed exclusively as an **inhaled dry powder (DPI)** (`NCT05006521` completed Phase 1 SAD/MAD up to `4 mg BID × 10 days`; `NCT07532265` PANAIRAMA Phase 2b recruiting, 3 DPI doses over 12 weeks in severe asthma).
- **Oral %F & First-Pass Metabolism:** Quantitative human oral bioavailability (`%F`), gut-liver first-pass extraction, and numeric unbound plasma `Cmax` are **not publicly disclosed** (`0` PubMed PK papers).
- **Exposure vs. Affinity Mismatch:** Inhaled Frevecitinib is deliberately engineered for high lung tissue retention and **minimal systemic plasma `Cmax`** (kept below pharmacologically active systemic concentrations, i.e., below the `~29–62 nM` whole-blood JAK cellular window). Consequently, even if ROCK2 binding occurred in the nanomolar range, the approved/clinical DPI regimen would **not** achieve systemic ROCK2 target engagement outside the lung, and oral systemic PK remains uncharacterized.

---

## 5. Clinical Safety & Commercial Status
- **Observed Clinical Tolerability:** In ChEMBL, `withdrawn_flag = false` and `black_box_warning = 0`. Phase 1/1b inhaled dosing (`NCT05006521`) reported acceptable short-term tolerability and FeNO reduction without overt systemic JAK adverse events due to minimal systemic spillover.
- **Systemic Safety Gaps:** No public hERG, DILI, genotoxicity, or carcinogenicity datasets exist (`0` PubMed safety PMIDs). Crucially, if pushed to systemic plasma exposure (`>1–30 nM` unbound) for a systemic ROCK2 aging indication, potent **JAK2 (`0.7 nM`) and pan-JAK** inhibition introduces severe class liabilities (cytopenias/myelosuppression, serious infections, MACE, thrombosis, malignancy).
- **CAS & Availability:** CAS `1299417-07-4` verified (PubChem CID `67123870`). **Not OTC and not FDA/EMA approved**; available solely as an investigational research compound (e.g., MedChemExpress `HY-159536`).

---

## 6. Key Next Data Required
1. Biochemical kinase assay (`IC50`/`Ki`) against human ROCK2 (`UniProt O75116` / `CHEMBL2973`) and selectivity ratio vs. JAK1/JAK2/JAK3/TYK2.
2. Human oral bioavailability (`%F`), `fu`, and unbound plasma `Cmax` data (or pulmonary-only fibrosis scope if kept inhaled).
3. hERG, hepatotoxicity (DILI), and systemic hematologic safety margin if systemic dosing is ever contemplated.