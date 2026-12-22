<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL22918 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK / Cmax Audit: 15pgdh_CHEMBL22918 (PK_SAFETY_BLOCK)

## 1. Candidate & Clinical / Regulatory Status
- **Target**: `15pgdh` | **Molecule**: `CHEMBL22918` | **Source Phase**: `Catalog`
- **InChIKey**: `BDVFAVBKAXMDIW-RBUKOAKNSA-N` | **PubChem CID**: `44458068`
- **ChEMBL Development**: `max_phase=None`, `pref_name=None`, `oral=False`, `prodrug=-1`, `black_box_warning=0`
- **Human Trials & Labels**: ClinicalTrials.gov v2 = `0` studies; OpenFDA drug labels = `0` (status `404`); EuropePMC direct molecule-ID query hits = `0`.
- **Human PK Parameters**: `Cmax`: not available (0 human studies); `AUC`: not available; `fu` (fraction unbound): not available; `%F` (oral bioavailability): not available; `t1/2`: not available.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors**: MW = `374.4` Da, ALogP = `2.69`, TPSA = `86.71` A^2, HBD = `2`, HBA = `3`, RotB = `4`, Formal Charge = `0`, Ro5 violations = `0`, QED = `0.7351`.
- **Structural Alerts**: PAINS: 0; BRENK: 0; ChEMBL_Dundee: 0; ChEMBL_MLSMR: 0; ChEMBL_Glaxo: 0.

## 3. Verified ChEMBL & PubChem Bioactivity / Literature Evidence
- **Cholecystokinin receptor type A** (Rattus norvegicus): `IC50 = 290.0 nM`, pChEMBL=6.54 [Doc:CHEMBL1126348] — Displacement of [125I]CCK-OP radioligand from Cholecystokinin type A receptor in rat pancreatic acinar membrane binding assay
- **Gastrin/cholecystokinin type B receptor** (Homo sapiens): `IC50 > 10000.0 nM` [Doc:CHEMBL1126348] — Displacement of [125I]CCK-OP radioligand from Cholecystokinin type B receptor of guinea pig cortical membranes
- **PubChem BioAssay (`CID 44458068`)**: `2` total assay rows, `1` active.

## 4. PK / Safety Audit Verdict Rationale
- **Verdict (`PK_SAFETY_BLOCK`)**: Although no human PK/Cmax/fu/%F data exist (`max_phase=null`, ClinicalTrials=0, OpenFDA=0), preclinical/structural evidence reveals disqualifying liability (potent sub-micromolar off-target pharmacology, in vivo pharmacological perturbation, or reactive/electrophilic/dye structural alerts in RDKit/ChEMBL) requiring structural redesign or safety counter-screening prior to systemic exposure.