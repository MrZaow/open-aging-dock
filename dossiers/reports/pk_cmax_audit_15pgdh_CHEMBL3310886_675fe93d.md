<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3310886 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — 15pgdh_CHEMBL3310886 (CHEMBL3310886)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: None, `oral`: False)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu (unbound fraction): N/A**, **oral bioavailability (%F): N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 118706869 (synonyms: CHEMBL3310886, BDBM50054194); EuropePMC (`"CHEMBL3310886" OR "WBDOHKCDPBLZOB-UHFFFAOYSA-N" OR "BDBM50054194"`) hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Preclinical 2,2'-dihydroxybenzophenone biphenyl with 0 clinical trials and 0 human PK data; blocked (`PK_SAFETY_BLOCK`) by potent human GSTA1 detoxification enzyme inhibition and Caco-2 cytotoxicity.

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=290.32 Da, ALogP=4.0, TPSA=57.53 A^2, HBD=2, HBA=3, RotB=3, FormalCharge=0, Ro5_violations=0, QED=0.7169
- **Formula / InChIKey:** `C19H14O3` | `WBDOHKCDPBLZOB-UHFFFAOYSA-N`
- **RDKit Structural Alerts:** PAINS: 0 | Brenk: 0
- **ChEMBL Structural Alerts:** 1 (Ketone [MLSMR])
- **ADME implications:** Compact lipophilic polyphenol (`MW=290.32`, `ALogP=4.00`, `TPSA=57.53 A^2`, `QED=0.7169`, `0` PAINS/Brenk; MLSMR `Ketone` alert). Diphenolic scaffold is prone to rapid Phase II UGT/SULT clearance and redox/photochemical benzophenone liabilities.

#### 3. Verified ChEMBL Bioactivities & Literature
- Glutathione S-transferase A1 (`CHEMBL3409`, Homo sapiens): IC50 = 1770.0 nM, pChEMBL=5.75 [`CHEMBL3369278`; `CHEMBL3352649`, PMID:25002233] — Inhibition of human GSTA1 activity assessed as conjugation between CDNB and GSH
- ADMET (`CHEMBL612558`, N/A): LC50 = 31360.0 nM [`CHEMBL3369279`; `CHEMBL3352649`, PMID:25002233] — Cytotoxicity against human Caco2 cells assessed as viability after 48 hrs by MTT assay
- Glutathione S-transferase A1 (`CHEMBL3409`, Homo sapiens): Ki = 1470.0 nM, pChEMBL=5.83 [`CHEMBL3369280`; `CHEMBL3352649`, PMID:25002233] — Competitive inhibition of human GSTA1 activity by double reciprocal Lineweaver-Burk graph
- Glutathione S-transferase A1 (`CHEMBL3409`, Homo sapiens): Inhibition = 86.1 % [`CHEMBL3369281`; `CHEMBL3352649`, PMID:25002233] — Inhibition of human GSTA1 activity assessed as conjugation between CDNB and GSH at 25 uM
- Glutathione S-transferase A1 (`CHEMBL3409`, Homo sapiens): IC50 = 180.0 nM, pChEMBL=6.75 [`CHEMBL5260871`; `CHEMBL5260792`, PMID:30542530] — Inhibition of recombinant human GSTA1-1
- **Synthesis & Risk Summary:** Source papers `CHEMBL5260792` (`PMID:30542530`) and `CHEMBL3352649` (`PMID:25002233`) document potent inhibition of recombinant human glutathione S-transferase A1 (`CHEMBL3409`, `IC50 = 180.0 nM`, `pChEMBL = 6.75`; plus `IC50 = 1770.0 nM` and competitive `Ki = 1470.0 nM`), impairing cellular electrophile/peroxide detoxification, alongside human Caco-2 cytotoxicity (`LC50 = 31360.0 nM`).