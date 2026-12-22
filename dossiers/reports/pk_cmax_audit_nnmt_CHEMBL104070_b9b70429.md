<!-- task_key=pk_cmax_audit:nnmt_CHEMBL104070 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — nnmt_CHEMBL104070 (CHEMBL104070)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `nnmt` | **Phase:** `Catalog` (ChEMBL `max_phase`: null, `oral`: false)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu: N/A**, **%F: N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 9881235; EuropePMC query ("CHEMBL104070" OR "146780-09-8") hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Free benzylphosphonic acid fragment with 0 clinical trials and 0 human PK/exposure data (`PK_LOW_EXPOSURE`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=240.12 Da, ALogP=2.38, TPSA=57.53 A^2, HBD=2, HBA=1, RotB=2, Ro5_violations=0, QED=0.7800, PAINS=0, Brenk=1 (phosphor)
- **Formula / InChIKey:** `C8H8F3O3P` | `TVXYXFHWFHNWTJ-UHFFFAOYSA-N`
- **ChEMBL Structural Alerts:** 2 (phosphor [Dundee]; Phosphoric acid [MLSMR])
- **ADME implications:** Although Ro3/Ro5-compliant (`MW=240.12`, `ALogP=2.38`, `TPSA=57.53`, `QED=0.7800`), the free phosphonic acid (`-CH2-PO(OH)2`, flagged by RDKit Brenk `phosphor` and ChEMBL Dundee `phosphor` / MLSMR `Phosphoric acid`) is dianionic at physiological pH 7.4, creating a severe passive membrane permeability and oral `%F` barrier without a prodrug strategy. Note that `phosphor` reflects permeability/atom-type non-drug-likeness rather than electrophilic reactivity or cytotoxicity.

#### 3. Verified ChEMBL Bioactivities & Literature
- Prostatic acid phosphatase (CHEMBL2633, Homo sapiens): IC50 = 88000.0 nM [assay CHEMBL765771; doc CHEMBL1128966, DOI:10.1016/0960-894X(96)00018-2] — Inhibition of human prostatic acid phosphatase was determined as inhibition of the hydrolysis of tyrosine phosphate
- Source paper `CHEMBL1128966` (*Bioorg Med Chem Lett* 1996, `DOI:10.1016/0960-894X(96)00018-2`) reports only weak inhibition of human prostatic acid phosphatase (`IC50 = 88,000 nM`). No cytotoxic or hERG alerts.