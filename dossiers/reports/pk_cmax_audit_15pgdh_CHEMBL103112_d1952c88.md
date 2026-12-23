<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL103112 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — 15pgdh_CHEMBL103112 (CHEMBL103112)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: None, `oral`: False)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu (unbound fraction): N/A**, **oral bioavailability (%F): N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 6539604 (synonyms: N-[6-(3,4-difluorophenyl)-1H-indazol-3-yl]cyclopropanecarboxamide, BDBM8380, CHEMBL103112); EuropePMC (`"CHEMBL103112" OR "DTGPKFQJLDVXNF-UHFFFAOYSA-N" OR "BDBM8380"`) hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Preclinical 6-(3,4-difluorophenyl)-1H-indazole-3-carboxamide with 0 clinical trials and 0 human PK data (`PK_LOW_EXPOSURE`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=313.31 Da, ALogP=3.86, TPSA=57.78 A^2, HBD=2, HBA=2, RotB=3, FormalCharge=0, Ro5_violations=0, QED=0.7712
- **Formula / InChIKey:** `C17H13F2N3O` | `DTGPKFQJLDVXNF-UHFFFAOYSA-N`
- **RDKit Structural Alerts:** PAINS: 0 | Brenk: 0
- **ChEMBL Structural Alerts:** 0 alerts
- **ADME implications:** Compact Ro5-compliant hinge-binder scaffold (`MW=313.31`, `ALogP=3.86`, `TPSA=57.78 A^2`, `HBD=2`, `HBA=2`, `RotB=3`, `QED=0.7712`, `0` PAINS/Brenk/ChEMBL alerts), pending experimental solubility, microsomal CLint, and kinome selectivity.

#### 3. Verified ChEMBL Bioactivities & Literature
- Glycogen synthase kinase-3 alpha (`CHEMBL2850`, Homo sapiens): IC50 > 1000.0 nM [`CHEMBL686309`; `CHEMBL1136207`, PMID:12941333] — Inhibitory concentration against glycogen synthase kinase-3 alpha
- Cyclin-dependent kinase 2 (`CHEMBL301`, Homo sapiens): IC50 > 1000.0 nM [`CHEMBL661128`; `CHEMBL1136207`, PMID:12941333] — Inhibitory concentration against cyclin-dependent kinase 2
- **Synthesis & Risk Summary:** Source paper `CHEMBL1136207` (`PMID:12941333`, *Bioorg Med Chem Lett* 2003) records only censored kinase inactivity bounds on human GSK-3alpha (`CHEMBL2850`, `IC50 > 1000.0 nM`) and CDK2 (`CHEMBL301`, `IC50 > 1000.0 nM`). Because the 3-acylaminoindazole motif is a canonical kinase hinge-binding scaffold, broad kinome counterscreening is required.