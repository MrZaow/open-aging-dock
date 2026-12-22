<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL98376 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK / Cmax Audit: hsd11b1_CHEMBL98376 (PK_SAFETY_BLOCK)

## 1. Candidate & Clinical / Regulatory Status
- **Target**: `hsd11b1` | **Molecule**: `CHEMBL98376` | **Source Phase**: `Catalog`
- **InChIKey**: `OREGBAPRUJZORO-GUZDXLFXSA-N` | **PubChem CID**: `44330744`
- **ChEMBL Development**: `max_phase=None`, `pref_name=None`, `oral=False`, `prodrug=-1`, `black_box_warning=0`
- **Human Trials & Labels**: ClinicalTrials.gov v2 = `0` studies; OpenFDA drug labels = `0` (status `404`); EuropePMC direct molecule-ID query hits = `0`.
- **Human PK Parameters**: `Cmax`: not available (0 human studies); `AUC`: not available; `fu` (fraction unbound): not available; `%F` (oral bioavailability): not available; `t1/2`: not available.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors**: MW = `270.37` Da, ALogP = `3.62`, TPSA = `34.14` A^2, HBD = `0`, HBA = `2`, RotB = `0`, Formal Charge = `0`, Ro5 violations = `0`, QED = `0.6735`.
- **Structural Alerts**: PAINS: 0; BRENK: 0; ChEMBL_Dundee: 0; ChEMBL_MLSMR: Ketone, vinyl michael acceptor1; ChEMBL_Glaxo: 0.

## 3. Verified ChEMBL & PubChem Bioactivity / Literature Evidence
- **Corticosteroid-binding globulin** (Homo sapiens): `Log 1/K = -5.0` [PMID:8411009] — Binding affinity towards human corticosteroid binding globulin.
  - EuropePMC `PMID:8411009` (1993): *QSAR's from similarity matrices. Technique validation and application in the comparison of different similarity evaluation methods.*
- **Sex hormone-binding globulin** (Homo sapiens): `Log 1/K = -8.176` [PMID:8411009] — Binding affinity towards human testosterone binding globulin.
  - EuropePMC `PMID:8411009` (1993): *QSAR's from similarity matrices. Technique validation and application in the comparison of different similarity evaluation methods.*
- **PubChem BioAssay (`CID 44330744`)**: `2` total assay rows, `0` active.

## 4. PK / Safety Audit Verdict Rationale
- **Verdict (`PK_SAFETY_BLOCK`)**: Although no human PK/Cmax/fu/%F data exist (`max_phase=null`, ClinicalTrials=0, OpenFDA=0), preclinical/structural evidence reveals disqualifying liability (potent sub-micromolar off-target pharmacology, in vivo pharmacological perturbation, or reactive/electrophilic/dye structural alerts in RDKit/ChEMBL) requiring structural redesign or safety counter-screening prior to systemic exposure.