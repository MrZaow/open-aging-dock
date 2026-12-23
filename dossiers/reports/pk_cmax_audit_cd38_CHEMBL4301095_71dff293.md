<!-- task_key=pk_cmax_audit:cd38_CHEMBL4301095 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL4301095` -> `cd38` (`cd38_CHEMBL4301095`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Absence of Human PK Evidence
- **Catalog / Preclinical Identity**: `CHEMBL4301095` (`PubChem CID 145947022`, `N-(1-methyl-2-oxo-3,4-dihydroquinolin-7-yl)-4-phenyl-3-(pyrrolidin-1-ylmethyl)benzamide`, `InChIKey RDKKSQWSEUAZEH-UHFFFAOYSA-N`) is the free base of `CHEMBL4127696` (`.Cl` salt; `max_phase=None`, `oral=false`).
- **ClinicalTrials.gov, OpenFDA & EuropePMC**: ClinicalTrials.gov v2 returned `0` studies, OpenFDA returned `404 Not Found`, and EuropePMC ID/InChIKey search returned `0` hits (`CHEMBL4127696` source `PMID:29887511`).
- **Human PK Parameters**: `0` human trials, `0` oral `%F`, `0` human `Cmax`, `0` `fu`, and `0` `t1/2` data.

## 2. RDKit Physicochemical & Structural Alert Profile
- **RDKit Descriptors**: `MW 439.56`, **`ALogP 5.11` (`1` Ro5 violation)**, `TPSA 52.65 Å²`, `HBD 1`, `HBA 3`, `RotB 5`, `QED 0.6010`, `Fsp3 0.286`.
- **Structural Alerts**: `0` alerts across all 11 RDKit FilterCatalogs (`PAINS = 0`, `BRENK = 0`).

## 3. ChEMBL Bioactivity & Salt-Form Evidence
- **Direct vs. Salt (`CHEMBL4127696`)**: `CHEMBL4301095` has `0` direct ChEMBL activities. Its HCl salt `CHEMBL4127696` (`doc=CHEMBL4118266`, `PMID:29887511`) shows micromolar human **TRPV1 (`CHEMBL4794`) `[3H]RTX` displacement `IC50 = 1,300.0 nM` (`pChEMBL = 5.89`)** and `2.0%` agonist flux at `1 µM`, while pH 6.8 solubility, CYP3A4 TDI, and HLM `CLH` are flagged `"Not Determined"` in ChEMBL (piperidine analog `CHEMBL4129437` has `TRPV1 IC50 = 72.0 nM` and `CL = 130.0 mL/min/kg`). Zero `CD38` or `hERG` data (docking `-10.802 kcal/mol`).
- **Audit Conclusion**: High lipophilicity (`ALogP 5.11`), `0` RDKit alerts, micromolar TRPV1 off-target (`1,300 nM`), and `0` human PK/Cmax/fu/%F data support `PK_LOW_EXPOSURE`.