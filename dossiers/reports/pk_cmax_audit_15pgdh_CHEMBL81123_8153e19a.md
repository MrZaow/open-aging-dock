<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL81123 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL81123` (`CHEMBL81123`)

**Target**: `15pgdh` | **Verdict**: `PK_LOW_EXPOSURE` | **Source**: `ChEMBL37 · node-60a6ba` (Catalog)

### 1. Clinical & Human PK Coverage
- **ChEMBL max_phase**: `None` | **ClinicalTrials.gov v2**: `0` studies | **OpenFDA Drug Label**: HTTP `404` (0 records)
- **EuropePMC identifier search**: `0` hits | **PubChem CID**: `1212366`
- **Human PK parameters**: `0` verified human `Cmax`, `fu`, `%F`, `AUC`, or `t1/2` values available.

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: 392.79 Da | **ALogP**: 4.178 | **TPSA**: 75.27 A^2
- **HBD**: 2 | **HBA**: 3 | **RotB**: 3 | **Ro5 violations**: 0 | **QED**: 0.8225
- **InChIKey**: `UMMFOFNMWHVIBE-UHFFFAOYSA-N`
- **Structural alerts**: PAINS = none (0); Brenk = none (0)

### 3. Verified ChEMBL / PubChem Bioactivity & Safety Evidence
- 2 ChEMBL activities in `CHEMBL1124898` (PMID:2391684, J Med Chem 1990):
  - `CCRF-CEM` (`CHEMBL382`, 72 h cell growth): `IC50 = 18.6 ug.mL-1` (~47.4 uM, weak antiproliferative activity).
  - `ADMET` (`CHEMBL612558`, 6C3HED lymphosarcoma in vivo, 300 mg/kg x 10 days): `Inhibition = 18.0 %`.
- PubChem records `Inactive` across 9 HTS assays (e.g., AID 1259310, 1259354, 1259374, 1259422, 1508602, 1671202, 1794808).
- Belongs to the diarylsulfonylurea series (sulofenur class) without tested hERG, KATP, or mitochondrial uncoupling assays; 0 human PK.
