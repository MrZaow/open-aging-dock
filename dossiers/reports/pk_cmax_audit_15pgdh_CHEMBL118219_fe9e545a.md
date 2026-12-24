<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL118219 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL118219 (`15pgdh_CHEMBL118219`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 10043309)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (exact ID / InChIKey / synonyms):** 0 hits for exact ID / InChIKey
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 347.48 Da | **ALogP:** 5.799 | **TPSA:** 3.24 A^2
- **HBD / HBA / RotB:** 0 / 1 / 4 | **Formal Charge:** 0 | **Ro5 Violations:** 1 | **QED:** 0.6756
- **PAINS:** 0 | **Brenk:** 0 | **ChEMBL Structural Alerts:** 0
- **InChIKey:** `ZWUNBPHDMGCKGM-LJQANCHMSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL339` (D(2) dopamine receptor, *Rattus norvegicus* striatum): `IC50 = 76.0 nM` (`pChEMBL = 7.12`) [doc `CHEMBL1127372`, assay `CHEMBL676060`]
- `CHEMBL376` (*Rattus norvegicus* exploratory locomotor activity inhibition): `ED50 = 17.5 mg.kg-1` (range `12.5-24.7 mg/kg`) [doc `CHEMBL1127372`, assay `CHEMBL779575`]
- `CHEMBL376` (*Rattus norvegicus* striatal DOPA synthesis at 10 mg/kg): `-74.0 %` effect [doc `CHEMBL1127372`, assay `CHEMBL784540`]
- **Verified Literature:** PMID:7932581 (1994, *J Med Chem*, `CHEMBL1127372`)

### 4. PK / Safety Assessment
CHEMBL118219 (PubChem CID 10043309; ChEMBL `max_phase`: null) has 0 ClinicalTrials.gov studies, 0 OpenFDA labels (HTTP 404), and 0 human PK/Cmax/fu/%F data. RDKit shows 1 Ro5 violation (`ALogP = 5.799 > 5`), ultra-low `TPSA = 3.24 A^2` (HBD=0, HBA=1, QED 0.6756), and a 4-phenyl-1,2,3,6-tetrahydropyridine (MPTP-like neurotoxicophore) ring. ChEMBL (`CHEMBL1127372`, PMID:7932581) confirms potent CNS dopaminergic activity: rat striatal D2 receptor `IC50 = 76.0 nM` (`pChEMBL = 7.12`), `-74.0%` striatal DOPA synthesis inhibition at 10 mg/kg, and rat locomotor inhibition (`ED50 = 17.5 mg/kg`).
