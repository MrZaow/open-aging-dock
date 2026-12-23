<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL112537 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — 15pgdh_CHEMBL112537 (CHEMBL112537)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: None, `oral`: False)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu (unbound fraction): N/A**, **oral bioavailability (%F): N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 10594954 (synonyms: CHEMBL112537, SCHEMBL6782644, BDBM50052679, N-[5-(3-Cyclohexyl-propionylamino)-2-methyl-phenyl]-benzamide); EuropePMC (`"CHEMBL112537" OR "GSMUWBHZARSZAD-UHFFFAOYSA-N" OR "BDBM50052679"`) hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Preclinical N-acylated methylphenylene diamide with 0 clinical trials and 0 human PK data (`PK_LOW_EXPOSURE`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=364.49 Da, ALogP=5.55, TPSA=58.2 A^2, HBD=2, HBA=2, RotB=6, FormalCharge=0, Ro5_violations=1, QED=0.7062
- **Formula / InChIKey:** `C23H28N2O2` | `GSMUWBHZARSZAD-UHFFFAOYSA-N`
- **RDKit Structural Alerts:** PAINS: 0 | Brenk: 0
- **ChEMBL Structural Alerts:** 0 alerts
- **ADME implications:** Carries `1` Lipinski Ro5 violation (`ALogP=5.55 > 5`, `MW=364.49`, `TPSA=58.20 A^2`, `QED=0.7062`, `0` PAINS/Brenk/ChEMBL alerts). High lipophilicity (`ALogP=5.55`) predicts poor aqueous solubility, high plasma protein binding (`fu` low), and rapid CYP clearance.

#### 3. Verified ChEMBL Bioactivities & Literature
- HepG2 (`CHEMBL395`, Homo sapiens): Activity = 50.0 % [`CHEMBL706295`; `CHEMBL1129612`, PMID:8765518] — Compound was tested in vitro for up-regulation of low density lipoprotein (LDL) receptor in human hepatocytes (HepG2 cells) at a concentration 3 uM
- Low-density lipoprotein receptor (`CHEMBL3311`, Homo sapiens): EC50 = 2000.0 nM, pChEMBL=5.70 [`CHEMBL707778`; `CHEMBL1129612`, PMID:8765518] — Concentration at which one-half of the maximum Low density lipoprotein receptor is upregulated in HepG2 cells
- **Synthesis & Risk Summary:** Source paper `CHEMBL1129612` (`PMID:8765518`, *J Med Chem* 1996) reports micromolar upregulation of low-density lipoprotein receptor (`CHEMBL3311`) in human HepG2 hepatocytes (`EC50 = 2000.0 nM`, `pChEMBL = 5.70`; `50.0%` at `3 uM`), with 0 cytotoxicity or hERG data.