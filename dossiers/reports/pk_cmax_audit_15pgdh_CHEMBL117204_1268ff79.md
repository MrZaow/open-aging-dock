<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL117204 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL117204 (`15pgdh_CHEMBL117204`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: null; PubChem CID: 44343287)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (exact ID / InChIKey / synonyms):** 0 hits for exact ID / InChIKey
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`)

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 354.45 Da | **ALogP:** 4.827 | **TPSA:** 47.92 A^2
- **HBD / HBA / RotB:** 1 / 4 / 5 | **Formal Charge:** 0 | **Ro5 Violations:** 0 | **QED:** 0.6172
- **PAINS:** 0 | **Brenk:** isolated_alkene, peroxide | **ChEMBL Structural Alerts:** R7 Peroxides (Glaxo), isolated alkene (Dundee), peroxide (Dundee), peroxide (BMS), peroxide (MLSMR)
- **InChIKey:** `JXXGGXSRIARBKK-UHFFFAOYSA-N`

### 3. Verified ChEMBL Bioactivities & Literature
- `CHEMBL375` (*Mus musculus* *Plasmodium yoelii* suppression, `CHEMBL1136280`): `100.0 %` (96 mg/kg/day IM), `93.4 %` (48 mg/kg/day IM), `81.3 %` (96 mg/kg/day PO)
- `CHEMBL375` (*Mus musculus* day-28 survival out of 5 mice, `CHEMBL1136280`): `1/5` at 96 mg/kg IM (`MST = 14.75` days), `0/5` at 48 mg/kg IM (`MST = 15.75` days), `0/5` at 96 mg/kg PO (`MST = 10.4` days)
- **Verified Literature:** PMID:14505646 (2003, *Bioorg Med Chem Lett*, `CHEMBL1136280`)

### 4. PK / Safety Assessment
CHEMBL117204 (PubChem CID 44343287; ChEMBL `max_phase`: null) has 0 ClinicalTrials.gov studies, 0 OpenFDA labels (HTTP 404), and 0 human PK/Cmax/fu/%F data. RDKit triggers two Brenk alerts (`peroxide`, `isolated_alkene`), corroborated by five ChEMBL structural alerts (`R7 Peroxides` Glaxo, `peroxide` Dundee/BMS/MLSMR, `isolated alkene` Dundee) from its reactive endoperoxide bridge. All 9 ChEMBL measurements (`CHEMBL1136280`, PMID:14505646) are in vivo mouse antimalarial screens where only 0/5 to 1/5 mice survived to day 28 (MST 10.4-15.75 days). Reactive endoperoxide liability precludes chronic systemic use.
