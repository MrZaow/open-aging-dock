<!-- task_key=pk_cmax_audit:cd38_CHEMBL110733 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK / Cmax Audit: cd38_CHEMBL110733 (PK_SAFETY_BLOCK)

## 1. Candidate & Clinical / Regulatory Status
- **Target**: `cd38` | **Molecule**: `CHEMBL110733` | **Source Phase**: `Catalog`
- **InChIKey**: `DNFDUBKLAGVOOT-UHFFFAOYSA-N` | **PubChem CID**: `44337934`
- **ChEMBL Development**: `max_phase=None`, `pref_name=None`, `oral=False`, `prodrug=-1`, `black_box_warning=0`
- **Human Trials & Labels**: ClinicalTrials.gov v2 = `0` studies; OpenFDA drug labels = `0` (status `404`); EuropePMC direct molecule-ID query hits = `0`.
- **Human PK Parameters**: `Cmax`: not available (0 human studies); `AUC`: not available; `fu` (fraction unbound): not available; `%F` (oral bioavailability): not available; `t1/2`: not available.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors**: MW = `333.43` Da, ALogP = `4.04`, TPSA = `29.54` A^2, HBD = `0`, HBA = `3`, RotB = `2`, Formal Charge = `0`, Ro5 violations = `0`, QED = `0.663`.
- **Structural Alerts**: PAINS: 0; BRENK: 0; ChEMBL_Dundee: 0; ChEMBL_MLSMR: Ester; ChEMBL_Glaxo: 0.

## 3. Verified ChEMBL & PubChem Bioactivity / Literature Evidence
- **Serotonin 3 (5-HT3) receptor** (Rattus norvegicus): `Inhibition = 51.0 %` [PMID:1732548] — 5-hydroxytryptamine 3 receptor antagonistic activity was measured by the inhibition of 5H+ T-induced bradycardia after iv administration of 1000 ug/kg dose in urethane-anestheti...
  - EuropePMC `PMID:1732548` (1992): *Zatosetron, a potent, selective, and long-acting 5HT3 receptor antagonist: synthesis and structure-activity relationships.*
- **PubChem BioAssay (`CID 44337934`)**: `2` total assay rows, `0` active.

## 4. PK / Safety Audit Verdict Rationale
- **Verdict (`PK_SAFETY_BLOCK`)**: Although no human PK/Cmax/fu/%F data exist (`max_phase=null`, ClinicalTrials=0, OpenFDA=0), preclinical/structural evidence reveals disqualifying liability (potent sub-micromolar off-target pharmacology, in vivo pharmacological perturbation, or reactive/electrophilic/dye structural alerts in RDKit/ChEMBL) requiring structural redesign or safety counter-screening prior to systemic exposure.