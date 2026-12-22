<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL124873 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL124873` (`CHEMBL124873`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### RDKit Physicochemical & Structural Alert Profile
- **MW**: 334.42 Da | **ALogP**: 3.97 | **TPSA**: 56.33 A^2
- **HBD / HBA / RotB**: 2 / 2 / 3 | **Ro5 violations**: 0
- **QED**: 0.7613 | **Fsp3**: 0.286 | **Rings (Aromatic)**: 4 (3)
- **PAINS**: None (0) | **BRENK**: None (0)
- **InChIKey**: `ADXKROCQFVLHGK-UHFFFAOYSA-N`

### Human Clinical & Pharmacokinetic Evidence
- **Development Phase**: Preclinical / Catalog (`max_phase = null` in ChEMBL; PubChem CID `9902229`)
- **Human Trials / Regulatory**: 0 studies in ClinicalTrials.gov v2, 0 OpenFDA drug labels/events, 0 EuropePMC human PK articles
- **Human PK Parameters**: Cmax = N/A (0 human PK data); plasma protein binding fu = N/A; oral bioavailability %F = N/A; t1/2 = N/A

### ChEMBL & PubChem Bioactivity / ADMET
- **ChEMBL (`CHEMBL124873`, 4 records, `PMID:14552795` 2003 & `PMID:17290978` 2007)**:
  - Human NMDA receptor (`CHEMBL2094124`, `[3H]Ro-256981` binding): **`IC50 = 18.0 nM`** (`pChEMBL = 7.75`).
  - Human `GRIN1/GRIN2B` (`CHEMBL1907603`, Ca2+ influx): **`IC50 = 39.0 nM`** (`pChEMBL = 7.41`).
  - Rat NMDA NR2B (`CHEMBL311`, cortical Ca2+ influx): **`IC50 = 16.0 nM`** (`pChEMBL = 7.80`).
  - Rat NMDA NR2B (`CHEMBL311`, forebrain `[3H]Ro-256981` binding): **`IC50 = 18.0 nM`** (`pChEMBL = 7.75`).
- **PubChem (`CID 9902229`, `BDBM50134653`, 11 bioassays)**: active in `AID 143378` (`0.039 uM`), `AID 143455` (`0.018 uM`), and `AID 280088` (`0.016 uM`). Zero 15-PGDH, hERG, or human PK data.

### PK & Safety Rationale
Assigned **`PK_SAFETY_BLOCK`**: despite 0 PAINS/BRENK alerts and clean Ro5 metrics (`MW 334.42`, `ALogP 3.97`, `TPSA 56.33`, `QED 0.7613`), `CHEMBL124873` is a picomolar-to-low-nanomolar human NMDA NR2B antagonist (`IC50 = 18.0 nM` binding, `39.0 nM` functional, `PMID:14552795`, `PMID:17290978`). Systemic free Cmax in the nanomolar range would cause potent CNS NMDA NR2B blockade (psychotomimetic/motor neurotoxicity), creating an insurmountable safety block.
