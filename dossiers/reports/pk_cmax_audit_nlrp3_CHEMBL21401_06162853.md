<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL21401 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — nlrp3_CHEMBL21401 (CHEMBL21401)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `nlrp3` | **Phase:** `Catalog` (ChEMBL `max_phase`: null, `oral`: false)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu: N/A**, **%F: N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 10385788; EuropePMC query ("CHEMBL21401" OR "BDBM50043665") hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Preclinical ZD-2138-class analog (`PMID:8289184`) with 0 clinical trials and 0 human PK data (`PK_LOW_EXPOSURE`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=391.47 Da, ALogP=3.75, TPSA=57.53 A^2, HBD=0, HBA=4, RotB=5, Ro5_violations=0, QED=0.6646, PAINS=0, Brenk=0
- **Formula / InChIKey:** `C24H25NO4` | `ZDOHTEDHUXUXQF-UHFFFAOYSA-N`
- **ChEMBL Structural Alerts:** 1 (Ketone [MLSMR]) (acetyl methyl ketone flagged by MLSMR Ketone; RDKit PAINS=0, Brenk=0).
- **ADME implications:** Ro5-compliant (`MW=391.47`, `ALogP=3.75`, `TPSA=57.53`, `HBD=0`, `QED=0.6646`), favorable predicted permeability, but completely uncharacterized human PK/exposure.

#### 3. Verified ChEMBL Bioactivities & Literature
- Polyunsaturated fatty acid 5-lipoxygenase (CHEMBL215, Homo sapiens): IC50 = 100.0 nM [assay CHEMBL618007; doc CHEMBL1127840, PMID:8289184] — Inhibition of 5-lipoxygenase from human whole blood
- Source paper `CHEMBL1127840` (`PMID:8289184`, *J Med Chem* 1994) reports potent non-redox human whole-blood 5-LOX inhibition (`IC50 = 100 nM`, `pChEMBL = 7.00`; PubChem AID 6720 Active = 0.1 uM). No cytotoxicity, hERG, or reactive structural alerts exist, though 100 nM 5-LOX pharmacology is an important off-target selectivity consideration.