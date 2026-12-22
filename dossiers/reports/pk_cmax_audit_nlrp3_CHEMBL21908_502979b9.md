<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL21908 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — nlrp3_CHEMBL21908 (CHEMBL21908)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `nlrp3` | **Phase:** `Catalog` (ChEMBL `max_phase`: null, `oral`: false)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu: N/A**, **%F: N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 10090114; EuropePMC name/ID query hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Preclinical matched-pair analog to `CHEMBL21841` with 0 clinical trials and 0 human PK measurements (`PK_LOW_EXPOSURE`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=363.46 Da, ALogP=4.19, TPSA=40.46 A^2, HBD=0, HBA=3, RotB=4, Ro5_violations=0, QED=0.6979, PAINS=0, Brenk=0
- **Formula / InChIKey:** `C23H25NO3` | `BXQNKIDKQSPDNB-UHFFFAOYSA-N`
- **ChEMBL Structural Alerts:** 0 alerts
- **ADME implications:** Moderate-high lipophilicity (`ALogP=4.19`) and low polar surface area (`TPSA=40.46 A^2`, `HBD=0`) favor passive membrane permeability, but `ALogP > 4` with `0` HBDs can increase plasma protein binding (`fu` reduction) and CYP-mediated oxidative clearance; no experimental PK data exist.

#### 3. Verified ChEMBL Bioactivities & Literature
- Polyunsaturated fatty acid 5-lipoxygenase (CHEMBL215, Homo sapiens): IC50 = 440.0 nM [assay CHEMBL618007; doc CHEMBL1127840, PMID:8289184] — Inhibition of 5-lipoxygenase from human whole blood
- Source paper `CHEMBL1127840` (`PMID:8289184`, *J Med Chem* 1994) reports non-redox human whole-blood 5-LOX IC50 = 440 nM (PubChem AID 6720 Active = 0.44 uM). No cytotoxicity, hERG, or reactive alerts observed.