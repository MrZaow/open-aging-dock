<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL30077 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — 15pgdh_CHEMBL30077 (CHEMBL30077)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: None, `oral`: False)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu (unbound fraction): N/A**, **oral bioavailability (%F): N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 10473627 (synonyms: CHEMBL30077, SCHEMBL7939780, BDBM50034485, N-[6-(3,4-Dimethyl-isoxazol-5-ylsulfamoyl)-naphthalen-1-yl]-acetamide); EuropePMC (`"CHEMBL30077" OR "DOYCEWNTYKDBOG-UHFFFAOYSA-N" OR "BDBM50034485"`) hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Preclinical N-acetyl-aminonaphthalenesulfonamide analog with 0 clinical trials and 0 human PK data (`PK_LOW_EXPOSURE`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=359.41 Da, ALogP=3.2, TPSA=101.3 A^2, HBD=2, HBA=5, RotB=4, FormalCharge=0, Ro5_violations=0, QED=0.7447
- **Formula / InChIKey:** `C17H17N3O4S` | `DOYCEWNTYKDBOG-UHFFFAOYSA-N`
- **RDKit Structural Alerts:** PAINS: 0 | Brenk: 0
- **ChEMBL Structural Alerts:** 1 (Hetero_hetero [MLSMR])
- **ADME implications:** Ro5-compliant (`MW=359.41`, `ALogP=3.20`, `TPSA=101.30 A^2`, `QED=0.7447`, `0` PAINS/Brenk; MLSMR `Hetero_hetero` on isoxazole). Elevated `TPSA=101.30 A^2` restricts passive BBB penetration; metabolic deacetylation of the N-acetyl-aminonaphthalene motif should be checked for aniline/Ames risk.

#### 3. Verified ChEMBL Bioactivities & Literature
- Endothelin-1 receptor (`CHEMBL4566`, Rattus norvegicus): IC50 = 2700.0 nM, pChEMBL=5.57 [`CHEMBL676097`; `CHEMBL1128243`, PMID:7861414] — Inhibition of [125I]endothelin-l binding to endothelin A receptor of rat thoracic aorta smooth muscle cells
- Endothelin-1 receptor (`CHEMBL4566`, Rattus norvegicus): IC50 = 2700.0 nM, pChEMBL=5.57 [`CHEMBL674069`; `CHEMBL1128709`, PMID:7731020] — Antagonism of [125 I]ET-1 binding to the rat endothelin receptor in vascular smooth muscle VSM-A10 cells.
- Oryctolagus cuniculus (`CHEMBL374`, Oryctolagus cuniculus): Kb = 40000.0 nM [`CHEMBL769720`; `CHEMBL1128709`, PMID:7731020] — In vitro functional antagonistic testing by obtaining ET-1 concentration response curves in rabbit carotid artery rings in the presence or absence of antagonist.
- **Synthesis & Risk Summary:** Source papers `CHEMBL1128709` (`PMID:7731020`) and `CHEMBL1128243` (`PMID:7861414`) report micromolar rat Endothelin-1 receptor binding (`IC50 = 2700.0 nM`, `pChEMBL = 5.57`) and weak functional antagonism in rabbit carotid artery rings (`Kb = 40000.0 nM`), ~3-fold weaker than `CHEMBL26252`.