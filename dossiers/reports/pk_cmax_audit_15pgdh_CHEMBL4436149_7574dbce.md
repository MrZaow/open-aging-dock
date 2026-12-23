<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4436149 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit — 15pgdh_CHEMBL4436149 (CHEMBL4436149)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: None, `oral`: False)

#### 1. Human PK & Clinical Evidence
- **Human PK parameters:** 0 human PK records; **Cmax: N/A**, **fu (unbound fraction): N/A**, **oral bioavailability (%F): N/A**, **t1/2: N/A**.
- **Registry checks:** PubChem CID 155511673 (synonyms: CHEMBL4436149); EuropePMC (`"CHEMBL4436149" OR "PCSGPFWEBNLCBY-UHFFFAOYSA-N"`) hitCount=0; ClinicalTrials.gov v2 studies=0; OpenFDA drug/label=0, drug/event=0.
- **Assessment:** Preclinical 1,3,4-oxadiazol-2-one benzamide with 0 clinical trials and 0 human PK data (`PK_LOW_EXPOSURE`).

#### 2. RDKit Physicochemical & Alert Profile
- **Properties:** MW=395.75 Da, ALogP=2.49, TPSA=100.35 A^2, HBD=1, HBA=5, RotB=6, FormalCharge=0, Ro5_violations=0, QED=0.6908
- **Formula / InChIKey:** `C17H12ClF2N3O4` | `PCSGPFWEBNLCBY-UHFFFAOYSA-N`
- **RDKit Structural Alerts:** PAINS: 0 | Brenk: 0
- **ChEMBL Structural Alerts:** 0 alerts
- **ADME implications:** Ro5-compliant (`MW=395.75`, `ALogP=2.49`, `TPSA=100.35 A^2`, `HBD=1`, `HBA=5`, `RotB=6`, `QED=0.6908`, `0` PAINS/Brenk/ChEMBL alerts). High `TPSA=100.35 A^2` limits BBB entry; chemical stability of the 1,3,4-oxadiazol-2-one heterocycle in plasma/hepatocytes should be verified.

#### 3. Verified ChEMBL Bioactivities & Literature
- Bacillus pumilus (`CHEMBL612429`, Bacillus pumilus): MIC = 32.0 ug.mL-1 [`CHEMBL4390179`; `CHEMBL4387753`, PMID:31200986] — Antibacterial activity against Bacillus pumilus CMCC63202 incubated for 24 hrs by CLSI protocol based broth microdilution method
- Bacillus subtilis (`CHEMBL359`, Bacillus subtilis): MIC = 8.0 ug.mL-1 [`CHEMBL4390178`; `CHEMBL4387753`, PMID:31200986] — Antibacterial activity against Bacillus subtilis ATCC 9372 incubated for 24 hrs by CLSI protocol based broth microdilution method
- Staphylococcus aureus (`CHEMBL352`, Staphylococcus aureus): MIC > 64.0 ug.mL-1 [`CHEMBL4390180`; `CHEMBL4387753`, PMID:31200986] — Antibacterial activity against Staphylococcus aureus ATCC 25923 incubated for 24 hrs by CLSI protocol based broth microdilution method
- Staphylococcus aureus (`CHEMBL352`, Staphylococcus aureus): MIC = 64.0 ug.mL-1 [`CHEMBL4390181`; `CHEMBL4387753`, PMID:31200986] — Antibacterial activity against methicillin-resistant Staphylococcus aureus ATCC 43300 incubated for 24 hrs by CLSI protocol based broth microdilution method
- Staphylococcus aureus (`CHEMBL352`, Staphylococcus aureus): MIC > 64.0 ug.mL-1 [`CHEMBL4390182`; `CHEMBL4387753`, PMID:31200986] — Antibacterial activity against penicillin-resistant Staphylococcus aureus clinical isolate incubated for 24 hrs by CLSI protocol based broth microdilution method
- Staphylococcus aureus (`CHEMBL352`, Staphylococcus aureus): MIC > 64.0 ug.mL-1 [`CHEMBL4390183`; `CHEMBL4387753`, PMID:31200986] — Antibacterial activity against Staphylococcus aureus clinical isolate incubated for 24 hrs by CLSI protocol based broth microdilution method
- Escherichia coli (`CHEMBL354`, Escherichia coli): MIC > 64.0 ug.mL-1 [`CHEMBL4390184`; `CHEMBL4387753`, PMID:31200986] — Antibacterial activity against Escherichia coli ATCC 25922 incubated for 24 hrs by CLSI protocol based broth microdilution method
- Pseudomonas aeruginosa (`CHEMBL348`, Pseudomonas aeruginosa): MIC > 64.0 ug.mL-1 [`CHEMBL4390185`; `CHEMBL4387753`, PMID:31200986] — Antibacterial activity against Pseudomonas aeruginosa ATCC 27853 incubated for 24 hrs by CLSI protocol based broth microdilution method
- **Synthesis & Risk Summary:** Source paper `CHEMBL4387753` (`PMID:31200986`, *Bioorg Med Chem* 2019) reports moderate-to-weak antibacterial MICs against *B. subtilis* (`8.0 ug/mL`), *B. pumilus* (`32.0 ug/mL`), and MRSA (`64.0 ug/mL`), and inactivity (`>64.0 ug/mL`) against *E. coli*, *P. aeruginosa*, and other *S. aureus* isolates, with 0 mammalian toxicity entries.