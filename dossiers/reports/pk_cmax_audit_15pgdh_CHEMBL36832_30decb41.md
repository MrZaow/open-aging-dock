<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL36832 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL36832` (`CHEMBL36832`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### RDKit Physicochemical & Structural Alert Profile
- **MW**: 374.35 Da | **ALogP**: 3.58 | **TPSA**: 89.9 A^2
- **HBD / HBA / RotB**: 1 / 5 / 5 | **Ro5 violations**: 0
- **QED**: 0.6868 | **Fsp3**: 0.045 | **Rings (Aromatic)**: 4 (3)
- **PAINS**: None (0) | **BRENK**: None (0)
- **InChIKey**: `ICBSTSXIDCGGPG-UHFFFAOYSA-N`

### Human Clinical & Pharmacokinetic Evidence
- **Development Phase**: Preclinical / Catalog (`max_phase = null` in ChEMBL; PubChem CID `10090787`)
- **Human Trials / Regulatory**: 0 studies in ClinicalTrials.gov v2, 0 OpenFDA drug labels/events, 0 EuropePMC human PK articles
- **Human PK Parameters**: Cmax = N/A (0 human PK data); plasma protein binding fu = N/A; oral bioavailability %F = N/A; t1/2 = N/A

### ChEMBL & PubChem Bioactivity / ADMET
- **ChEMBL (`CHEMBL36832`, 1 record, `PMID:7837223`, *J Med Chem* 1995)**:
  - Recombinant human 3-oxo-5-alpha-steroid 4-dehydrogenase 2 (`SRD5A2`, `CHEMBL1856`, CHO cells): **`Ki = 120.0 nM`** (`pChEMBL = 6.92`).
- **PubChem (`CID 10090787`, `BDBM50407302`, 1 bioassay)**: `AID 207450` (Active, `0.12 uM` against human `SRD5A2`). Zero 15-PGDH, hERG, CYP, or human PK data.

### PK & Safety Rationale
Assigned **`PK_SAFETY_BLOCK`**: despite clean RDKit filters (`PAINS=0`, `BRENK=0`, `MW 374.35`, `ALogP 3.58`, `TPSA 89.9`, `Ro5=0`, `QED 0.6868`), `CHEMBL36832` is a potent (`Ki = 120.0 nM`) inhibitor of human steroid 5-alpha-reductase type 2 (`CHEMBL1856`, `PMID:7837223`). Systemic exposure reaching >=120 nM free concentration would chronically suppress dihydrotestosterone (DHT) biosynthesis (reproductive/endocrine/teratogenic off-target liability), while 0 human PK/Cmax/fu/%F or 15-PGDH selectivity data exist.
