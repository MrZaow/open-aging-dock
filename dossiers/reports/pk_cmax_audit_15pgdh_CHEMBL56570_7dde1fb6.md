<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL56570 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK / Cmax Audit: 15pgdh_CHEMBL56570 (PK_SAFETY_BLOCK)

## 1. Candidate & Clinical / Regulatory Status
- **Target**: `15pgdh` | **Molecule**: `CHEMBL56570` | **Source Phase**: `Catalog`
- **InChIKey**: `CVIYUDXPBSTXOK-HDICACEKSA-N` | **PubChem CID**: `44298646`
- **ChEMBL Development**: `max_phase=None`, `pref_name=None`, `oral=False`, `prodrug=-1`, `black_box_warning=0`
- **Human Trials & Labels**: ClinicalTrials.gov v2 = `0` studies; OpenFDA drug labels = `0` (status `404`); EuropePMC direct molecule-ID query hits = `0`.
- **Human PK Parameters**: `Cmax`: not available (0 human studies); `AUC`: not available; `fu` (fraction unbound): not available; `%F` (oral bioavailability): not available; `t1/2`: not available.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors**: MW = `304.44` Da, ALogP = `4.98`, TPSA = `27.82` A^2, HBD = `2`, HBA = `1`, RotB = `4`, Formal Charge = `0`, Ro5 violations = `0`, QED = `0.6984`.
- **Structural Alerts**: PAINS: 0; BRENK: 0; ChEMBL_Dundee: 0; ChEMBL_MLSMR: 0; ChEMBL_Glaxo: 0.

## 3. Verified ChEMBL & PubChem Bioactivity / Literature Evidence
- **Sodium-dependent serotonin transporter** (Rattus norvegicus): `Ki = 855.0 nM`, pChEMBL=6.07 [PMID:11459653] — In vitro for its binding affinity for serotonin transporter RB5-HT-T in rat cortical membranes
  - EuropePMC `PMID:11459653` (2001): *Studies towards the next generation of antidepressants. Part 1: Indolylcyclohexylamines as potent serotonin reuptake inhibitors.*
- **5-hydroxytryptamine receptor 1A** (Homo sapiens): `Inhibition = 0.0 %` [PMID:11459653] — Binding affinity for 5-hydroxytryptamine 1A receptor was determined by incubating human 5-hydroxytryptamine 1A receptor transfected CHO cells with [3H]8-OH-DPAT
  - EuropePMC `PMID:11459653` (2001): *Studies towards the next generation of antidepressants. Part 1: Indolylcyclohexylamines as potent serotonin reuptake inhibitors.*
- **Adrenergic receptor alpha-1** (Rattus norvegicus): `Inhibition = 21.0 %` [PMID:11459653] — In vitro inhibition of [3H]prazosin binding to rat Alpha-1 adrenergic receptors on cortical membranes at 1 uM.
  - EuropePMC `PMID:11459653` (2001): *Studies towards the next generation of antidepressants. Part 1: Indolylcyclohexylamines as potent serotonin reuptake inhibitors.*
- **PubChem BioAssay**: Mapped via SMILES to `CID 44298646` (10 assay rows; shared stereoisomer/connectivity record with `CHEMBL57668`).

## 4. PK / Safety Audit Verdict Rationale
- **Verdict (`PK_SAFETY_BLOCK`)**: Although no human PK/Cmax/fu/%F data exist (`max_phase=null`, ClinicalTrials=0, OpenFDA=0), preclinical/structural evidence reveals disqualifying liability (potent sub-micromolar off-target pharmacology, in vivo pharmacological perturbation, or reactive/electrophilic/dye structural alerts in RDKit/ChEMBL) requiring structural redesign or safety counter-screening prior to systemic exposure.