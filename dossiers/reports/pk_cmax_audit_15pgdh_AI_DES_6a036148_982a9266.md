<!-- task_key=pk_cmax_audit:15pgdh_AI_DES_6a036148 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — 15pgdh_AI_DES_6a036148 (AI_DES_6a036148)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Phase:** `AI Design`

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu: N/A**, **%F: N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 0 (not indexed); EuropePMC query ("AI_DES_6a036148") hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** De novo AI-designed pyrazole-indoline carboxylic acid with 0 synthesis, 0 wet-lab bioactivity, and 0 human PK data (`PK_LOW_EXPOSURE`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=429.40 Da, ALogP=3.94, TPSA=75.43 A^2, HBD=1, HBA=3, RotB=4, Ro5_violations=0, QED=0.6819, PAINS=0, Brenk=0
- **Formula / InChIKey:** `C22H18F3N3O3` | `VZDRPVONHQQAHF-UHFFFAOYSA-N`
- **ChEMBL Structural Alerts:** N/A (0 exact ChEMBL matches; RDKit PAINS=0, Brenk=0).
- **ADME implications:** Ro5-compliant (`MW=429.40`, `ALogP=3.94`, `TPSA=75.43 A^2`, `HBD=1`, `QED=0.6819`). The ionizable pyrazole-3-carboxylic acid is intended to restrict CNS entry while supporting oral absorption, but metabolic stability (indoline C-N/benzylic oxidation), acyl glucuronidation, solubility, and unbound Cmax remain completely unmeasured.

#### 3. Verified ChEMBL Bioactivities & Analog Search
- **Exact ChEMBL match:** None (0 activities).
- **ChEMBL >=70% similarity:** 0 hits. Nearest >=50% ChEMBL neighbors: CHEMBL2171124 (63.2%), CHEMBL4289355 (59.0%), CHEMBL5567000 (53.9%). No verified cytotoxic, hERG, or reactive structural alert detected.