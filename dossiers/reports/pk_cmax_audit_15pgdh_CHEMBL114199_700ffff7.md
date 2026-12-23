<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL114199 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL114199` (`CHEMBL114199`)

**Target**: `15pgdh` | **Verdict**: `PK_LOW_EXPOSURE` | **Source**: `ChEMBL37 · MacBook-Air-de-Robin` (Catalog)

### 1. Clinical & Human PK Coverage
- **ChEMBL max_phase**: `None` | **ClinicalTrials.gov v2**: `0` studies | **OpenFDA Drug Label**: HTTP `404` (0 records)
- **EuropePMC identifier search**: `0` hits | **PubChem CID**: `10761288`
- **Human PK parameters**: `0` verified human `Cmax`, `fu`, `%F`, `AUC`, or `t1/2` values available.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: 364.49 Da | **ALogP**: 5.576 | **TPSA**: 59.06 A^2
- **HBD**: 1 | **HBA**: 3 | **RotB**: 7 | **Ro5 violations**: 1 | **QED**: 0.6529
- **InChIKey**: `UJNRBVZSCOAMLG-UHFFFAOYSA-N`
- **Structural alerts**: PAINS = none (0); Brenk = none (0)

### 3. Verified ChEMBL / PubChem Bioactivity & Safety Evidence
- 2 ChEMBL activities in `CHEMBL1129612` (PMID:8765518, J Med Chem 1996):
  - `Low-density lipoprotein receptor` (`CHEMBL3311`, HepG2 cells): `EC50 = 2000.0 nM` (`pChEMBL = 5.70`; PubChem AID 102352).
  - `HepG2` (`CHEMBL395`): `Activity = 111.0 %` LDL receptor upregulation at 3 uM.
- High lipophilicity (`ALogP = 5.576`, 1 Ro5 violation) with 0 human PK, hERG, cytotoxicity, or 15-PGDH data.
