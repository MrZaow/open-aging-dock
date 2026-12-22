<!-- task_key=pk_cmax_audit:nnmt_CHEMBL36962 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — nnmt_CHEMBL36962 (CHEMBL36962)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `nnmt` | **Phase:** `Catalog` (ChEMBL `max_phase`: null, `oral`: false)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu: N/A**, **%F: N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 44284966; EuropePMC query ("CHEMBL36962") hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Preclinical tetrahydroquinoline-acetic acid fragment with 0 clinical trials and 0 human PK/exposure data (`PK_LOW_EXPOSURE`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=225.67 Da, ALogP=2.33, TPSA=49.33 A^2, HBD=2, HBA=2, RotB=2, Ro5_violations=0, QED=0.8124, PAINS=0, Brenk=0
- **Formula / InChIKey:** `C11H12ClNO2` | `DYKVUGYTSFVGRF-UHFFFAOYSA-N`
- **ChEMBL Structural Alerts:** 0 alerts
- **ADME implications:** Clean Ro3 fragment (`MW=225.67`, `ALogP=2.33`, `TPSA=49.33`, `QED=0.8124`, `0` PAINS/Brenk/ChEMBL alerts). Zwitterionic/anionic character (secondary tetrahydroquinoline NH + carboxylic acid) warrants experimental Caco-2 permeability and plasma clearance testing.

#### 3. Verified ChEMBL Bioactivities & Literature
- Mus musculus (CHEMBL375, Mus musculus): Inhibition = 1.44 % [assay CHEMBL720148; doc CHEMBL1130455, DOI:10.1016/S0960-894X(97)00262-X] — Inhibitory effect on vascular permeability in mice [inhibitory rate of compound 100 mg/kg administered perorally]/[inhibitory rate of diclofenac-Na 25 mg/kg administered perorally]
- Rattus norvegicus (CHEMBL376, Rattus norvegicus): Inhibition = 27.0 % [assay CHEMBL787339; doc CHEMBL1130455, DOI:10.1016/S0960-894X(97)00262-X] — Inhibitory effect on adjuvant arthritis in rats at a dose of 10 mg/kg (the value is obtained by comparison between the non-injected paw volumes of the arthritic and control)
- Rattus norvegicus (CHEMBL376, Rattus norvegicus): Inhibition = 20.0 % [assay CHEMBL878808; doc CHEMBL1130455, DOI:10.1016/S0960-894X(97)00262-X] — Inhibitory effect on adjuvant arthritis in rats at a dose of 50 mg/kg (the value is obtained by comparison between the non-injected paw volumes of the arthritic and control)
- Rattus norvegicus (CHEMBL376, Rattus norvegicus): Inhibition = 55.0 % [assay CHEMBL787338; doc CHEMBL1130455, DOI:10.1016/S0960-894X(97)00262-X] — Inhibitory effect on adjuvant arthritis in rats at a dose of 100 mg/kg (the value is obtained by comparison between the non-injected paw volumes of the arthritic and control)
- Source paper `CHEMBL1130455` (*Bioorg Med Chem Lett* 1997, `DOI:10.1016/S0960-894X(97)00262-X`) reports modest rat adjuvant arthritis inhibition (20-55% at 10-100 mg/kg) and minimal mouse vascular permeability effect (1.44% at 100 mg/kg po). No cytotoxic, hERG, or reactive alerts.