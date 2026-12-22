<!-- task_key=pk_cmax_audit:cd38_CHEMBL46362 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK / Cmax Audit: cd38_CHEMBL46362 (PK_LOW_EXPOSURE)

## 1. Candidate & Clinical / Regulatory Status
- **Target**: `cd38` | **Molecule**: `CHEMBL46362` | **Source Phase**: `Catalog`
- **InChIKey**: `OEWOGUZQPCEFMV-UHFFFAOYSA-N` | **PubChem CID**: `44292283`
- **ChEMBL Development**: `max_phase=None`, `pref_name=None`, `oral=False`, `prodrug=-1`, `black_box_warning=0`
- **Human Trials & Labels**: ClinicalTrials.gov v2 = `0` studies; OpenFDA drug labels = `0` (status `404`); EuropePMC direct molecule-ID query hits = `0`.
- **Human PK Parameters**: `Cmax`: not available (0 human studies); `AUC`: not available; `fu` (fraction unbound): not available; `%F` (oral bioavailability): not available; `t1/2`: not available.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors**: MW = `347.33` Da, ALogP = `3.62`, TPSA = `89.63` A^2, HBD = `1`, HBA = `5`, RotB = `4`, Formal Charge = `0`, Ro5 violations = `0`, QED = `0.6063`.
- **Structural Alerts**: PAINS: 0; BRENK: 0; ChEMBL_Dundee: 0; ChEMBL_MLSMR: 0; ChEMBL_Glaxo: 0.

## 3. Verified ChEMBL & PubChem Bioactivity / Literature Evidence
- **Cysteinyl leukotriene receptor 1** (Cavia porcellus): `Ki = 7000.0 nM`, pChEMBL=5.16 [PMID:1851845] — Binding affinity against LTD4 receptor in guinea pig lung membranes.
  - EuropePMC `PMID:1851845` (1991): *Development of a novel series of (2-quinolinylmethoxy)phenyl-containing compounds as high-affinity leukotriene D4 receptor antagonists. 4. Addition of chromone moiety enhances leukotriene D4 receptor binding affinity.*
- **PubChem BioAssay (`CID 44292283`)**: `1` total assay rows, `1` active.

## 4. PK / Safety Audit Verdict Rationale
- **Verdict (`PK_LOW_EXPOSURE`)**: Strictly a preclinical catalog molecule (`max_phase=null`, ClinicalTrials=0, OpenFDA=0) with zero human PK (`Cmax`, `fu`, `%F`) and zero target-validation/ADME measurements on `cd38`. No potent (<1 uM) cytotoxic, hERG, or severe reactive alert is documented in ChEMBL/RDKit, so systemic human exposure cannot be assumed.