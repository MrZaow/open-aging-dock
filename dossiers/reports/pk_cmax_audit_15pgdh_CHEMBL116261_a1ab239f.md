<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL116261 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL116261 (`15pgdh_CHEMBL116261`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 10382848)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (exact ID / InChIKey / synonyms):** 0 hits for exact ID / InChIKey
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 343.51 Da | **ALogP:** 6.05 | **TPSA:** 3.24 A^2
- **HBD / HBA / RotB:** 0 / 1 / 5 | **Formal Charge:** 0 | **Ro5 Violations:** 1 | **QED:** 0.6386
- **PAINS:** 0 | **Brenk:** 0 | **ChEMBL Structural Alerts:** 0
- **InChIKey:** `YTKUTEYPYBMYSY-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL339` (D(2) dopamine receptor, *Rattus norvegicus* striatum): `IC50 = 635.0 nM` (`pChEMBL = 6.20`) [doc `CHEMBL1127372`, assay `CHEMBL676060`]
- `CHEMBL375` (*Mus musculus* exploratory locomotor activity inhibition): `ED50 = 10.9 mg.kg-1` (range `6.2-19.2 mg/kg`) [doc `CHEMBL1127372`, assay `CHEMBL878498`]
- `CHEMBL376` (*Rattus norvegicus* striatal DOPA synthesis at 10 mg/kg): `-49.0 %` effect [doc `CHEMBL1127372`, assay `CHEMBL784540`]
- **Verified Literature:** PMID:7932581 (1994, *J Med Chem*, `CHEMBL1127372`)

### 4. PK / Safety Assessment
CHEMBL116261 (PubChem CID 10382848; ChEMBL `max_phase`: null) has 0 ClinicalTrials.gov studies, 0 OpenFDA labels (HTTP 404), and 0 human PK/Cmax/fu/%F data. RDKit flags 1 Ro5 violation (`ALogP = 6.05 > 5`) and ultra-low polarity (`TPSA = 3.24 A^2`, HBD=0, HBA=1, QED 0.6386). Structurally, it contains a 4-phenyl-1,2,3,6-tetrahydropyridine (MPTP-like neurotoxicophore) motif, and ChEMBL (`CHEMBL1127372`, PMID:7932581) confirms CNS penetration with rat striatal D2 receptor binding (`IC50 = 635.0 nM`), `-49.0%` striatal DOPA synthesis suppression at 10 mg/kg, and mouse locomotor suppression (`ED50 = 10.9 mg/kg`).
