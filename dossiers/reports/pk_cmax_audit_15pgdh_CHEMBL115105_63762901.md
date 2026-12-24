<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL115105 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL115105 (`15pgdh_CHEMBL115105`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 18678235)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (exact ID / InChIKey / synonyms):** 0 hits for exact ID / InChIKey
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 297.4 Da | **ALogP:** 2.723 | **TPSA:** 32.7 A^2
- **HBD / HBA / RotB:** 1 / 3 / 6 | **Formal Charge:** 0 | **Ro5 Violations:** 0 | **QED:** 0.8897
- **PAINS:** 0 | **Brenk:** 0 | **ChEMBL Structural Alerts:** 0
- **InChIKey:** `JUTRRVUBIZHCRH-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL4618` (Leukotriene A-4 hydrolase, *Homo sapiens*): `IC50 = 30.0 nM` (`pChEMBL = 7.52`) [docs `CHEMBL1134981`, `CHEMBL1770068`; assays `CHEMBL706183`, `CHEMBL1772368`]
- `CHEMBL372` (Human whole blood LTB4 production, *Homo sapiens*): `IC50 = 190.0 nM` (`pChEMBL = 6.72`) [doc `CHEMBL1134981`, assay `CHEMBL701319`]
- `CHEMBL375` (*Mus musculus* whole blood ex vivo LTB4 inhibition at 10 mg/kg): `50.0 %` [doc `CHEMBL1134981`, assay `CHEMBL746056`]
- **Verified Literature:** PMID:12419366 (2002, *Bioorg Med Chem Lett*, `CHEMBL1134981`), PMID:21377770 (2011, *Eur J Med Chem*, `CHEMBL1770068`)

### 4. PK / Safety Assessment
CHEMBL115105 is a preclinical catalog pyrrolidine ether (PubChem CID 18678235; ChEMBL `max_phase`: null) with 0 ClinicalTrials.gov studies, 0 OpenFDA labels (HTTP 404), 0 direct EuropePMC ID hits, and 0 human PK/Cmax/fu/%F data. While RDKit yields Ro5=0 (MW 297.4 Da, ALogP 2.723, TPSA 32.7 A^2, QED 0.8897) and 0 PAINS/Brenk alerts, ChEMBL (`CHEMBL1134981`, PMID:12419366; `CHEMBL1770068`, PMID:21377770) confirms potent nanomolar off-target inhibition of human leukotriene A-4 hydrolase (`CHEMBL4618`, IC50 = 30.0 nM) and human whole blood LTB4 synthesis (`CHEMBL372`, IC50 = 190.0 nM), plus 50.0% ex vivo inhibition in mice at 10 mg/kg. Nanomolar LTA4H/eicosanoid off-target suppression blocks unmitigated chronic systemic use.
