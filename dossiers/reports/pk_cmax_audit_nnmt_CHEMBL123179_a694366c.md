<!-- task_key=pk_cmax_audit:nnmt_CHEMBL123179 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `CHEMBL123179` (`nnmt_CHEMBL123179`, target `nnmt`)

**Verdict:** `PK_LOW_EXPOSURE`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: None; PubChem CID: 23183424)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (by ID / InChIKey):** 0 / 0 direct hits
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 244.29 Da | **ALogP:** 3.343 | **TPSA:** 57.53 A^2
- **HBD / HBA / RotB / Charge:** 2 / 2 / 5 / 0 | **Ro5 Violations:** 0 | **QED:** 0.7929
- **PAINS:** 0 | **Brenk:** Aliphatic_long_chain | **ChEMBL Alerts:** Dundee:Aliphatic long chain
- **InChIKey:** `RWFZKVHMFCNDEQ-UHFFFAOYSA-N`

### 3. Verified ChEMBL & PubChem Bioactivities
- **PubChem BioAssays:** 2/5 active PubChem assays
- `CHEMBL312` (Polyunsaturated fatty acid 5-lipoxygenase): `IC50` = 4200.0 nM (`pChEMBL=5.38`) [doc `CHEMBL1124955`, assay `CHEMBL619406`, PMID:2104936]
- `CHEMBL2096674` (Cyclooxygenase): `IC50` = 720000.0 nM [doc `CHEMBL1124955`, assay `CHEMBL767495`, PMID:2104936]
- `CHEMBL375` (Mus musculus): `Inhibition` = 9.0 % [doc `CHEMBL1124955`, assay `CHEMBL738554`, PMID:2104936]
- `CHEMBL312` (Polyunsaturated fatty acid 5-lipoxygenase): `IC50` = 4200.0 nM (`pChEMBL=5.38`) [doc `CHEMBL3044746`, assay `CHEMBL3074514`, PMID:none]

### 4. PK / Safety Assessment
Preclinical catalog 5-(1-hydroxynaphthalen-2-yl)pentanoic acid (`CHEMBL123179`, PubChem CID 23183424) with `max_phase: null`, 0 ClinicalTrials.gov trials, 0 OpenFDA labels (HTTP 404), and 0 human PK parameters (`Cmax`, `fu`, `%F`). RDKit computes MW 244.29 Da, ALogP 3.343, TPSA 57.53 A^2, HBD 2, HBA 2, RotB 5, 0 Ro5 violations, QED 0.7929, 0 PAINS, and `Brenk: Aliphatic_long_chain` (`Dundee: Aliphatic long chain`). ChEMBL (`CHEMBL1124955` / `PMID:2104936`, 1990; `CHEMBL3044746`, 2013) records micromolar inhibition of rat 5-lipoxygenase (`CHEMBL312`, `IC50 = 4200.0 nM`, `pChEMBL = 5.38` in both `CHEMBL619406` and `CHEMBL3074514`, active in PubChem `AID 6790`/`AID 1116759`), weak bovine COX inhibition (`CHEMBL2096674`, `IC50 = 720000.0 nM`), and 9.0% mouse ear edema inhibition at 100 ug/ear (`CHEMBL738554`). Absent human PK, fu, %F, and NNMT data, plus 1-naphthol Phase II glucuronidation/sulfation risk, systemic exposure is unverified.
