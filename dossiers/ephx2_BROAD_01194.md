## Executive Summary — CM-4620 (Zegocractin / Auxora) vs. sEH / EPHX2 (`CHEMBL2409`)

**Verdict:** `UNCERTAIN_NEEDS_DATA`  
**Regimen Classification:** `INTERMITTENT_PULSE_ONLY`  
**Identifiers:** CAS `1713240-67-5` | PubChem `CID:122507647` | ChEMBL `CHEMBL4753998` (`ZEGOCRACTIN`) | Target `CHEMBL2409` (UniProt `P34913`, Bifunctional epoxide hydrolase 2)  
**SMILES:** `Cc1cccc(F)c1C(=O)Nc1cnc(-c2cc3c(cc2Cl)OC(F)(F)O3)cn1`

---

### 1. Target Novelty & Computational Binding Profile
- **PubMed Novelty:** An NCBI E-utilities PubMed search for `(CM-4620 OR CM4620 OR Auxora OR zegocractin) AND (EPHX2 OR "epoxide hydrolase" OR sEH)` returned **0 publications**, confirming complete literature novelty for CM-4620 against soluble epoxide hydrolase (`EPHX2`, UniProt `P34913`). By contrast, 35 PubMed records exist for CM-4620/zegocractin/Auxora in calcium signaling and acute inflammation (e.g., `PMID:41938843`, `PMID:42518274`, `PMID:42586486`, `PMID:42766407`).
- **Structural Novelty:** Very low similarity to known `CHEMBL2409` ligands (`max_tanimoto = 0.1875`), with favorable drug-likeness (`QED = 0.6561`, MW `421.8 Da`, `0` Ro5 violations).
- **Docking & Molecular Dynamics:** Strong consensus docking affinity (`-11.847 kcal/mol`; conformers `-11.832` and `-11.861 kcal/mol`) with `11` total contacts (`7` polar) engaging active-site residues (`ASP335_A`, `TYR383_A`, `TYR466_A`, `GLN384_A`, `TRP336_A`, `PHE381_A`, `MET419_A`, `LEU408_A`, `LEU499_A`, `TRP525_A`). Molecular dynamics confirms a `STABLE_BINDER` (`mean RMSD = 1.61 Å`, `md_interaction_kcal = -30.05 kcal/mol`).
- **Critical Gap:** No experimental `EPHX2` enzymatic `IC50` or `Ki` has been measured in ChEMBL or published literature.

---

### 2. ChEMBL Pharmacology & Off-Target Liabilities
- **Primary Mechanism (`CHEMBL4753998`):** CM-4620 is an investigational Phase 2 (`max_phase = 2.0`) selective inhibitor of store-operated calcium entry (SOCE) via CRAC channels:
  - **`ORAI1/STIM1` (`CHEMBL3832644`):** `IC50 = 119.0 nM`
  - **`ORAI2/STIM1` (`CHEMBL4888450`):** `IC50 = 895.0 nM` (~7.5-fold selectivity for Orai1 over Orai2)
  - Suppresses human PBMC cytokine release at submicromolar concentrations (~47 nM to >950 nM).
- **Cell Viability Screens:** HEK-293T (`CHEMBL3706568`, growth rate `-0.48` to `0.34`) and U2OS (`CHEMBL615023`, growth rate `-0.79` to `0.26`) panels show growth modulation without a dedicated cytotoxicity `CC50` flag in `CHEMBL4753998`.
- **Translational Off-Target Concern:** Potent `119.0 nM` `ORAI1/STIM1` blockade is an intrinsic pharmacological liability for chronic geroprotective dosing, as sustained systemic CRAC inhibition impairs T-cell/adaptive immune signaling and could increase infection risk (analogous to Orai1 loss-of-function channelopathies).

---

### 3. Human Oral Bioavailability (%F), PK & Unbound Cmax vs. Affinity
- **Formulation & Oral `%F` Gap:** CM-4620 is highly lipophilic (`XLogP = 4.3`, ChEMBL `ALogP = 4.82`, `PSA = 73.34 Å²`) and **practically insoluble in water (`<0.1 mg/mL`)**. In ChEMBL, `oral = False`, and all clinical development uses **Auxora**, an **intravenous (IV) lipid nanoemulsion**. Human oral bioavailability (`%F`) and human gut/liver first-pass metabolism are **uncharacterized** (oral dosing has only been tested preclinically in animal models, while CalciMedica advanced separate analogues such as CM5480 for oral delivery).
- **Clinical Dosing & Exposure vs. Predicted Affinity:** In the Phase 2b CARPO trial (`NCT04681066`, `PMID:41938843`), patients received `0.5`, `1.0`, or `2.0 mg/kg` IV once daily for 3 days (or `2.0 mg/kg` day 1 followed by `1.6 mg/kg` maintenance in earlier cohorts). Population PK models indicate a 3-compartment profile with increased volume of distribution (`Vd`) in high-hematocrit/SIRS patients, but **quantitative human unbound plasma `Cmax` (`fu * Cmax`) and plasma protein binding (`fu`) are not publicly disclosed** in PubMed or ChEMBL. Consequently, free plasma concentrations cannot be quantitatively benchmarked against `EPHX2` binding or `ORAI1` (`IC50 = 119.0 nM`).

---

### 4. Clinical Safety & Commercial / OTC Availability
- **Clinical Trial Landscape (5 ClinicalTrials.gov records):**
  - `NCT04681066` (Phase 2b, COMPLETED; `PMID:41938843`, n=216): IV zegocractin x3 days in acute pancreatitis with SIRS showed a favorable short-term safety profile, mild-to-moderate TEAEs, and no excess SAEs vs. placebo.
  - `NCT03709342` (Phase 2, COMPLETED): Acute pancreatitis PK/PD study.
  - `NCT04195347` (Phase 1/2, RECRUITING): Asparaginase-associated pancreatitis.
  - `NCT04661540` (TERMINATED) and `NCT05171920` (WITHDRAWN): Critical COVID-19 pneumonia.
- **Safety Flags:** `black_box_warning = 0` in ChEMBL; no human DILI, hERG, or carcinogenicity signals reported in acute 3-day Phase 2 trials, though chronic multi-month safety in humans is completely untested and sustained `ORAI1` suppression poses immunosuppression risks.
- **CAS & Commercial Availability:** CAS `1713240-67-5` is verified (`CID:122507647`). CM-4620 is **not FDA-approved and not OTC**; it is strictly an investigational Phase 2 IV drug (CalciMedica) sold commercially only as a laboratory research reagent.

---

### 5. Recommended Next Steps
1. Run an in vitro human recombinant sEH (`EPHX2`, UniProt `P34913`) enzymatic `IC50`/`Ki` assay to confirm whether CM-4620 inhibits `EPHX2` below its `119.0 nM` `ORAI1/STIM1` threshold.
2. Determine human plasma protein binding (`fu`), hepatocyte clearance, and oral bioavailability (`%F`) if non-IV intermittent dosing is considered; otherwise classify as `INTERMITTENT_PULSE_ONLY`.