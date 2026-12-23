<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL16202 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL16202 (`15pgdh_CHEMBL16202`, target `15pgdh`)

**Verdict:** `PK_LOW_EXPOSURE`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 13615451)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 236.27 Da | **ALogP:** 3.384 | **TPSA:** 30.21 A^2
- **HBD / HBA / RotB:** 0 / 2 / 2 | **Ro5 Violations:** 0 | **QED:** 0.6824
- **PAINS:** 0 | **Brenk:** 0 | **InChIKey:** `LHMJMSBDEIWEIZ-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL2386` (Chymotrypsin-C): Ki = 267000.0 nM [doc `CHEMBL1123301`, assay `CHEMBL818521`]
- `CHEMBL2386` (Chymotrypsin-C): kinact  None [doc `CHEMBL1123301`, assay `CHEMBL820164`]
- **Verified Literature:** PMID:3806568 (1986, `CHEMBL1123301`)

### 4. PK / Safety Assessment
CHEMBL16202 is a fragment-sized preclinical catalog 3-(naphthalen-2-ylmethyl)-2-pyrone (PubChem CID 13615451; ChEMBL `max_phase`: null) with 0 ClinicalTrials.gov studies, 0 OpenFDA labels (404), and 0 human PK/Cmax/fu/%F data. RDKit shows MW 236.27 Da, ALogP 3.384, TPSA 30.21 A^2, HBD 0, HBA 2, RotB 2, 0 Ro5 violations, QED 0.6824, and 0 PAINS/Brenk alerts. ChEMBL (`CHEMBL1123301`, PMID:3806568) reports weak affinity for bovine alpha-chymotrypsin (`CHEMBL2386`, Ki = 267000.0 nM) and explicitly confirms no time-dependent enzyme inactivation (`kinact` assay `CHEMBL820164`, consistent with PMID:3806568 showing only 6-halo-2-pyrones inactivate chymotrypsin). However, with 0 human PK, clearance, or 15-PGDH potency data, systemic exposure remains unestablished.
