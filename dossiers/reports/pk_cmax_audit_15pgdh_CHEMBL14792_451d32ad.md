<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL14792 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — 15pgdh_CHEMBL14792 (CHEMBL14792)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: None, `oral`: False)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu (unbound fraction): N/A**, **oral bioavailability (%F): N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 54681484 (synonyms: CHEMBL14792, SCHEMBL6953390, LXFQYMRGGBXRFR-UHFFFAOYSA-N, BDBM50287022, 3-Benzylsulfanyl-4-hydroxy-6-m-tolyl-pyran-2-one); EuropePMC (`"CHEMBL14792" OR "LXFQYMRGGBXRFR-UHFFFAOYSA-N" OR "BDBM50287022"`) hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Preclinical 4-hydroxy-2H-pyran-2-one thioether with 0 clinical trials and 0 human PK data (`PK_LOW_EXPOSURE`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=324.4 Da, ALogP=4.61, TPSA=50.44 A^2, HBD=1, HBA=4, RotB=4, FormalCharge=0, Ro5_violations=0, QED=0.7119
- **Formula / InChIKey:** `C19H16O3S` | `LXFQYMRGGBXRFR-UHFFFAOYSA-N`
- **RDKit Structural Alerts:** PAINS: 0 | Brenk: 0
- **ChEMBL Structural Alerts:** 0 alerts
- **ADME implications:** Ro5-compliant (`MW=324.40`, `ALogP=4.61`, `TPSA=50.44 A^2`, `QED=0.7119`, `0` PAINS/Brenk/ChEMBL alerts). Elevated lipophilicity (`ALogP=4.61`) and an oxidizable benzyl thioether warrant hepatocyte CLint and plasma `fu` characterization.

#### 3. Verified ChEMBL Bioactivities & Literature
- Human immunodeficiency virus type 1 protease (`CHEMBL243`, Human immunodeficiency virus 1): IC50 = 860.0 nM, pChEMBL=6.07 [`CHEMBL763239`; `CHEMBL1149949`, DOI:10.1016/0960-894X(96)00185-0] — In vitro inhibitory activity against HIV-1 protease(PR).
- **Synthesis & Risk Summary:** Source paper `CHEMBL1149949` (`DOI:10.1016/0960-894X(96)00185-0`, *Bioorg Med Chem Lett* 1996) reports sub-micromolar inhibition of viral HIV-1 protease (`CHEMBL243`, `IC50 = 860.0 nM`, `pChEMBL = 6.07`), with 0 human target, cytotoxicity, or hERG data; prospective human aspartyl protease (e.g., BACE1/cathepsin D) counterscreening is advised.