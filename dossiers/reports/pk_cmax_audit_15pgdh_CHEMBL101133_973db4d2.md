<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL101133 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL101133` (`CHEMBL101133`)

**Target**: `15pgdh` | **Verdict**: `PK_LOW_EXPOSURE` | **Source**: `ChEMBL37 · MacBook-Air-de-Robin` (Catalog)

### 1. Clinical & Human PK Coverage
- **ChEMBL max_phase**: `None` | **ClinicalTrials.gov v2**: `0` studies | **OpenFDA Drug Label**: HTTP `404` (0 records)
- **EuropePMC identifier search**: `0` hits | **PubChem CID**: `14762592`
- **Human PK parameters**: `0` verified human `Cmax`, `fu`, `%F`, `AUC`, or `t1/2` values available.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: 340.44 Da | **ALogP**: 4.109 | **TPSA**: 32.34 A^2
- **HBD**: 1 | **HBA**: 2 | **RotB**: 6 | **Ro5 violations**: 0 | **QED**: 0.8582
- **InChIKey**: `QKQBDFYEWXJVNC-UHFFFAOYSA-N`
- **Structural alerts**: PAINS = none (0); Brenk = none (0)

### 3. Verified ChEMBL / PubChem Bioactivity & Safety Evidence
- 3 ChEMBL activities in `CHEMBL1125003` (PMID:1977909, J Med Chem 1990) and `CHEMBL3046096` (Med Chem Res 2004):
  - `Histamine H1 receptor` (`CHEMBL3943`, guinea pig ileum): `IC50 = 832.0 nM` (`0.28 ug.mL-1`; `0.832 uM/L`; `pChEMBL = 6.08`; PubChem AID 86581).
- Low TPSA (`32.34 A^2`) and basic 4-benzylpiperidine motif warrant future hERG/CNS counter-screening, but 0 cytotoxicity, hERG, or human PK data exist.
