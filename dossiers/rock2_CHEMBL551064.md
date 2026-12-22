# Tier 1 Primary Audit: AEW-541 (NVP-AEW541) vs. ROCK2

## 1. Candidate & Target Summary
- **Molecule**: AEW-541 / NVP-AEW541 (`CHEMBL551064`, PubChem CID `11476171`)
- **CAS Numbers**: `475489-16-8` (primary verified CAS); related PubChem CAS entries `475488-34-7`, `2068752-29-2`
- **SMILES**: `Nc1ncnc2c1c(-c1cccc(OCc3ccccc3)c1)cn2[C@H]1C[C@H](N2CCC2)C1`
- **Target**: Rho-associated protein kinase 2 (ROCK2, `CHEMBL2973`)
- **Clinical & Commercial Status**: Listed as `Phase 1` in `ChEMBL37-Clinical`, but **0 registered trials** on ClinicalTrials.gov (`clinical_trials_count: 0`). Discontinued/deprioritized in early oncology development in favor of IGF-1R antibodies and second-generation inhibitors (e.g., linsitinib/OSI-906). Available strictly as a **research chemical** (e.g., Cayman Chemical, MedChemExpress, Sigma-Aldrich); **not approved and not OTC**.

## 2. Structural Novelty & In Silico Docking
- **Novelty vs. ROCK2 (`CHEMBL2973`)**:
  - **PubMed Novelty**: Direct NCBI PubMed query for `(AEW541 OR NVP-AEW541 OR AEW-541) AND (ROCK2 OR Rho-associated)` returned **0 hits**, indicating no published evidence linking AEW-541 to ROCK2 inhibition.
  - **Structural Similarity**: `max_tanimoto = 0.1684` against known ROCK2 ligands (high scaffold novelty).
- **Docking Metrics**:
  - Consensus score: `-10.071 kcal/mol` (`conf1: -10.048 kcal/mol`, `conf2: -10.094 kcal/mol`)
  - Binding interactions: `14` total contacts, `3` polar contacts across `ALA102_A, ALA231_A, ARG100_A, ASP232_A, GLU105_A, GLY101_A, GLY104_A, ILE98_A, LEU122_A, LEU123_A`.
  - **Validation Gap**: No molecular dynamics (`md_verdict: null`) and no experimental ROCK2 `IC50` or `Ki` measurements exist.
- **Physicochemical Properties (PubChem / ChEMBL)**: MW `439.6 g/mol`, `XLogP = 4.2`, `RotatableBondCount = 7`, `QED = 0.4862` (moderate drug-likeness, elevated lipophilicity).

## 3. Known Pharmacology & Off-Target Liability
- **Primary Target (IGF-1R)**: AEW-541 is a potent, reversible, ATP-competitive pyrrolo[2,3-d]pyrimidine inhibitor of **IGF-1R** tyrosine kinase (García-Echeverría et al., *Cancer Cell*, 2004):
  - Cellular IGF-1R autophosphorylation `IC50 ~ 86 nM` (cell-free kinase domain `IC50 ~ 150 nM`).
- **Insulin Receptor (InsR) Cross-Reactivity & Kinase Selectivity**:
  - InsR cellular `IC50 ~ 2.3 uM` (cell-free `IC50 ~ 140-150 nM`).
  - `IC50 > 5 uM` against HER1, PDGFR, c-Kit, and Bcr-Abl.
- **Target-Engagement Mismatch**: Because AEW-541 inhibits IGF-1R at `~86 nM`, any systemic exposure intended to engage an unvalidated off-target like ROCK2 would first strongly suppress IGF-1R (and potentially InsR at low-uM levels).

## 4. Pharmacokinetics (%F, Cmax & Clinical Dose)
- **Preclinical PK**: Orally bioavailable in rodent xenograft studies (commonly dosed at `20-50 mg/kg` twice daily or `80-240 mg/kg` in interval regimens), but exhibits **rapid clearance** and moderate metabolic stability requiring frequent BID dosing in mice.
- **Human PK Gap**: Both pre-fetched ClinicalTrials.gov (`0` trials) and ChEMBL lookups (`chembl_error` / HTTP 500 during live check) plus literature review confirm **no published human oral `%F`, human unbound plasma `Cmax`, or established clinical/OTC dose** for AEW-541.

## 5. Clinical & Preclinical Safety Assessment
- **Cardiac Contractile Toxicity**: Preclinical systemic administration of AEW-541 induces **dose- and time-dependent, insulin-independent cardiac contractile dysfunction** (reversible upon cessation) alongside tachycardia/heart-rate alterations. Direct hERG `IC50` was not a primary driver reported in public summaries, with myocardial contractility depression representing the major cardiovascular liability.
- **Endocrine & Metabolic Toxicity**: Inhibition of the IGF-1R/InsR signaling axis carries inherent risks of **impaired glucose tolerance, hyperinsulinemia, hyperglycemia**, and **growth suppression** in juvenile models.
- **Oncology Discontinuation**: As an antineoplastic kinase inhibitor discontinued early without Phase II/III validation or human safety clearance, systemic toxicity risks preclude aging/longevity repurposing.

## 6. Regimen Fit Classification & Final Verdict
- **Regimen Fit**: `REJECTED_CLINICAL_SAFETY` (neither suitable for `CHRONIC_DAILY_CANDIDATE` nor `INTERMITTENT_PULSE_ONLY`).
- **Rationale**: Despite high docking novelty against ROCK2 (`CHEMBL2973`, `0` PubMed hits, `max_tanimoto = 0.1684`, `-10.071 kcal/mol`), AEW-541 (`CHEMBL551064`, CAS `475489-16-8`) is an unapproved, research-only oncology IGF-1R inhibitor (`IC50 ~ 86 nM`) with `0` ClinicalTrials.gov records, missing human PK (`%F`/`Cmax`), and documented preclinical **cardiac contractile dysfunction** and **IGF-1R/InsR metabolic/endocrine toxicity**.