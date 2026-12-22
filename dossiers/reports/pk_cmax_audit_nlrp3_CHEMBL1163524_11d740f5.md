<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL1163524 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — nlrp3_CHEMBL1163524 (CHEMBL1163524)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `nlrp3` | **Phase:** `Catalog` (ChEMBL `max_phase`: null, `oral`: false)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu: N/A**, **%F: N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 46906281; EuropePMC query ("CHEMBL1163524" OR "BDBM50321136") hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Only in vitro human liver microsome (HLM) turnover is reported (`CL = 13.0 mL/min/g`); 0 in vivo animal or human PK/Cmax/fu/%F data exist (`PK_LOW_EXPOSURE`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=390.44 Da, ALogP=2.21, TPSA=97.54 A^2, HBD=1, HBA=4, RotB=4, Ro5_violations=0, QED=0.8095, PAINS=0, Brenk=0
- **Formula / InChIKey:** `C19H19FN2O4S` | `FZOJAYJACBTLNA-UHFFFAOYSA-N`
- **ChEMBL Structural Alerts:** 1 (Ketone [MLSMR]) (4-fluorobenzoyl carbonyl flagged by MLSMR Ketone; RDKit PAINS=0, Brenk=0).
- **ADME implications:** High drug-likeness (`QED=0.8095`, `ALogP=2.21`, `TPSA=97.54`, `0` Ro5) and low-to-moderate HLM intrinsic clearance (`13.0 mL/min/g`), making it a clean candidate for experimental PK follow-up.

#### 3. Verified ChEMBL Bioactivities & Literature
- Liver microsomes (CHEMBL613373, Homo sapiens): CL = 13.0 mL.min-1.g-1 [assay CHEMBL1169305; doc CHEMBL1165992, PMID:20510621] — Intrinsic clearance in human liver microsomes assessed per mg of microsomal protein at 0.2 to 1 uM after 30 mins by HPLC analysis
- 11-beta-hydroxysteroid dehydrogenase 1 (CHEMBL4235, Homo sapiens): IC50 > 30000.0 nM [assay CHEMBL1169304; doc CHEMBL1165992, PMID:20510621] — Inhibition of human 11beta-HSD1 by competitive binding assay
- Source paper `CHEMBL1165992` (`PMID:20510621`, *Bioorg Med Chem* 2010) confirms low HLM turnover and inactivity on human 11beta-HSD1 (`IC50 > 30,000 nM`). No cytotoxicity, hERG, or reactive alerts.