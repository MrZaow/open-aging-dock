<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL26252 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — 15pgdh_CHEMBL26252 (CHEMBL26252)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: None, `oral`: False)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu (unbound fraction): N/A**, **oral bioavailability (%F): N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 10475320 (synonyms: CHEMBL26252, SCHEMBL7951110, KVQJIWCQZAHBSI-UHFFFAOYSA-N, BDBM50034472, N-[5-(3,4-Dimethyl-isoxazol-5-ylsulfamoyl)-naphthalen-1-yl]-isobutyramide); EuropePMC (`"CHEMBL26252" OR "KVQJIWCQZAHBSI-UHFFFAOYSA-N" OR "BDBM50034472"`) hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Preclinical naphthalenesulfonamide with 0 clinical trials and 0 human PK data; blocked (`PK_SAFETY_BLOCK`) by sub-micromolar Endothelin-1 (`ETA`) receptor antagonism.

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=387.46 Da, ALogP=3.84, TPSA=101.3 A^2, HBD=2, HBA=5, RotB=5, FormalCharge=0, Ro5_violations=0, QED=0.6925
- **Formula / InChIKey:** `C19H21N3O4S` | `KVQJIWCQZAHBSI-UHFFFAOYSA-N`
- **RDKit Structural Alerts:** PAINS: 0 | Brenk: 0
- **ChEMBL Structural Alerts:** 1 (Hetero_hetero [MLSMR])
- **ADME implications:** Ro5-compliant (`MW=387.46`, `ALogP=3.84`, `TPSA=101.30 A^2`, `QED=0.6925`, `0` PAINS/Brenk; ChEMBL MLSMR `Hetero_hetero` alert from isoxazole N-O). `TPSA > 100 A^2` and sulfonamide acidity limit CNS exposure while favoring hepatic/vascular distribution.

#### 3. Verified ChEMBL Bioactivities & Literature
- Endothelin-1 receptor (`CHEMBL4566`, Rattus norvegicus): IC50 = 880.0 nM, pChEMBL=6.06 [`CHEMBL674069`; `CHEMBL1128709`, PMID:7731020] — Antagonism of [125 I]ET-1 binding to the rat endothelin receptor in vascular smooth muscle VSM-A10 cells.
- **Synthesis & Risk Summary:** Source paper `CHEMBL1128709` (`PMID:7731020`, *J Med Chem* 1995) confirms sub-micromolar rat Endothelin-1 receptor antagonism (`CHEMBL4566`, `IC50 = 880.0 nM`, `pChEMBL = 6.06`), a pharmacologic class associated with hypotension, fluid retention/edema, hepatotoxicity, and teratogenicity.