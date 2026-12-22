<!-- task_key=pk_cmax_audit:cd38_CHEMBL31823 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK / Cmax Audit: cd38_CHEMBL31823 (PK_SAFETY_BLOCK)

## 1. Candidate & Clinical / Regulatory Status
- **Target**: `cd38` | **Molecule**: `CHEMBL31823` | **Source Phase**: `Catalog`
- **InChIKey**: `SNEOBWULQLMUFJ-UHFFFAOYSA-N` | **PubChem CID**: `44279454`
- **ChEMBL Development**: `max_phase=None`, `pref_name=None`, `oral=False`, `prodrug=-1`, `black_box_warning=0`
- **Human Trials & Labels**: ClinicalTrials.gov v2 = `0` studies; OpenFDA drug labels = `0` (status `404`); EuropePMC direct molecule-ID query hits = `0`.
- **Human PK Parameters**: `Cmax`: not available (0 human studies); `AUC`: not available; `fu` (fraction unbound): not available; `%F` (oral bioavailability): not available; `t1/2`: not available.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors**: MW = `460.53` Da, ALogP = `3.54`, TPSA = `83.88` A^2, HBD = `1`, HBA = `4`, RotB = `5`, Formal Charge = `0`, Ro5 violations = `0`, QED = `0.6314`.
- **Structural Alerts**: PAINS: 0; BRENK: 0; ChEMBL_Dundee: 0; ChEMBL_MLSMR: 0; ChEMBL_Glaxo: 0.

## 3. Verified ChEMBL & PubChem Bioactivity / Literature Evidence
- **Oxytocin receptor** (Homo sapiens): `Ki = 398.11 nM`, pChEMBL=6.40 [PMID:11992786] — Ability to displace [3H]oxytocin from human OT receptor (hOT)
  - EuropePMC `PMID:11992786` (2002): *Identification of potent and selective oxytocin antagonists. Part 1: indole and benzofuran derivatives.*
- **PubChem BioAssay (`CID 44279454`)**: `1` total assay rows, `1` active.

## 4. PK / Safety Audit Verdict Rationale
- **Verdict (`PK_SAFETY_BLOCK`)**: Although no human PK/Cmax/fu/%F data exist (`max_phase=null`, ClinicalTrials=0, OpenFDA=0), preclinical/structural evidence reveals disqualifying liability (potent sub-micromolar off-target pharmacology, in vivo pharmacological perturbation, or reactive/electrophilic/dye structural alerts in RDKit/ChEMBL) requiring structural redesign or safety counter-screening prior to systemic exposure.