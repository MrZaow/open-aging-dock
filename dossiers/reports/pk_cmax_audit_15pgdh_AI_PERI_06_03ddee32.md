<!-- task_key=pk_cmax_audit:15pgdh_AI_PERI_06 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — 15pgdh_AI_PERI_06 (AI_PERI_06)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Phase:** `AI De Novo`

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu: N/A**, **%F: N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 0 (not indexed); EuropePMC query ("AI_PERI_06") hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** De novo alkyne-free benzotriazole-amide carboxylic acid with 0 synthesis, 0 wet-lab assays, and 0 human PK data (`PK_LOW_EXPOSURE`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=364.41 Da, ALogP=2.75, TPSA=99.18 A^2, HBD=2, HBA=4, RotB=4, Ro5_violations=0, QED=0.7415, PAINS=0, Brenk=0
- **Formula / InChIKey:** `C20H20N4O3` | `KUODHQFDAUQRRR-UHFFFAOYSA-N`
- **ChEMBL Structural Alerts:** N/A (0 exact ChEMBL matches; RDKit PAINS=0, Brenk=0).
- **ADME implications:** Clean drug-like profile (`MW=364.41`, `ALogP=2.75`, `TPSA=99.18 A^2`, `QED=0.7415`, `0` Ro5). Replacing the N-propargyl basic piperidine with a neutral tertiary amide eliminates both the `triple_bond` MAO alert and the basic-amine NR2B/hERG pharmacophore; carboxylic acid ionization (`TPSA 99.18`) supports peripheral retention but requires experimental permeability/clearance measurement.

#### 3. Verified ChEMBL Bioactivities & Analog Search
- **Exact ChEMBL match:** None (0 activities).
- **ChEMBL >=70% similarity:** 0 hits. Nearest >=50% ChEMBL neighbors: CHEMBL4895916 (60.7%), CHEMBL4906821 (59.0%), CHEMBL5491678 (57.9%). No cytotoxic, hERG, or reactive structural alerts.