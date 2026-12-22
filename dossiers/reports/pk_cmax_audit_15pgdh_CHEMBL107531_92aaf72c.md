<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL107531 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL107531` (`CHEMBL107531`, target `15pgdh`)

**Verdict:** `PK_LOW_EXPOSURE`

### RDKit Physicochemical & Structural Alert Profile
- **MW**: 305.38 Da | **ALogP**: 4.1 | **TPSA**: 64.92 A^2
- **HBD / HBA / RotB**: 2 / 2 / 2 | **Ro5 violations**: 0
- **QED**: 0.8769 | **Fsp3**: 0.263 | **Rings (Aromatic)**: 3 (2)
- **PAINS**: None (0) | **BRENK**: None (0)
- **InChIKey**: `ZDCYUKJSHYEXLY-UHFFFAOYSA-N`

### Human Clinical & Pharmacokinetic Evidence
- **Development Phase**: Preclinical / Catalog (`max_phase = null` in ChEMBL; PubChem CID `10063698`)
- **Human Trials / Regulatory**: 0 studies in ClinicalTrials.gov v2, 0 OpenFDA drug labels/events, 0 EuropePMC human PK articles
- **Human PK Parameters**: Cmax = N/A (0 human PK data); plasma protein binding fu = N/A; oral bioavailability %F = N/A; t1/2 = N/A

### ChEMBL & PubChem Bioactivity / ADMET
- **ChEMBL (`CHEMBL107531`, 3 records, `PMID:8568821`, *J Med Chem* 1996)**:
  - *Rattus norvegicus* (`CHEMBL376`) globally ischemic heart antiischemic potency: `EC25 = 9.4 mM`.
  - *Rattus norvegicus* (`CHEMBL376`) methoxamine-contracted aorta vasorelaxant potency: `IC50 = 1300000.0 nM` (`1.3 mM`).
  - Antiischemic/vasorelaxant ratio (`CHEMBL612545`): `7.2`.
- **PubChem (`CID 10063698`, 3 bioassays)**: mirrors `AID 175291` (`9400 uM`), `AID 180684` (`1300 uM`), `AID 231456`. Zero 15-PGDH, hERG, CYP, or human PK data.

### PK & Safety Rationale
Assigned **`PK_LOW_EXPOSURE`**: `CHEMBL107531` is drug-like by RDKit (`MW 305.38`, `ALogP 4.1`, `TPSA 64.92`, `Ro5 = 0`, `QED 0.8769`, 0 PAINS/BRENK alerts) and exhibits only millimolar functional activity (`1.3-9.4 mM`) in rat cardiovascular tissues (`PMID:8568821`), with no potent off-target or cytotoxicity flags. However, with 0 human trials, 0 human PK/Cmax/fu/%F, and 0 15-PGDH biochemical/ADME data, free systemic exposure cannot be verified.
