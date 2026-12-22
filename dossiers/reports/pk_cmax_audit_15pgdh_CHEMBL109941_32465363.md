<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL109941 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL109941` (`CHEMBL109941`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### RDKit Physicochemical & Structural Alert Profile
- **MW**: 383.47 Da | **ALogP**: 3.53 | **TPSA**: 64.63 A^2
- **HBD / HBA / RotB**: 1 / 5 / 5 | **Ro5 violations**: 0
- **QED**: 0.8558 | **Fsp3**: 0.333 | **Rings (Aromatic)**: 4 (2)
- **PAINS**: None (0) | **BRENK**: thioester
- **InChIKey**: `LMLLLSOVMLYKFD-UHFFFAOYSA-N`

### Human Clinical & Pharmacokinetic Evidence
- **Development Phase**: Preclinical / Catalog (`max_phase = null` in ChEMBL; PubChem CID `13728788`)
- **Human Trials / Regulatory**: 0 studies in ClinicalTrials.gov v2, 0 OpenFDA drug labels/events, 0 EuropePMC human PK articles
- **Human PK Parameters**: Cmax = N/A (0 human PK data); plasma protein binding fu = N/A; oral bioavailability %F = N/A; t1/2 = N/A

### ChEMBL & PubChem Bioactivity / ADMET
- **ChEMBL (`CHEMBL109941`, 8 records, `PMID:1992133`, *J Med Chem* 1991)**:
  - *Mus musculus* (`CHEMBL375`) in vivo glucose normalization: **`85.0%`** at `25 mg/kg`, **`68.0%`** at `10 mg/kg`, and `10.0%` at `5 mg/kg` (ob/ob mice).
  - Mouse 3T3-L1 adipocytes (`CHEMBL614510`) GLUT stimulation: `1.08`-fold (`10 uM`), `1.21`-fold (`30 uM`).
  - Rat L6 myoblasts (`CHEMBL612545`) 2-DG uptake stimulation: `0.92` (`3 uM`), `1.15` (`10 uM`), `0.69` (`30 uM`).
- **PubChem (`CID 13728788`, 8 bioassays)**: mirrors the 8 ChEMBL records (`AID 131961-131972`, `AID 169107-169109`). Zero 15-PGDH, hERG, CYP, or human PK data.

### PK & Safety Rationale
Assigned **`PK_SAFETY_BLOCK`**: despite high QED (`0.8558`) and Ro5 compliance (`MW 383.47`, `ALogP 3.53`, `TPSA 64.63`, `Ro5=0`), `CHEMBL109941` triggers an RDKit BRENK alert (`thioester` on the thiazolidine-2,4-dione ring, a ciglitazone-class scaffold associated with PPAR-gamma pharmacology and idiosyncratic hepatotoxicity) and shows potent in vivo hypoglycemic pharmacology in mice (`68-85%` glucose normalization at `10-25 mg/kg`, `PMID:1992133`) with 0 human PK/Cmax/fu/%F data.
