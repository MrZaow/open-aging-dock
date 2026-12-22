<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4301528 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL4301528` (`CHEMBL4301528`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### RDKit Physicochemical & Structural Alert Profile
- **MW**: 384.45 Da | **ALogP**: 5.79 | **TPSA**: 15.27 A^2
- **HBD / HBA / RotB**: 1 / 2 / 4 | **Ro5 violations**: 1
- **QED**: 0.6126 | **Fsp3**: 0.304 | **Rings (Aromatic)**: 4 (3)
- **PAINS**: None (0) | **BRENK**: None (0)
- **InChIKey**: `CANQNTHVLCZCLU-VQIMIIECSA-N`

### Human Clinical & Pharmacokinetic Evidence
- **Development Phase**: Preclinical / Catalog (`max_phase = null` in ChEMBL; PubChem CID `145947114`)
- **Human Trials / Regulatory**: 0 studies in ClinicalTrials.gov v2, 0 OpenFDA drug labels/events, 0 EuropePMC human PK articles
- **Human PK Parameters**: Cmax = N/A (0 human PK data); plasma protein binding fu = N/A; oral bioavailability %F = N/A; t1/2 = N/A

### ChEMBL & PubChem Bioactivity / ADMET (via Salt `CHEMBL4125688`)
- **ChEMBL (`CHEMBL4301528` has 0 direct rows, but its dihydrochloride salt `CHEMBL4125688` — sharing PubChem `CID 145947114` and `active_chembl_id = CHEMBL4301528` — has 7 records from `PMID:29724589`, *Bioorg Med Chem Lett* 2018, *Discovery of evocalcet*)**:
  - Rat parathyroid CaSR (`CHEMBL2516`, PTH suppression): **`IC50 = 9.7 nM`**.
  - Human CaSR (`CHEMBL1878`, CHO Ca2+ mobilization): **`EC50 = 430.0 nM`** (`0.43 uM`).
  - Cytochrome P450 2D6 (`CHEMBL289`): **`60.0%` inhibition at `1 uM`** (`3.0%` at `0.1 uM`).
  - Liver microsome intrinsic clearance (`CHEMBL612558`): **HLM `CL = 421.0 mL.min-1.g-1`** (`421.0 uL/min/mg`) and **RLM `CL = 302.0 mL.min-1.g-1`** (`302.0 uL/min/mg`).
- **PubChem (`CID 145947114`, `BDBM50272608`)**: links `CHEMBL4301528` and `CHEMBL4125688`. Zero 15-PGDH, hERG, or human PK data.

### PK & Safety Rationale
Assigned **`PK_SAFETY_BLOCK`**: via its active salt `CHEMBL4125688` (`PMID:29724589`), `CHEMBL4301528` is a potent CaSR agonist (`rat IC50 = 9.7 nM`, `human EC50 = 430.0 nM`, causing PTH suppression/hypocalcemia), inhibits CYP2D6 (`60.0%` at `1 uM`), suffers extreme hepatic microsomal clearance (`HLM CL = 421.0 mL/min/g`), and is an amphiphilic cation (`ALogP 5.79`, `Ro5 = 1`, `TPSA 15.27 A^2`) with high hERG/phospholipidosis risk.
