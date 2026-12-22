<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL18045 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — nlrp3_CHEMBL18045 (CHEMBL18045)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `nlrp3` | **Phase:** `Catalog` (ChEMBL `max_phase`: null, `oral`: false)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu: N/A**, **%F: N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 14548122; EuropePMC query ("CHEMBL18045") hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Zero human PK or clinical data. Moreover, preclinical guinea pig functional data directly indicate poor oral exposure: intraduodenal dosing (25 mg/kg) gave 78% inhibition, whereas peroral dosing (50 mg/kg) yielded only 3% inhibition (`PK_LOW_EXPOSURE`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=354.39 Da, ALogP=2.75, TPSA=85.36 A^2, HBD=1, HBA=5, RotB=3, Ro5_violations=0, QED=0.7816, PAINS=0, Brenk=0
- **Formula / InChIKey:** `C18H14N2O4S` | `AYFGPFPEBKQVCU-UHFFFAOYSA-N`
- **ChEMBL Structural Alerts:** 1 (Ketone [MLSMR]) (cyclic lactam carbonyl flagged by MLSMR Ketone; RDKit PAINS=0, Brenk=0).
- **ADME implications:** Compact, polar scaffold (`MW=354.39`, `ALogP=2.75`, `TPSA=85.36`, `QED=0.7816`, `0` Ro5), yet poor oral functional efficacy in guinea pig suggests low oral bioavailability (`%F`) or rapid first-pass clearance.

#### 3. Verified ChEMBL Bioactivities & Literature
- Cysteinyl leukotriene receptor (CHEMBL2094254, Homo sapiens): Inhibition = 78.0 % [assay CHEMBL685980; doc CHEMBL1124479, PMID:2498516] — Inhibition of Leukotriene D4 induced bronchoconstriction when compound was administered intraduodenally at a dose of 25 mg/kg in guinea pig
- Cavia porcellus (CHEMBL369, Cavia porcellus): Inhibition = 62.0 % [assay CHEMBL684322; doc CHEMBL1124479, PMID:2498516] — Inhibition of ovalbumin-induced bronchoconstriction when compound was administered intraduodenally at a dose of 50 mg/kg in guinea pig
- Cavia porcellus (CHEMBL369, Cavia porcellus): Inhibition = 3.0 % [assay CHEMBL680882; doc CHEMBL1124479, PMID:2498516] — Inhibition of Leukotriene D4 induced bronchoconstriction when compound was administered perorally at a dose of 50 mg/kg in guinea pig
- Source paper `CHEMBL1124479` (`PMID:2498516`, *J Med Chem* 1989) documents leukotriene D4 antagonist screening in guinea pigs. No cytotoxicity, hERG, or reactive toxic alerts are reported.