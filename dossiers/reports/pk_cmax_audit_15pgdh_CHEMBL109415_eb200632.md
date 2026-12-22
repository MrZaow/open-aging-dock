<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL109415 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK / Cmax Audit: 15pgdh_CHEMBL109415 (PK_SAFETY_BLOCK)

## 1. Candidate & Clinical / Regulatory Status
- **Target**: `15pgdh` | **Molecule**: `CHEMBL109415` | **Source Phase**: `Catalog`
- **InChIKey**: `OCTMFMVEZULIGY-PKHIMPSTSA-N` | **PubChem CID**: `463176`
- **ChEMBL Development**: `max_phase=None`, `pref_name=None`, `oral=False`, `prodrug=-1`, `black_box_warning=0`
- **Human Trials & Labels**: ClinicalTrials.gov v2 = `0` studies; OpenFDA drug labels = `0` (status `404`); EuropePMC direct molecule-ID query hits = `0`.
- **Human PK Parameters**: `Cmax`: not available (0 human studies); `AUC`: not available; `fu` (fraction unbound): not available; `%F` (oral bioavailability): not available; `t1/2`: not available.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors**: MW = `283.37` Da, ALogP = `3.72`, TPSA = `46.17` A^2, HBD = `1`, HBA = `2`, RotB = `2`, Formal Charge = `0`, Ro5 violations = `0`, QED = `0.8408`.
- **Structural Alerts**: PAINS: 0; BRENK: beta-keto/anhydride; ChEMBL_Dundee: beta-keto/anhydride; ChEMBL_MLSMR: Ketone; ChEMBL_Glaxo: 0.

## 3. Verified ChEMBL & PubChem Bioactivity / Literature Evidence
- **SW480** (Homo sapiens): `IC50 unquantified` [PMID:7650672] — The compound was tested for inhibition of HIV-1 replication in SW480 cells using HIV tat assay; Not active at 100 mM
  - EuropePMC `PMID:7650672` (1995): *Keto/enol epoxy steroids as HIV-1 Tat inhibitors: structure-activity relationships and pharmacophore localization.*
- **PubChem BioAssay (`CID 463176`)**: `2` total assay rows, `0` active.

## 4. PK / Safety Audit Verdict Rationale
- **Verdict (`PK_SAFETY_BLOCK`)**: Although no human PK/Cmax/fu/%F data exist (`max_phase=null`, ClinicalTrials=0, OpenFDA=0), preclinical/structural evidence reveals disqualifying liability (potent sub-micromolar off-target pharmacology, in vivo pharmacological perturbation, or reactive/electrophilic/dye structural alerts in RDKit/ChEMBL) requiring structural redesign or safety counter-screening prior to systemic exposure.