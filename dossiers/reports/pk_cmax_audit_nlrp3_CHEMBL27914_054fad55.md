<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL27914 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `CHEMBL27914` (`nlrp3_CHEMBL27914`, target `nlrp3`)

**Verdict:** `PK_LOW_EXPOSURE`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: None; PubChem CID: 91931656)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (by ID / InChIKey):** 0 / 0 direct hits
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 378.4 Da | **ALogP:** 3.531 | **TPSA:** 66.15 A^2
- **HBD / HBA / RotB / Charge:** 1 / 3 / 6 / -1 | **Ro5 Violations:** 0 | **QED:** 0.7136
- **PAINS:** 0 | **Brenk:** 0 | **ChEMBL Alerts:** 0
- **InChIKey:** `QNDJXJVELANHNI-YBFXNURJSA-M`

### 3. Verified ChEMBL & PubChem Bioactivities
- **PubChem BioAssays:** 0 PubChem assays
- `CHEMBL3195` (Sodium- and chloride-dependent glycine transporter 2): `IC50` = 1340.0 nM (`pChEMBL=5.87`) [doc `CHEMBL1134076`, assay `CHEMBL680372`, PMID:11378357]
- `CHEMBL4556` (Sodium- and chloride-dependent glycine transporter 1): `IC50` > 10000.0 nM [doc `CHEMBL1134076`, assay `CHEMBL680371`, PMID:11378357]

### 4. PK / Safety Assessment
Preclinical catalog 5,5-diaryl-2-amino-4-pentenoate (`CHEMBL27914`, PubChem CID 91931656) with `max_phase: null`, 0 ClinicalTrials.gov records, 0 OpenFDA labels (HTTP 404), and 0 human PK parameters (`Cmax`, `fu`, `%F`). RDKit profiling (zwitterionic/carboxylate input form, formal charge `-1`) gives MW 378.40 Da, ALogP 3.531, TPSA 66.15 A^2, HBD 1, HBA 3, RotB 6, 0 Ro5 violations, QED 0.7136, and 0 PAINS, 0 Brenk, and 0 ChEMBL structural alerts. ChEMBL (`CHEMBL1134076`, `PMID:11378357`, 2001) reports micromolar inhibition of rat GlyT2 (`CHEMBL3195`, `IC50 = 1340.0 nM`, `pChEMBL = 5.87`, `CHEMBL680372`) and selectivity over rat GlyT1c (`CHEMBL4556`, `IC50 > 10000.0 nM`, `CHEMBL680371`). Without measured human PK, plasma fu, CNS partitioning, or on-target NLRP3 biochemical potency, free Cmax target engagement cannot be supported.
