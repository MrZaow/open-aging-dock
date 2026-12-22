<!-- task_key=pk_cmax_audit:nlrp3_AI_DES_9438a047 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — nlrp3_AI_DES_9438a047 (AI_DES_9438a047)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `nlrp3` | **Phase:** `AI Design`

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu: N/A**, **%F: N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 0 (not indexed); EuropePMC query ("AI_DES_9438a047") hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Unsynthesized de-aza analog of ETP-46464 with 0 wet-lab assays and 0 human PK data (`PK_LOW_EXPOSURE`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=461.52 Da, ALogP=6.20, TPSA=96.42 A^2, HBD=1, HBA=4, RotB=4, Ro5_violations=1, QED=0.3915, PAINS=0, Brenk=0
- **Formula / InChIKey:** `C29H23N3O3` | `ARXOAOJOMNQSMU-UHFFFAOYSA-N`
- **ChEMBL Structural Alerts:** N/A (0 exact ChEMBL matches; RDKit PAINS=0, Brenk=0).
- **ADME implications:** Severe lipophilicity and drug-likeness liabilities: **`ALogP=6.20`** triggers 1 Lipinski Ro5 violation and low **`QED=0.3915`** across a flat polyaromatic benzoxazinone-biphenyl core (`MW=461.52`, `TPSA=96.42`), predicting very poor aqueous solubility, high nonspecific plasma protein binding (extremely low `fu`), and low unbound systemic/target exposure.

#### 3. Verified ChEMBL Bioactivities & Analog Search
- **Exact ChEMBL match:** None (0 activities).
- **ChEMBL >=70% similarity:** 0 hits. Nearest >=50% ChEMBL neighbor is CHEMBL3334621 (55.3%) (`CHEMBL3334621`, mTOR IC50 = 0.6 nM, ATR IC50 = 14.0 nM), reflecting the parent ETP scaffold; although hinge nitrogens were removed in `AI_DES_9438a047`, kinase counter-screening (mTOR/ATR/PIKK) is required before progression.