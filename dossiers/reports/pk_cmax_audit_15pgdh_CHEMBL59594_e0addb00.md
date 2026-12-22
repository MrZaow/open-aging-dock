<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL59594 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK / Cmax Audit: 15pgdh_CHEMBL59594 (PK_LOW_EXPOSURE)

## 1. Candidate & Clinical / Regulatory Status
- **Target**: `15pgdh` | **Molecule**: `CHEMBL59594` | **Source Phase**: `Catalog`
- **InChIKey**: `SBVDIWKLOVZYPR-UHFFFAOYSA-N` | **PubChem CID**: `44301858`
- **ChEMBL Development**: `max_phase=None`, `pref_name=None`, `oral=False`, `prodrug=-1`, `black_box_warning=0`
- **Human Trials & Labels**: ClinicalTrials.gov v2 = `0` studies; OpenFDA drug labels = `0` (status `404`); EuropePMC direct molecule-ID query hits = `0`.
- **Human PK Parameters**: `Cmax`: not available (0 human studies); `AUC`: not available; `fu` (fraction unbound): not available; `%F` (oral bioavailability): not available; `t1/2`: not available.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors**: MW = `372.47` Da, ALogP = `3.48`, TPSA = `71.92` A^2, HBD = `2`, HBA = `3`, RotB = `5`, Formal Charge = `0`, Ro5 violations = `0`, QED = `0.7202`.
- **Structural Alerts**: PAINS: 0; BRENK: 0; ChEMBL_Dundee: 0; ChEMBL_MLSMR: 0; ChEMBL_Glaxo: 0.

## 3. Verified ChEMBL & PubChem Bioactivity / Literature Evidence
- **Substance-K receptor** (Rattus norvegicus): `Ki = 1584.89 nM`, pChEMBL=5.80 [Doc:CHEMBL1127949] — Binding affinity by displacement of radiolabeled GR-100679 from Tachykinin receptor 2 from homogenized rat colon
- **PubChem BioAssay (`CID 44301858`)**: `1` total assay rows, `1` active.

## 4. PK / Safety Audit Verdict Rationale
- **Verdict (`PK_LOW_EXPOSURE`)**: Strictly a preclinical catalog molecule (`max_phase=null`, ClinicalTrials=0, OpenFDA=0) with zero human PK (`Cmax`, `fu`, `%F`) and zero target-validation/ADME measurements on `15pgdh`. No potent (<1 uM) cytotoxic, hERG, or severe reactive alert is documented in ChEMBL/RDKit, so systemic human exposure cannot be assumed.