<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL112449 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK / Cmax Audit: 15pgdh_CHEMBL112449 (PK_SAFETY_BLOCK)

## 1. Candidate & Clinical / Regulatory Status
- **Target**: `15pgdh` | **Molecule**: `CHEMBL112449` | **Source Phase**: `Catalog`
- **InChIKey**: `FWRQTZPEKIUTMG-HYARGMPZSA-N` | **PubChem CID**: `11793747`
- **ChEMBL Development**: `max_phase=None`, `pref_name=None`, `oral=False`, `prodrug=-1`, `black_box_warning=0`
- **Human Trials & Labels**: ClinicalTrials.gov v2 = `0` studies; OpenFDA drug labels = `0` (status `404`); EuropePMC direct molecule-ID query hits = `0`.
- **Human PK Parameters**: `Cmax`: not available (0 human studies); `AUC`: not available; `fu` (fraction unbound): not available; `%F` (oral bioavailability): not available; `t1/2`: not available.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors**: MW = `373.5` Da, ALogP = `5.75`, TPSA = `65.78` A^2, HBD = `1`, HBA = `3`, RotB = `6`, Formal Charge = `0`, Ro5 violations = `1`, QED = `0.6553`.
- **Structural Alerts**: PAINS: 0; BRENK: conjugated_nitrile_group; ChEMBL_Dundee: conjugated nitrile group; ChEMBL_MLSMR: Dye 25; ChEMBL_Glaxo: 0.

## 3. Verified ChEMBL & PubChem Bioactivity / Literature Evidence
- **HepG2** (Homo sapiens): `Activity = 126.0 %` [PMID:8765518] — Compound was tested in vitro for up-regulation of low density lipoprotein (LDL) receptor in human hepatocytes (HepG2 cells) at a concentration 3 uM
  - EuropePMC `PMID:8765518` (1996): *New low-density lipoprotein receptor upregulators acting via a novel mechanism.*
- **Low-density lipoprotein receptor** (Homo sapiens): `EC50 = 1000.0 nM`, pChEMBL=6.00 [PMID:8765518] — Concentration at which one-half of the maximum Low density lipoprotein receptor is upregulated in HepG2 cells
  - EuropePMC `PMID:8765518` (1996): *New low-density lipoprotein receptor upregulators acting via a novel mechanism.*
- **PubChem BioAssay (`CID 11793747`)**: `2` total assay rows, `1` active.

## 4. PK / Safety Audit Verdict Rationale
- **Verdict (`PK_SAFETY_BLOCK`)**: Although no human PK/Cmax/fu/%F data exist (`max_phase=null`, ClinicalTrials=0, OpenFDA=0), preclinical/structural evidence reveals disqualifying liability (potent sub-micromolar off-target pharmacology, in vivo pharmacological perturbation, or reactive/electrophilic/dye structural alerts in RDKit/ChEMBL) requiring structural redesign or safety counter-screening prior to systemic exposure.