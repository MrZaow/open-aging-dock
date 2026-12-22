<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL21841 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — nlrp3_CHEMBL21841 (CHEMBL21841)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `nlrp3` | **Phase:** `Catalog` (ChEMBL `max_phase`: null, `oral`: false)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu: N/A**, **%F: N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 9977253; EuropePMC query ("CHEMBL21841" OR "BDBM50043679") hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Although part of a preclinical methoxytetrahydropyran series related to ZD-2138 (`PMID:8289184`), `CHEMBL21841` itself has 0 clinical trials and 0 human PK data (`PK_LOW_EXPOSURE`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=383.42 Da, ALogP=3.25, TPSA=60.69 A^2, HBD=1, HBA=4, RotB=4, Ro5_violations=0, QED=0.7514, PAINS=0, Brenk=0
- **Formula / InChIKey:** `C22H22FNO4` | `ZLIRHRGDDUHGHJ-UHFFFAOYSA-N`
- **ChEMBL Structural Alerts:** 0 alerts
- **ADME implications:** Well-balanced drug-like properties (`MW=383.42`, `ALogP=3.25`, `TPSA=60.69`, `QED=0.7514`, `0` Ro5, `0` PAINS/Brenk/ChEMBL alerts) compatible with oral absorption, pending experimental microsomal clearance, solubility, and in vivo PK validation.

#### 3. Verified ChEMBL Bioactivities & Literature
- Polyunsaturated fatty acid 5-lipoxygenase (CHEMBL215, Homo sapiens): IC50 = 1100.0 nM [assay CHEMBL618007; doc CHEMBL1127840, PMID:8289184] — Inhibition of 5-lipoxygenase from human whole blood
- Source paper `CHEMBL1127840` (`PMID:8289184`, *J Med Chem* 1994) measures human whole-blood 5-lipoxygenase inhibition (IC50 = 1100 nM; PubChem AID 6720 Active = 1.1 uM). No cytotoxicity, hERG, or reactive structural alerts are documented.