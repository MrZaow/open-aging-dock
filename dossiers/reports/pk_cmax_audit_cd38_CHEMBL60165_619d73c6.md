<!-- task_key=pk_cmax_audit:cd38_CHEMBL60165 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK / Cmax Audit: cd38_CHEMBL60165 (PK_SAFETY_BLOCK)

## 1. Candidate & Clinical / Regulatory Status
- **Target**: `cd38` | **Molecule**: `CHEMBL60165` | **Source Phase**: `Catalog`
- **InChIKey**: `PNMIMCVHZJJGBT-UHFFFAOYSA-N` | **PubChem CID**: `44304131`
- **ChEMBL Development**: `max_phase=None`, `pref_name=None`, `oral=False`, `prodrug=-1`, `black_box_warning=0`
- **Human Trials & Labels**: ClinicalTrials.gov v2 = `0` studies; OpenFDA drug labels = `0` (status `404`); EuropePMC direct molecule-ID query hits = `0`.
- **Human PK Parameters**: `Cmax`: not available (0 human studies); `AUC`: not available; `fu` (fraction unbound): not available; `%F` (oral bioavailability): not available; `t1/2`: not available.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors**: MW = `330.35` Da, ALogP = `2.26`, TPSA = `74.13` A^2, HBD = `1`, HBA = `4`, RotB = `1`, Formal Charge = `0`, Ro5 violations = `0`, QED = `0.8146`.
- **Structural Alerts**: PAINS: 0; BRENK: beta-keto/anhydride; ChEMBL_Dundee: beta-keto/anhydride; ChEMBL_MLSMR: Dye 11; ChEMBL_Glaxo: 0.

## 3. Verified ChEMBL & PubChem Bioactivity / Literature Evidence
- **Cyclooxygenase** (Rattus norvegicus): `IC50 = 6200.0 nM`, pChEMBL=5.21 [PMID:2113951] — In vitro inhibition of Prostaglandin G/H synthase pathway in rat basophilic leukemia (RBL-1) cells
  - EuropePMC `PMID:2113951` (1990): *1,2-Dihydro-1-oxopyrrolo[3,2,1-kl]phenothiazine-2-carboxamides and congeners, dual cyclooxygenase/5-lipoxygenase inhibitors with antiinflammatory activity.*
- **Polyunsaturated fatty acid 5-lipoxygenase** (Rattus norvegicus): `IC50 = 20000.0 nM`, pChEMBL=4.70 [PMID:2113951] — In vitro inhibition of 5-lipoxygenase pathway in rat basophilic leukemia (RBL-1) cells
  - EuropePMC `PMID:2113951` (1990): *1,2-Dihydro-1-oxopyrrolo[3,2,1-kl]phenothiazine-2-carboxamides and congeners, dual cyclooxygenase/5-lipoxygenase inhibitors with antiinflammatory activity.*
- **PubChem BioAssay (`CID 44304131`)**: `3` total assay rows, `2` active.

## 4. PK / Safety Audit Verdict Rationale
- **Verdict (`PK_SAFETY_BLOCK`)**: Although no human PK/Cmax/fu/%F data exist (`max_phase=null`, ClinicalTrials=0, OpenFDA=0), preclinical/structural evidence reveals disqualifying liability (potent sub-micromolar off-target pharmacology, in vivo pharmacological perturbation, or reactive/electrophilic/dye structural alerts in RDKit/ChEMBL) requiring structural redesign or safety counter-screening prior to systemic exposure.