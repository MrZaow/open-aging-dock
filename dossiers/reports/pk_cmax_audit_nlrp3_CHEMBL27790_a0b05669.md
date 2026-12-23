<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL27790 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL27790 (`nlrp3_CHEMBL27790`, target `nlrp3`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 10070886)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 422.54 Da | **ALogP:** 4.337 | **TPSA:** 55.56 A^2
- **HBD / HBA / RotB:** 1 / 3 / 5 | **Ro5 Violations:** 0 | **QED:** 0.78
- **PAINS:** 0 | **Brenk:** 0 | **InChIKey:** `HAFQUPCULBPLGU-MPIYNKIFSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL376` (Rattus norvegicus): ED50 = 18.1 mg.kg-1 [doc `CHEMBL1134457`, assay `CHEMBL798370`]
- **Verified Literature:** PMID:11170622 (2001, `CHEMBL1134457`)

### 4. PK / Safety Assessment
CHEMBL27790 is a preclinical catalog fluorobenzyloxy-morphinan carboxamide (PubChem CID 10070886; ChEMBL `max_phase`: null) with 0 ClinicalTrials.gov studies, 0 OpenFDA labels (404), and 0 human PK/Cmax/fu/%F measurements. RDKit computes MW 422.54 Da, ALogP 4.337, TPSA 55.56 A^2, HBD 1, HBA 3, RotB 5, 0 Ro5 violations, QED 0.7800, and 0 PAINS/Brenk alerts, typical of a brain-penetrant basic tertiary amine. ChEMBL (`CHEMBL1134457`, PMID:11170622, *Medicinal chemistry of neuronal voltage-gated sodium channel blockers*) documents in vivo anticonvulsant activity preventing maximal electroshock (MES) seizures in rats with ED50 = 18.1 mg/kg. Potent in vivo neuronal NaV blockade on a basic morphinan core represents a major CNS/cardiac ion-channel (NaV/hERG/opioid) safety block for chronic NLRP3 dosing.
