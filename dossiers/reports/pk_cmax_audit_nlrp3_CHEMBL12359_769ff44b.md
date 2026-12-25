<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL12359 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `CHEMBL12359` (`nlrp3_CHEMBL12359`, target `nlrp3`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: None; PubChem CID: 11112956)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (by ID / InChIKey):** 0 / 0 direct hits
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 438.51 Da | **ALogP:** 3.718 | **TPSA:** 86.63 A^2
- **HBD / HBA / RotB / Charge:** 1 / 5 / 5 / 0 | **Ro5 Violations:** 0 | **QED:** 0.6562
- **PAINS:** 0 | **Brenk:** 0 | **ChEMBL Alerts:** MLSMR:Hetero_hetero
- **InChIKey:** `QXAWHDUOKORQLJ-UHFFFAOYSA-N`

### 3. Verified ChEMBL & PubChem Bioactivities
- **PubChem BioAssays:** 2/7 active PubChem assays
- `CHEMBL3244` (ATP-binding cassette sub-family C member 9): `pKD` = 6.27 [doc `CHEMBL1135733`, assay `CHEMBL883640`, PMID:11855989]
- `CHEMBL3244` (ATP-binding cassette sub-family C member 9): `pKD` = 6.61 [doc `CHEMBL1135733`, assay `CHEMBL810539`, PMID:11855989]
- `CHEMBL376` (Rattus norvegicus): `EC50` = 117.49 nM (`pChEMBL=6.93`) [doc `CHEMBL1135733`, assay `CHEMBL798100`, PMID:11855989]
- `CHEMBL376` (Rattus norvegicus): `Emax` = 77.9 % [doc `CHEMBL1135733`, assay `CHEMBL783599`, PMID:11855989]
- `CHEMBL376` (Rattus norvegicus): `EC50` = 489.78 nM (`pChEMBL=6.31`) [doc `CHEMBL1135733`, assay `CHEMBL798101`, PMID:11855989]
- `CHEMBL376` (Rattus norvegicus): `Emax` = 84.2 % [doc `CHEMBL1135733`, assay `CHEMBL783600`, PMID:11855989]
- `CHEMBL376` (Rattus norvegicus): `Delta pEC50` = 0.62 [doc `CHEMBL1135733`, assay `CHEMBL778083`, PMID:11855989]

### 4. PK / Safety Assessment
Preclinical catalog 6-sulfonylchromene (`CHEMBL12359`, PubChem CID 11112956) with `max_phase: null`, 0 ClinicalTrials.gov trials, 0 OpenFDA labels (HTTP 404), and 0 human PK/Cmax/fu/%F data. RDKit gives MW 438.51 Da, ALogP 3.718, TPSA 86.63 A^2, HBD 1, HBA 5, RotB 5, 0 Ro5 violations, QED 0.6562, 0 PAINS, 0 Brenk, and 1 ChEMBL MLSMR alert (`Hetero_hetero`). Live ChEMBL bioactivity data (`CHEMBL1135733`, `PMID:11855989`, 2002) establish `CHEMBL12359` as a potent K(ATP)-channel opener: it relaxes rat aortic rings with `EC50 = 117.49 nM` (`pChEMBL = 6.93`, `Emax = 77.9%`; `CHEMBL798100`/`CHEMBL783599`) and tracheal strips with `EC50 = 489.78 nM` (`pChEMBL = 6.31`, `Emax = 84.2%`; `CHEMBL798101`/`CHEMBL783600`), and binds rat cardiac SUR2A (`CHEMBL3244`, `pKD = 6.27`) and vascular smooth muscle SUR2B (`pKD = 6.61`). Both PubChem assays (`AID 197350`, `AID 197351`) are active. Sub-micromolar vascular smooth-muscle K(ATP) activation creates unacceptable systemic hypotension/vasodilation off-target liability for chronic geroprotective dosing.
