<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL106713 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — 15pgdh_CHEMBL106713 (CHEMBL106713)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: None, `oral`: False)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu (unbound fraction): N/A**, **oral bioavailability (%F): N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 44336567, 136142423 (synonyms: CHEMBL106713); EuropePMC (`"CHEMBL106713" OR "LYPZKRSGTYLWEP-UHFFFAOYSA-N"`) hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Strictly preclinical oxadiazolopyrazine (furazan) antibacterial scaffold with 0 clinical trials and 0 human PK data (`PK_LOW_EXPOSURE`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=306.28 Da, ALogP=3.18, TPSA=94.16 A^2, HBD=1, HBA=7, RotB=3, FormalCharge=0, Ro5_violations=0, QED=0.6208
- **Formula / InChIKey:** `C16H10N4O3` | `LYPZKRSGTYLWEP-UHFFFAOYSA-N`
- **RDKit Structural Alerts:** PAINS: 0 | Brenk: 0
- **ChEMBL Structural Alerts:** 0 alerts
- **ADME implications:** Ro5-compliant (`0` violations) with moderate lipophilicity (`ALogP=3.18`) and elevated polar surface area (`TPSA=94.16 A^2`, `HBA=7`, `HBD=1`), predicting low passive BBB permeability and uncertain oral absorption.

#### 3. Verified ChEMBL Bioactivities & Literature
- Haemophilus influenzae (`CHEMBL355`, Haemophilus influenzae): MIC = 8.0 ug.mL-1 [`CHEMBL694162`; `CHEMBL1136219`, PMID:12951079] — Minimum inhibitory concentration against Haemophilus influenzae
- Escherichia coli (`CHEMBL354`, Escherichia coli): MIC > 128.0 ug.mL-1 [`CHEMBL673754`; `CHEMBL1136219`, PMID:12951079] — Minimum inhibitory concentration against Escherichia coli
- Staphylococcus aureus (`CHEMBL352`, Staphylococcus aureus): MIC = 4.0 ug.mL-1 [`CHEMBL812123`; `CHEMBL1136219`, PMID:12951079] — Minimum inhibitory concentration against Staphylococcus aureus
- Streptococcus pneumoniae (`CHEMBL347`, Streptococcus pneumoniae): MIC = 64.0 ug.mL-1 [`CHEMBL810067`; `CHEMBL1136219`, PMID:12951079] — Minimum inhibitory concentration against Streptococcus pneumoniae
- Candida albicans (`CHEMBL366`, Candida albicans): MIC > 128.0 ug.mL-1 [`CHEMBL662555`; `CHEMBL1136219`, PMID:12951079] — Minimum inhibitory concentration against Candida albicans
- JIYOYE (`CHEMBL614588`, Homo sapiens): Cytotoxicity = 60.0 ug ml-1 [`CHEMBL705005`; `CHEMBL1136219`, PMID:12951079] — Cytotoxicity against human Jijoye B cell
- Haemophilus influenzae (`CHEMBL355`, Haemophilus influenzae): MIC = 26000.0 nM [`CHEMBL5236831`; `CHEMBL5236544`, PMID:33569941] — Antibacterial activity against Haemophilus influenzae assessed as reduction in bacterial growth by broth microdilution method
- Staphylococcus aureus (`CHEMBL352`, Staphylococcus aureus): MIC = 13000.0 nM [`CHEMBL5236832`; `CHEMBL5236544`, PMID:33569941] — Antibacterial activity against Staphylococcus aureus assessed as reduction in bacterial growth by broth microdilution method
- Streptococcus pneumoniae (`CHEMBL347`, Streptococcus pneumoniae): MIC = 210.0 nM [`CHEMBL5236833`; `CHEMBL5236544`, PMID:33569941] — Antibacterial activity against Streptococcus pneumoniae assessed as reduction in bacterial growth by broth microdilution method
- **Synthesis & Risk Summary:** Source papers `CHEMBL1136219` (`PMID:12951079`) and `CHEMBL5236544` (`PMID:33569941`) establish antibacterial activity down to `MIC = 210.0 nM` against *Streptococcus pneumoniae* (`S. aureus` `MIC = 4.0 ug/mL` / `13000.0 nM`, *H. influenzae* `MIC = 8.0 ug/mL` / `26000.0 nM`) alongside weak human Jijoye B-cell cytotoxicity (`60.0 ug/mL`). Chronic 15-PGDH use would pose microbiome dysbiosis and AMR selection risks unless antimicrobial activity is separated from target engagement.