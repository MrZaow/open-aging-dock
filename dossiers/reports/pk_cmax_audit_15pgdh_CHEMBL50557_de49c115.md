<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL50557 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL50557` -> `15pgdh` (`15pgdh_CHEMBL50557`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Status & Absence of Human PK Evidence
- **Catalog / Preclinical Identity**: `CHEMBL50557` (`PubChem CID 22393307`, `1-(3-cyanophenyl)-3-[3-[4-[(2-fluorophenyl)methyl]piperidin-1-yl]propyl]urea`, `InChIKey KLCUVTDKNOWQIN-UHFFFAOYSA-N`) is a preclinical 4-benzylpiperidin-1-yl-propylurea (`max_phase=None`, `oral=false`).
- **ClinicalTrials.gov, OpenFDA & EuropePMC**: ClinicalTrials.gov v2 returned `0` studies, OpenFDA returned `404 Not Found`, and EuropePMC ID/InChIKey search returned `0` hits (`1` ChEMBL paper `PMID:12067561`).
- **Human PK Parameters**: `0` human dosing, `0` oral `%F`, `0` human `Cmax`, `0` `fu`, and `0` `t1/2` data.

## 2. RDKit Physicochemical & Structural Alert Profile
- **RDKit Descriptors**: `MW 394.49`, `ALogP 4.16`, `TPSA 68.16 Å²`, `HBD 2`, `HBA 3`, `RotB 7`, `0` Ro5 violations, `QED 0.6930`, `Fsp3 0.391`.
- **Structural Alerts**: `PAINS = 0`, `CHEMBL_Glaxo = 0`; carries `BRENK: ["Aliphatic_long_chain"]`, `CHEMBL_Dundee: ["Aliphatic long chain"]`, and `CHEMBL_MLSMR: ["Long aliphatic chain"]`.

## 3. ChEMBL Bioactivity & Safety Blocker Rationale
- **ChEMBL (`CHEMBL50557`)**: `1` direct record (`doc=CHEMBL1136024`, `PMID:12067561`, PubChem `AID 42346`): potent human **C-C chemokine receptor type 3 (`CCR3`, `CHEMBL3473`)** `[125I]-eotaxin` displacement **`IC50 = 200.0 nM` (`pChEMBL = 6.70`)**. Zero `15-PGDH` or `hERG` data (docking `-10.777 kcal/mol`).
- **Audit Conclusion**: Sub-micromolar (`200.0 nM`) human `CCR3` immune GPCR off-target pharmacology plus `BRENK` aliphatic chain liability and `0` human PK/15-PGDH data mandate `PK_SAFETY_BLOCK`.