<!-- task_key=pk_cmax_audit:cd38_CHEMBL47488 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `cd38_CHEMBL47488` (`CHEMBL47488`, target `cd38`)

**Verdict:** `PK_SAFETY_BLOCK`

### RDKit Physicochemical & Structural Alert Profile
- **MW**: 397.52 Da | **ALogP**: 5.44 | **TPSA**: 40.54 A^2
- **HBD / HBA / RotB**: 1 / 3 / 2 | **Ro5 violations**: 1
- **QED**: 0.6255 | **Fsp3**: 0.37 | **Rings (Aromatic)**: 6 (3)
- **PAINS**: None (0) | **BRENK**: None (0)
- **InChIKey**: `KYQHQUFUGAUIJV-SCTDOJESSA-N`

### Human Clinical & Pharmacokinetic Evidence
- **Development Phase**: Preclinical / Catalog (`max_phase = null` in ChEMBL; PubChem CID `12112720`)
- **Human Trials / Regulatory**: 0 studies in ClinicalTrials.gov v2, 0 OpenFDA drug labels/events, 0 EuropePMC human PK articles
- **Human PK Parameters**: Cmax = N/A (0 human PK data); plasma protein binding fu = N/A; oral bioavailability %F = N/A; t1/2 = N/A

### ChEMBL & PubChem Bioactivity / ADMET
- **ChEMBL (`CHEMBL47488`, 5 records, `PMID:14695830`, *J Med Chem* 2004)**:
  - Guinea pig Kappa-type opioid receptor (`CHEMBL3952`, `[3H]-U-69,593` binding): **`Ki = 780.0 nM`** (`pChEMBL = 6.11`).
  - Guinea pig Mu-type opioid receptor (`CHEMBL4354`, `[3H]DAMGO` binding): `Ki = 2200.0 nM` (`pChEMBL = 5.66`).
  - Delta-type opioid receptor (`CHEMBL236`): `Ki > 10000.0 nM` (`>10 uM`; delta/kappa selectivity `>13.0`, delta/mu `>4.5`).
- **PubChem (`CID 12112720`, `BDBM50138009`, 5 bioassays)**: `AID 149121` (`0.78 uM` KOR), `AID 147903` (`2.2 uM` MOR), `AID 149778` (`10 uM` DOR), `AID 235163`, `AID 235164`. Zero CD38, hERG, or human PK data.

### PK & Safety Rationale
Assigned **`PK_SAFETY_BLOCK`**: despite 0 RDKit PAINS/BRENK alerts, `CHEMBL47488` is a lipophilic 10-ketomorphinan (`ALogP 5.44`, `Ro5 = 1`, `MW 397.52`, `TPSA 40.54`) with verified sub-micromolar kappa-opioid (`Ki = 780.0 nM`) and low-micromolar mu-opioid (`Ki = 2200.0 nM`) binding (`PMID:14695830`). Its low TPSA (`40.54 A^2`) and high lipophilicity favor CNS penetration (CNS opioid dysphoria/sedation/abuse liability) and basic-amine hERG risk, blocking chronic peripheral CD38 repurposing.
