<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL14369 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `CHEMBL14369` (`nlrp3_CHEMBL14369`, target `nlrp3`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: None; PubChem CID: 44269397)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (by ID / InChIKey):** 0 / 0 direct hits
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 422.45 Da | **ALogP:** 1.91 | **TPSA:** 123.51 A^2
- **HBD / HBA / RotB / Charge:** 2 / 6 / 4 / 0 | **Ro5 Violations:** 0 | **QED:** 0.6193
- **PAINS:** 0 | **Brenk:** imine_1, Oxygen-nitrogen_single_bond | **ChEMBL Alerts:** Dundee:imine, Dundee:Oxygen-nitrogen single bond
- **InChIKey:** `ZHUCBYHEKJCVPB-UHFFFAOYSA-N`

### 3. Verified ChEMBL & PubChem Bioactivities
- **PubChem BioAssays:** 0/2 active PubChem assays
- `CHEMBL376` (Rattus norvegicus): `ID50` = 31.0 umol.kg-1 [doc `CHEMBL1122265`, assay `CHEMBL781422`, PMID:6876080]
- `CHEMBL376` (Rattus norvegicus): `ID50` > 100.0 umol.kg-1 [doc `CHEMBL1122265`, assay `CHEMBL781424`, PMID:6876080]

### 4. PK / Safety Assessment
Preclinical catalog 9-hydrazono-4H-pyrido[1,2-a]pyrimidin-4-one antipyrine derivative (`CHEMBL14369`, PubChem CID 44269397) with `max_phase: null`, 0 ClinicalTrials.gov studies, 0 OpenFDA labels (HTTP 404), and 0 human PK/Cmax/fu/%F data. RDKit computes MW 422.45 Da, ALogP 1.91, TPSA 123.51 A^2, HBD 2, HBA 6, RotB 4, 0 Ro5 violations, QED 0.6193, and 0 PAINS, but flags two reactive/unstable Brenk alerts: `imine_1` and `Oxygen-nitrogen_single_bond` (mirrored in ChEMBL Dundee alerts: `imine`, `Oxygen-nitrogen single bond`). In ChEMBL (`CHEMBL1122265`, `PMID:6876080`, 1983), rat passive cutaneous anaphylaxis (PCA) testing showed `ID50 = 31.0 umol/kg` intravenously (`CHEMBL781422`) but `ID50 > 100.0 umol/kg` orally (`CHEMBL781424`), indicating poor oral absorption consistent with TPSA 123.51 A^2; PubChem lists 0/2 active assays. Dual hydrazone/imine and N-O structural liabilities block progression.
