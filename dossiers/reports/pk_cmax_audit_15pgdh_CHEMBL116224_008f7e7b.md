<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL116224 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL116224` (`CHEMBL116224`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### RDKit Physicochemical & Structural Alert Profile
- **MW**: 344.46 Da | **ALogP**: 3.49 | **TPSA**: 32.34 A^2
- **HBD / HBA / RotB**: 1 / 2 / 3 | **Ro5 violations**: 0
- **QED**: 0.8647 | **Fsp3**: 0.348 | **Rings (Aromatic)**: 4 (2)
- **PAINS**: None (0) | **BRENK**: triple_bond
- **InChIKey**: `LYIUKQISXUHOKK-UHFFFAOYSA-N`

### Human Clinical & Pharmacokinetic Evidence
- **Development Phase**: Preclinical / Catalog (`max_phase = null` in ChEMBL; PubChem CID `10569480`)
- **Human Trials / Regulatory**: 0 studies in ClinicalTrials.gov v2, 0 OpenFDA drug labels/events, 0 EuropePMC human PK articles
- **Human PK Parameters**: Cmax = N/A (0 human PK data); plasma protein binding fu = N/A; oral bioavailability %F = N/A; t1/2 = N/A

### ChEMBL & PubChem Bioactivity / ADMET
- **ChEMBL (`CHEMBL116224`, 3 records, `PMID:10978188`, *J Med Chem* 2000)**:
  - Human cloned NMDA `NR1A/2B` (`CHEMBL2015`, *Xenopus* oocytes): **`IC50 = 110.0 nM`** (`0.11 uM`, `pChEMBL = 6.96`).
  - Human cloned NMDA `NR1A/2A` (`CHEMBL2015`): `IC50 > 100000.0 nM` (`>100 uM`).
  - Human cloned NMDA `NR1A/2C` (`CHEMBL2015`): `IC50 > 100000.0 nM` (`>100 uM`).
- **PubChem (`CID 10569480`, `BDBM50091634`, 3 bioassays)**: mirrors the 3 NMDA assays (`AID 143243` Active at `0.11 uM`; `AID 143239`, `AID 143246`). Zero 15-PGDH, hERG, or human PK data.

### PK & Safety Rationale
Assigned **`PK_SAFETY_BLOCK`**: `CHEMBL116224` is a potent (`IC50 = 110.0 nM`) human NMDA NR1A/2B antagonist (`PMID:10978188`) with high predicted CNS permeability (`TPSA 32.34 A^2`, `MW 344.46`, `ALogP 3.49`, `QED 0.8647`). In addition, the propargylamine `C#CCN` linker triggers an RDKit BRENK reactive/toxic alert (`triple_bond`), and the basic 4-benzylpiperidine core raises hERG risk. Systemic Cmax sufficient for 15-PGDH inhibition would trigger unacceptable CNS NMDA off-target blockade.
