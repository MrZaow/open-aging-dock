<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL30882 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — 15pgdh_CHEMBL30882 (CHEMBL30882)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: None, `oral`: False)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu (unbound fraction): N/A**, **oral bioavailability (%F): N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 1883486 (synonyms: ZINC2255623, CBDivE_006106, CHEMBL30882, SCHEMBL6781147, MFCD00339120); EuropePMC (`"CHEMBL30882" OR "QGIGMGCKKMNIBJ-UHFFFAOYSA-N" OR "ZINC2255623" OR "CBDivE_006106" OR "STK372769"`) hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Preclinical dihydropyrroloquinoline with 0 clinical trials and 0 human PK data; blocked (`PK_SAFETY_BLOCK`) by selective human P-gp (`ABCB1`) inhibition and recorded mouse toxicity.

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=400.53 Da, ALogP=4.22, TPSA=48.47 A^2, HBD=1, HBA=4, RotB=5, FormalCharge=0, Ro5_violations=0, QED=0.6966
- **Formula / InChIKey:** `C25H28N4O` | `QGIGMGCKKMNIBJ-UHFFFAOYSA-N`
- **RDKit Structural Alerts:** PAINS: 0 | Brenk: 0
- **ChEMBL Structural Alerts:** 0 alerts
- **ADME implications:** Ro5-compliant (`MW=400.53`, `ALogP=4.22`, `TPSA=48.47 A^2`, `QED=0.6966`, `0` PAINS/Brenk/ChEMBL alerts), but lipophilic basic piperidine-quinoline properties drive P-gp transporter blockade and potential CNS/hERG liabilities.

#### 3. Verified ChEMBL Bioactivities & Literature
- MCF7 (`CHEMBL387`, Homo sapiens): Toxicity = 0.0 % [`CHEMBL814542`; `CHEMBL1149323`, PMID:14998330] — Toxicity was determined against of MCF-7 cells at a dose of 10 ug/mL
- ATP-dependent translocase ABCB1 (`CHEMBL4302`, Homo sapiens): Ratio = 18.0 [`CHEMBL843922`; `CHEMBL1149323`, PMID:14998330] — Pgp antagonism was determined percentage of NCI/ADR cells surviving in the absence of vinblastine/percentage of NCI/ADR cells surviving in the presence of vinblastine
- Multidrug resistance-associated protein 1 (`CHEMBL3004`, Homo sapiens): Ratio 1.1 [`CHEMBL847747`; `CHEMBL1149323`, PMID:14998330] — MRP1 antagonism was determined percentage of MCF-7/VP cells surviving in the absence of vincristine/percentage of MCF-7/VP cells surviving in the presence of vincristine
- Unchecked (`CHEMBL612545`, N/A): Ratio 16.0 [`CHEMBL849715`; `CHEMBL1149323`, PMID:14998330] — Ratio of the Pgp to that of MRP1 was determined
- ADMET (`CHEMBL612558`, N/A): Toxicity = 14.0 uM [`CHEMBL811670`; `CHEMBL1149323`, PMID:14998330] — Toxicity against mice
- ATP-dependent translocase ABCB1 (`CHEMBL4302`, Homo sapiens): Activity = 9.0 [`CHEMBL751609`; `CHEMBL1149323`, PMID:14998330] — Compound was evaluated for broad range of antagonistic activity against P-glycoprotein (Pgp) value expressed as IC20
- Unchecked (`CHEMBL612545`, N/A): Activity = 1.0 [`CHEMBL748446`; `CHEMBL1149323`, PMID:14998330] — Compound was evaluated for broad range of antagonistic activity against multi drug resistance-related protein (MRP) value expressed as IC20
- **Synthesis & Risk Summary:** Source paper `CHEMBL1149323` (`PMID:14998330`, *J Med Chem* 2004) documents selective antagonism of human P-glycoprotein (`CHEMBL4302`, `Ratio=18.0`, `Activity=9.0`, `Pgp/MRP1 ratio=16.0` vs `MRP1 Ratio=1.1`), creating systemic drug-drug interaction risks across co-medications, plus ChEMBL-recorded `Toxicity = 14.0 uM` against mice (`assay CHEMBL811670`; MCF-7 toxicity `0.0%` at `10 ug/mL`).