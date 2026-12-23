<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL113125 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL113125` (`CHEMBL113125`)

**Target**: `15pgdh` | **Verdict**: `PK_LOW_EXPOSURE` | **Source**: `ChEMBL37 · MacBook-Air-de-Robin` (Catalog)

### 1. Clinical & Human PK Coverage
- **ChEMBL max_phase**: `None` | **ClinicalTrials.gov v2**: `0` studies | **OpenFDA Drug Label**: HTTP `404` (0 records)
- **EuropePMC identifier search**: `0` hits | **PubChem CID**: `10524079`
- **Human PK parameters**: `0` verified human `Cmax`, `fu`, `%F`, `AUC`, or `t1/2` values available.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: 384.45 Da | **ALogP**: 5.083 | **TPSA**: 78.43 A^2
- **HBD**: 3 | **HBA**: 3 | **RotB**: 6 | **Ro5 violations**: 1 | **QED**: 0.6496
- **InChIKey**: `XQMWZBKMFLPGTP-UHFFFAOYSA-N`
- **Structural alerts**: PAINS = none (0); Brenk = none (0)

### 3. Verified ChEMBL / PubChem Bioactivity & Safety Evidence
- 1 ChEMBL activity in `CHEMBL1129612` (PMID:8765518, J Med Chem 1996):
  - `HepG2` (`CHEMBL395`): `Activity = 12.0 %` LDL receptor upregulation at 3 uM (weak/inactive).
- Exceeds Lipinski logP threshold (`ALogP = 5.083`, 1 Ro5 violation) with 0 human PK, hERG, cytotoxicity, or 15-PGDH data.
