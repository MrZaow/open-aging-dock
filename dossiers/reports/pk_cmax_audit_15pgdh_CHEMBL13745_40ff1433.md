<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL13745 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK / Cmax Audit: 15pgdh_CHEMBL13745 (PK_LOW_EXPOSURE)

## 1. Candidate & Clinical / Regulatory Status
- **Target**: `15pgdh` | **Molecule**: `CHEMBL13745` | **Source Phase**: `Catalog`
- **InChIKey**: `RWXHLTYIYFTHSQ-UHFFFAOYSA-N` | **PubChem CID**: `10873034`
- **ChEMBL Development**: `max_phase=None`, `pref_name=None`, `oral=False`, `prodrug=-1`, `black_box_warning=0`
- **Human Trials & Labels**: ClinicalTrials.gov v2 = `0` studies; OpenFDA drug labels = `0` (status `404`); EuropePMC direct molecule-ID query hits = `0`.
- **Human PK Parameters**: `Cmax`: not available (0 human studies); `AUC`: not available; `fu` (fraction unbound): not available; `%F` (oral bioavailability): not available; `t1/2`: not available.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors**: MW = `399.28` Da, ALogP = `5.43`, TPSA = `58.2` A^2, HBD = `2`, HBA = `2`, RotB = `5`, Formal Charge = `0`, Ro5 violations = `1`, QED = `0.6014`.
- **Structural Alerts**: PAINS: 0; BRENK: 0; ChEMBL_Dundee: 0; ChEMBL_MLSMR: 0; ChEMBL_Glaxo: 0.

## 3. Verified ChEMBL & PubChem Bioactivity / Literature Evidence
- **Peptidyl-prolyl cis-trans isomerase A** (Rattus norvegicus): `Inhibition = 44.0 %` [PMID:12646018] — In vitro inhibition of the rotamase activity of cyclophilin A (CyPA) 10 M
  - EuropePMC `PMID:12646018` (2003): *Synthesis and biological evaluation of non-peptidic cyclophilin ligands.*
- **PubChem BioAssay (`CID 10873034`)**: `2` total assay rows, `0` active.

## 4. PK / Safety Audit Verdict Rationale
- **Verdict (`PK_LOW_EXPOSURE`)**: Strictly a preclinical catalog molecule (`max_phase=null`, ClinicalTrials=0, OpenFDA=0) with zero human PK (`Cmax`, `fu`, `%F`) and zero target-validation/ADME measurements on `15pgdh`. No potent (<1 uM) cytotoxic, hERG, or severe reactive alert is documented in ChEMBL/RDKit, so systemic human exposure cannot be assumed.