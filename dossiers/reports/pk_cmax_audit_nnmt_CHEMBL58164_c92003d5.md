<!-- task_key=pk_cmax_audit:nnmt_CHEMBL58164 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — nnmt_CHEMBL58164 (CHEMBL58164)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `nnmt` | **Phase:** `Catalog` (ChEMBL `max_phase`: null, `oral`: false)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu: N/A**, **%F: N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 15168452; EuropePMC query ("CHEMBL58164") hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Preclinical kynurenic acid-derived fragment with 0 clinical trials and 0 human PK data (`PK_LOW_EXPOSURE`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=225.63 Da, ALogP=1.79, TPSA=66.40 A^2, HBD=2, HBA=3, RotB=1, Ro5_violations=0, QED=0.7649, PAINS=0, Brenk=0
- **Formula / InChIKey:** `C10H8ClNO3` | `LJWQVSYHJDFKQC-UHFFFAOYSA-N`
- **ChEMBL Structural Alerts:** 1 (Ketone [MLSMR]) (dihydroquinolinone carbonyl flagged by MLSMR Ketone; RDKit PAINS=0, Brenk=0).
- **ADME implications:** Polar low-MW carboxylic acid (`MW=225.63`, `ALogP=1.79`, `TPSA=66.40`, `QED=0.7649`, `0` Ro5); ionized carboxylate at pH 7.4 typically limits passive CNS permeation and favors renal/OAT clearance.

#### 3. Verified ChEMBL Bioactivities & Literature
- Glutamate NMDA receptor (CHEMBL1907608, Rattus norvegicus): IC50 = 6960.0 nM [assay CHEMBL746728; doc CHEMBL1126052, PMID:1534583] — Concentration required to inhibit 50% of the specific binding of [3H]glycine to NMDA receptor prepared from rat cerebral cortex and hippocampus
- Source paper `CHEMBL1126052` (`PMID:1534583`, *J Med Chem* 1992) reports weak micromolar affinity at the rat brain NMDA receptor glycine site (`IC50 = 6960 nM` / `6.96 uM`). No potent (<1 uM) off-target, cytotoxic, hERG, or reactive alert.