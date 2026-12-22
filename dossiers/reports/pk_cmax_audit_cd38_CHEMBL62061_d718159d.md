<!-- task_key=pk_cmax_audit:cd38_CHEMBL62061 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK / Cmax Audit: cd38_CHEMBL62061 (PK_SAFETY_BLOCK)

## 1. Candidate & Clinical / Regulatory Status
- **Target**: `cd38` | **Molecule**: `CHEMBL62061` | **Source Phase**: `Catalog`
- **InChIKey**: `KZZQXZUVFBOUBG-UHFFFAOYSA-N` | **PubChem CID**: `14459995`
- **ChEMBL Development**: `max_phase=None`, `pref_name=None`, `oral=False`, `prodrug=-1`, `black_box_warning=0`
- **Human Trials & Labels**: ClinicalTrials.gov v2 = `0` studies; OpenFDA drug labels = `0` (status `404`); EuropePMC direct molecule-ID query hits = `0`.
- **Human PK Parameters**: `Cmax`: not available (0 human studies); `AUC`: not available; `fu` (fraction unbound): not available; `%F` (oral bioavailability): not available; `t1/2`: not available.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors**: MW = `374.83` Da, ALogP = `4.64`, TPSA = `49.41` A^2, HBD = `1`, HBA = `2`, RotB = `2`, Formal Charge = `0`, Ro5 violations = `0`, QED = `0.6639`.
- **Structural Alerts**: PAINS: 0; BRENK: beta-keto/anhydride; ChEMBL_Dundee: beta-keto/anhydride; ChEMBL_MLSMR: Dye 11; ChEMBL_Glaxo: 0.

## 3. Verified ChEMBL & PubChem Bioactivity / Literature Evidence
- **Rattus norvegicus** (Rattus norvegicus): `Inhibition = 33.0 %` [PMID:2113951] — % inhibition of rat foot edema (RFE) measured at the dose of 33 mg/kg po
  - EuropePMC `PMID:2113951` (1990): *1,2-Dihydro-1-oxopyrrolo[3,2,1-kl]phenothiazine-2-carboxamides and congeners, dual cyclooxygenase/5-lipoxygenase inhibitors with antiinflammatory activity.*
- **PubChem BioAssay (`CID 14459995`)**: `1` total assay rows, `0` active.

## 4. PK / Safety Audit Verdict Rationale
- **Verdict (`PK_SAFETY_BLOCK`)**: Although no human PK/Cmax/fu/%F data exist (`max_phase=null`, ClinicalTrials=0, OpenFDA=0), preclinical/structural evidence reveals disqualifying liability (potent sub-micromolar off-target pharmacology, in vivo pharmacological perturbation, or reactive/electrophilic/dye structural alerts in RDKit/ChEMBL) requiring structural redesign or safety counter-screening prior to systemic exposure.