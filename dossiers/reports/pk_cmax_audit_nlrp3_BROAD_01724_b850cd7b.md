<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01724 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: ETP-46464 -> NLRP3 (`nlrp3_BROAD_01724`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Preclinical PK and Physicochemical Limitations
- **Clinical Status**: Strictly preclinical imidazoquinoxaline/lactone tool (`CHEMBL3334621`, `max_phase=None`, `0` ClinicalTrials.gov studies, OpenFDA `404`).
- **Human & Animal PK**: **Zero human `%F`, plasma `Cmax`, `fu`, `t1/2`, or CSF/BBB PK** values exist (`5` PubMed Title/Abstract papers, all in vitro/preclinical). Poor drug-likeness (**`ALogP 7.04`**, `1` Ro5 violation, **`QED 0.28`**, `MW 470.53`, `PSA 79.11 A^2`, `HBD 0`) severely restricts aqueous solubility and systemic oral exposure.

## 2. ChEMBL Potency, DDR Toxicity, and Cytotoxicity
- **Multi-PIKK Kinase Potency (`7` potent ChEMBL records)**: Sub-nanomolar **`mTOR` (`CHEMBL2842`, `IC50 = 0.6 nM`, `pChEMBL = 9.22`)** and nanomolar **`ATR` (`CHEMBL5024`, `IC50 = 14.0 nM`, `pChEMBL = 7.85`)** inhibitor (`PMID:24893124`), plus **`DNA-PKcs` (`IC50 = 36.0 nM`)**, **`PI3K-alpha` (`IC50 = 170.0 nM`)**, and **`ATM` (`IC50 = 545.0 nM`)** (`PMID:37438997`). Zero experimental `NLRP3` bioactivity; docking `-10.998 kcal/mol` (`STABLE_BINDER`, `1.963 A`).
- **Cytotoxicity & Genome-Stability Liability**: Directly **cytotoxic in human `HepG2` cells (`relative IC50 = 7,000 nM` = `7.0 uM`)** via CellTiter-Glo (ChEMBL). Pharmacological `ATR` inhibition (`14 nM`) disrupts DNA damage response (`DDR`), replication stress tolerance (`PMID:26438152`), **cytokinetic midbody abscission and genome stability** (`PMID:35754741`), and `IRF1`-mediated innate interferon responses (`PMID:24799566`), while `mTOR` (`0.6 nM`) and `PI3Ka` (`170 nM`) blockade cause broad metabolic/immunosuppressive toxicity.

## 3. Audit Rationale
- **Conclusion**: Extreme lipophilicity (`ALogP 7.04`, `QED 0.28`), zero human PK, `0.6 nM` mTOR / `14 nM` ATR / `36 nM` DNA-PK polypharmacology (`PMID:24893124`, `PMID:37438997`), and `HepG2` cytotoxicity (`IC50 = 7.0 uM`) impose `PK_SAFETY_BLOCK`.