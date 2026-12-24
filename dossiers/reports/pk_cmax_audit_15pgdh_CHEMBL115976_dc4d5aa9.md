<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL115976 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL115976 (`15pgdh_CHEMBL115976`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 22678243)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (exact ID / InChIKey / synonyms):** 0 hits for exact ID / InChIKey
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 449.55 Da | **ALogP:** 3.244 | **TPSA:** 100.55 A^2
- **HBD / HBA / RotB:** 3 / 5 / 7 | **Formal Charge:** 0 | **Ro5 Violations:** 0 | **QED:** 0.6001
- **PAINS:** 0 | **Brenk:** 0 | **ChEMBL Structural Alerts:** Long aliphatic chain (MLSMR)
- **InChIKey:** `ZIYZOTDZIZBOGY-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL1907598` (Integrin alpha-V/beta-3, *Homo sapiens*): `IC50 = 0.72 nM` (`pChEMBL = 9.14`) [doc `CHEMBL1134996`, assay `CHEMBL642143`]
- `CHEMBL373` (*Canis familiaris* PK, `CHEMBL1134996`): oral bioavailability `F = 1.1 %` (`CHEMBL875950`), `CL = 18.9 ml min-1 kg-1` (`CHEMBL624441`), `T1/2 = 1.1` (`CHEMBL875827`)
- **Verified Literature:** PMID:12419389 (2002, *Bioorg Med Chem Lett*, `CHEMBL1134996`)

### 4. PK / Safety Assessment
CHEMBL115976 (PubChem CID 22678243; ChEMBL `max_phase`: null) has 0 ClinicalTrials.gov studies, 0 OpenFDA labels (HTTP 404), and 0 human PK/Cmax/fu/%F data. RDKit shows MW 449.55 Da, ALogP 3.244, TPSA 100.55 A^2, Ro5=0, QED 0.6001, 0 PAINS/Brenk alerts, and 1 ChEMBL MLSMR `Long aliphatic chain` alert. Critically, ChEMBL (`CHEMBL1134996`, PMID:12419389) documents sub-nanomolar off-target antagonism of human integrin alpha-V/beta-3 (`CHEMBL1907598`, `IC50 = 0.72 nM`, `pChEMBL = 9.14`), posing severe vascular/angiogenesis/cell-adhesion off-target risk, while dog PK shows negligible oral absorption (`F = 1.1 %`).
