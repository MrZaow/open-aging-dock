<!-- task_key=pk_cmax_audit:nnmt_CHEMBL107280 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — nnmt_CHEMBL107280 (CHEMBL107280)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `nnmt` | **Phase:** `Catalog` (ChEMBL `max_phase`: null, `oral`: false)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu: N/A**, **%F: N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 6435514; EuropePMC query ("CHEMBL107280" OR "93040-60-9") hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Zero human trials or human PK data; blocked on structural reactivity plus verified in vivo acute toxicity and CNS depressant liability (`PK_SAFETY_BLOCK`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=243.23 Da, ALogP=2.85, TPSA=29.10 A^2, HBD=1, HBA=1, RotB=3, Ro5_violations=0, QED=0.8125, PAINS=0, Brenk=1 (Michael_acceptor_1)
- **Formula / InChIKey:** `C12H12F3NO` | `FCIHMGBPVMONLW-VOTSOKGWSA-N`
- **ChEMBL Structural Alerts:** 2 (Michael acceptor [Dundee]; vinyl michael acceptor1 [MLSMR])
- **Safety / Reactivity Liability:** Contains an alpha,beta-unsaturated cinnamamide electrophile flagged by both RDKit Brenk (`Michael_acceptor_1`) and ChEMBL (`Michael acceptor` [Dundee]; `vinyl michael acceptor1` [MLSMR]), posing covalent GSH-adduct and off-target reactivity risks.

#### 3. Verified ChEMBL Bioactivities & In Vivo Toxicity
- Rattus norvegicus (CHEMBL376, Rattus norvegicus): LD50 = 333.3 mg.kg-1 [assay CHEMBL787496; doc CHEMBL1123065, PMID:3965710] — Lethal dose was obtained by 2-h post administration (ip), using four male Royal Hart Wistar rats
- Mus musculus (CHEMBL375, Mus musculus): ED50 = 90.0 mg.kg-1 [assay CHEMBL724592; doc CHEMBL1123065, PMID:3965710] — Effective dose against Mice ataxia, ip administration
- Mus musculus (CHEMBL375, Mus musculus): ND50 > 75.0 mg kg-1 [assay CHEMBL720371; doc CHEMBL1123065, PMID:3965710] — Effective dose against loss of righting reflex in mice;10 mice per dose(ip)
- Mus musculus (CHEMBL375, Mus musculus): RD50 > 75.0 mg kg-1 [assay CHEMBL723426; doc CHEMBL1123065, PMID:3965710] — Ability to reinduce anesthesia (70 mg/kg, iv) following recovery of loss of righting reflex obtained with hexobarbital.
- Source paper `CHEMBL1123065` (`PMID:3965710`, *J Med Chem* 1985, sleep-inducing trifluoromethyl-cinnamamides) documents acute intraperitoneal lethality in Wistar rats (`LD50 = 333.3 mg/kg` at 2 h) and CNS ataxia in mice (`ED50 = 90.0 mg/kg` ip; loss of righting reflex ND50 > 75.0 mg/kg ip).