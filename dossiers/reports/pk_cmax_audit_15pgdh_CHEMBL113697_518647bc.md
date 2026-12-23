<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL113697 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL113697` -> `15pgdh` (`15pgdh_CHEMBL113697`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Status & Absence of Human PK Evidence
- **Catalog / Preclinical Identity**: `CHEMBL113697` (`PubChem CID 10832383`, `6-[4-(4-benzylpiperidin-1-yl)but-1-ynyl]-3H-1,3-benzoxazol-2-one`, `InChIKey XSDFIKYRYXOSHQ-UHFFFAOYSA-N`) is a preclinical 1-(heteroarylalkynyl)-4-benzylpiperidine (`max_phase=None`, `oral=false`).
- **ClinicalTrials.gov, OpenFDA & EuropePMC**: ClinicalTrials.gov v2 returned `0` studies, OpenFDA returned `404 Not Found`, and EuropePMC ID/InChIKey search returned `0` hits (`1` ChEMBL paper `PMID:10978188`).
- **Human PK Parameters**: `0` human dosing, `0` oral `%F`, `0` human `Cmax`, `0` `fu`, and `0` `t1/2` data.

## 2. RDKit Physicochemical & Structural Alert Profile
- **RDKit Descriptors**: `MW 360.46`, `ALogP 4.23`, `TPSA 49.50 Å²`, `HBD 1`, `HBA 4`, `RotB 4`, `0` Ro5 violations, `QED 0.7076`, `Fsp3 0.348`.
- **Structural Alerts**: `PAINS = 0`, but carries **`BRENK: ["triple_bond"]`** and **`CHEMBL_Dundee: ["triple bond"]`**.

## 3. ChEMBL Bioactivity & Safety Blocker Rationale
- **ChEMBL (`CHEMBL113697`)**: `3` human **NMDA 1 (`CHEMBL2015`)** oocyte electrophysiology records (`doc=CHEMBL1133639`, `PMID:10978188`, PubChem `AID 143243`): **potent `NR1A/2AB` inhibition `IC50 = 120.0 nM` (`pChEMBL = 6.92`)**, vs `NR1A/2A` `IC50 = 39,000.0 nM` and `NR1A/2C` `IC50 > 100,000.0 nM` (analog `CHEMBL116224` `110.0 nM`, `CHEMBL113750` `15,000.0 nM`; `CHEMBL121967` D4 `Ki = 2,700.0 nM`, `PMID:10479303`). Zero `15-PGDH` or `hERG` data (docking `-10.812 kcal/mol`).
- **Audit Conclusion**: Potent CNS-penetrant (`TPSA 49.50 Å²`, `ALogP 4.23`) `120 nM` NMDA NR1A/2B excitatory receptor blockade plus `BRENK` `triple_bond` alert forces `PK_SAFETY_BLOCK`.