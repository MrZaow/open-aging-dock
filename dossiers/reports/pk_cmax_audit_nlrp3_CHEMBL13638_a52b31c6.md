<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL13638 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — nlrp3_CHEMBL13638 (CHEMBL13638)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `nlrp3` | **Phase:** `Catalog` (ChEMBL `max_phase`: null, `oral`: false)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu: N/A**, **%F: N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 11036845; EuropePMC query ("CHEMBL13638") hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Strictly preclinical discovery compound with 0 clinical trials and 0 human PK data (`PK_LOW_EXPOSURE`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=402.46 Da, ALogP=3.68, TPSA=129.84 A^2, HBD=4, HBA=4, RotB=4, Ro5_violations=0, QED=0.6212, PAINS=0, Brenk=0
- **Formula / InChIKey:** `C22H22N6O2` | `QNTKYCSCAPMCNS-UHFFFAOYSA-N`
- **ChEMBL Structural Alerts:** 0 alerts
- **ADME implications:** High polar surface area (`TPSA=129.84 A^2`) and 4 urea NH donors (`HBD=4`) across a bis-phenylurea cyclohexane core predict low passive membrane permeability, likely poor aqueous solubility (high crystal packing of symmetrical bis-ureas), and minimal BBB/oral exposure without formulation optimization.

#### 3. Verified ChEMBL Bioactivities & Literature
- Peptidyl-prolyl cis-trans isomerase A (CHEMBL2780, Rattus norvegicus): Inhibition = 22.0 % [assay CHEMBL665736; doc CHEMBL1136731, PMID:12646018] — In vitro inhibition of the rotamase activity of cyclophilin A (CyPA) 10 M
- Source paper `CHEMBL1136731` (`PMID:12646018`, *J Med Chem* 2003) reports only 22% inhibition of rat cyclophilin A (`CHEMBL2780`). No cytotoxicity, hERG, or reactive structural alerts are present.