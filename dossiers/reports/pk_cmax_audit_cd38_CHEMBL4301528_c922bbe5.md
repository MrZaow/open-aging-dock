<!-- task_key=pk_cmax_audit:cd38_CHEMBL4301528 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL4301528` -> `cd38` (`cd38_CHEMBL4301528`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Status & Absence of Human PK Evidence
- **Catalog / Preclinical Identity**: `CHEMBL4301528` (`PubChem CID 145947114`, `(3R)-N-[(1R)-1-naphthalen-1-ylethyl]-1-[3-(trifluoromethyl)phenyl]pyrrolidin-3-amine`, `InChIKey CANQNTHVLCZCLU-VQIMIIECSA-N`) is the free base of the identical `(R,R)` dihydrochloride salt **`CHEMBL4125688`** (`max_phase=None`, `oral=false`).
- **ClinicalTrials.gov, OpenFDA & EuropePMC**: ClinicalTrials.gov v2 returned `0` studies, OpenFDA returned `404 Not Found`, and EuropePMC ID/InChIKey search returned `0` hits (`PMID:29724589`).
- **Human PK Parameters**: `0` human dosing, `0` oral `%F`, `0` human `Cmax`, `0` `fu`, and `0` `t1/2` data.

## 2. RDKit Physicochemical & Structural Alert Profile
- **RDKit Descriptors**: `MW 384.45`, **`ALogP 5.79` (`1` Ro5 violation)**, **`TPSA 15.27 Å²`**, `HBD 1`, `HBA 2`, `RotB 4`, `QED 0.6126`, `Fsp3 0.304`.
- **Structural Alerts**: `0` RDKit FilterCatalog alerts, but extreme lipophilic basic amine (`ALogP 5.79`, `TPSA 15.27 Å²`) carries canonical hERG/phospholipidosis liability.

## 3. ChEMBL Salt-Form Bioactivity & Safety Blocker Rationale
- **Identical Salt `CHEMBL4125688` (`doc=CHEMBL4118154`, `PMID:29724589`)**:
  - **Potent Off-Target `CaSR`**: Rat parathyroid **`CaSR` (`CHEMBL2516`) `IC50 = 9.7 nM` (`pChEMBL = 8.01`)** (PTH suppression / hypocalcemia risk) and human `CaSR` (`CHEMBL1878`) `EC50 = 430.0 nM` (`pChEMBL = 6.37`).
  - **CYP2D6 DDI & Extreme Clearance**: **`CYP2D6` (`CHEMBL289`) inhibition `60.0%` at `1 µM`** (`3.0%` at `0.1 µM`), and **extreme hepatic microsomal clearance (`CHEMBL612558`): `HLM CL = 421.0 mL/min/g`**, `RLM CL = 302.0 mL/min/g`. (Diastereomer `CHEMBL4127153` shows `CaSR IC50 = 13.1 nM`, `CYP2D6 85.1–87.5%` at `0.1–1 µM`, `HLM CL = 171.0 mL/min/g`.) Zero `CD38` or `hERG` data (docking `-10.769 kcal/mol`).
- **Audit Conclusion**: Potent `9.7 nM` CaSR endocrine off-target, `60%` CYP2D6 inhibition, extreme `421 mL/min/g` HLM clearance, and `ALogP 5.79`/`TPSA 15.27` mandate `PK_SAFETY_BLOCK`.