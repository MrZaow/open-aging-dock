<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL95876 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — 15pgdh_CHEMBL95876 (CHEMBL95876)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: None, `oral`: False)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu (unbound fraction): N/A**, **oral bioavailability (%F): N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 11428185 (synonyms: CHEMBL95876); EuropePMC (`"CHEMBL95876" OR "GWDTXLWSUGQOBE-FDMDGMSGSA-N"`) hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Preclinical alpha,beta-unsaturated cinnamamide with 0 clinical trials and 0 human PK data; blocked (`PK_SAFETY_BLOCK`) by electrophilic Michael acceptor structural alerts.

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=354.43 Da, ALogP=3.55, TPSA=41.57 A^2, HBD=1, HBA=3, RotB=5, FormalCharge=0, Ro5_violations=0, QED=0.8351
- **Formula / InChIKey:** `C21H23FN2O2` | `GWDTXLWSUGQOBE-FDMDGMSGSA-N`
- **RDKit Structural Alerts:** PAINS: 0 | Brenk: Michael_acceptor_1
- **ChEMBL Structural Alerts:** 2 (Michael acceptor [Dundee]; vinyl michael acceptor1 [MLSMR])
- **ADME implications:** Although Ro5-compliant (`MW=354.43`, `ALogP=3.55`, `TPSA=41.57 A^2`, `QED=0.8351`), RDKit Brenk (`Michael_acceptor_1`) and ChEMBL (`Michael acceptor` [Dundee], `vinyl michael acceptor1` [MLSMR]) flag the conjugated acrylamide olefin for nonspecific thiol/GSH covalent reactivity and idiosyncratic toxicity.

#### 3. Verified ChEMBL Bioactivities & Literature
- Potassium voltage-gated channel subfamily KQT member 2 (`CHEMBL2985`, Mus musculus): Control = 127.0 % [`CHEMBL700522`; `CHEMBL1149174`, PMID:15139767] — Ability to open cloned mKCNQ2 channel expressed in Xenopus laevis oocytes at 10 uM expressed as percent of compound-free control current at -40 mV
- **Synthesis & Risk Summary:** Source paper `CHEMBL1149174` (`PMID:15139767`, *J Med Chem* 2004) reports mouse KCNQ2 potassium channel opening (`127.0%` of control current at 10 uM in *Xenopus* oocytes). Low TPSA (`41.57 A^2`) further indicates CNS penetration risk alongside the reactive Michael acceptor warhead.