<!-- task_key=pk_cmax_audit:cd38_CHEMBL4436464 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK / Cmax Audit: cd38_CHEMBL4436464 (PK_LOW_EXPOSURE)

## 1. Candidate & Clinical / Regulatory Status
- **Target**: `cd38` | **Molecule**: `CHEMBL4436464` | **Source Phase**: `Catalog`
- **InChIKey**: `FYHTYSGEGIQHSC-UHFFFAOYSA-N` | **PubChem CID**: `20882182`
- **ChEMBL Development**: `max_phase=None`, `pref_name=None`, `oral=False`, `prodrug=-1`, `black_box_warning=0`
- **Human Trials & Labels**: ClinicalTrials.gov v2 = `0` studies; OpenFDA drug labels = `0` (status `404`); EuropePMC direct molecule-ID query hits = `0`.
- **Human PK Parameters**: `Cmax`: not available (0 human studies); `AUC`: not available; `fu` (fraction unbound): not available; `%F` (oral bioavailability): not available; `t1/2`: not available.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors**: MW = `405.45` Da, ALogP = `3.4`, TPSA = `74.61` A^2, HBD = `1`, HBA = `5`, RotB = `4`, Formal Charge = `0`, Ro5 violations = `0`, QED = `0.7202`.
- **Structural Alerts**: PAINS: 0; BRENK: 0; ChEMBL_Dundee: 0; ChEMBL_MLSMR: 0; ChEMBL_Glaxo: 0.

## 3. Verified ChEMBL & PubChem Bioactivity / Literature Evidence
- **Unchecked** (None): `Inhibition < 1.0 %` [PMID:31500943] — Inhibition of Streptococcus agalactiae NSR transfected in Lactococcus lactis NZ9000 cells assessed as bacterial growth inhibition at 150 uM incubated for 5 hrs by optical densit...
  - EuropePMC `PMID:31500943` (2019): *Small-molecule inhibitors of nisin resistance protein NSR from the human pathogen Streptococcus agalactiae.*
- **Unchecked** (None): `Inhibition unquantified` [PMID:31500943] — Inhibition of Streptococcus agalactiae NSR transfected in Lactococcus lactis NZ9000 cells assessed as potentiation of nisin-induced growth inhibition by measuring reduction in n...
  - EuropePMC `PMID:31500943` (2019): *Small-molecule inhibitors of nisin resistance protein NSR from the human pathogen Streptococcus agalactiae.*
- **Unchecked** (None): `Inhibition unquantified` [PMID:31500943] — Inhibition of Streptococcus agalactiae NSR transfected in Lactococcus lactis NZ9000 cells assessed as potentiation of nisin-induced growth inhibition by measuring reduction in n...
  - EuropePMC `PMID:31500943` (2019): *Small-molecule inhibitors of nisin resistance protein NSR from the human pathogen Streptococcus agalactiae.*
- **PubChem BioAssay (`CID 20882182`)**: `12` total assay rows, `0` active.

## 4. PK / Safety Audit Verdict Rationale
- **Verdict (`PK_LOW_EXPOSURE`)**: Strictly a preclinical catalog molecule (`max_phase=null`, ClinicalTrials=0, OpenFDA=0) with zero human PK (`Cmax`, `fu`, `%F`) and zero target-validation/ADME measurements on `cd38`. No potent (<1 uM) cytotoxic, hERG, or severe reactive alert is documented in ChEMBL/RDKit, so systemic human exposure cannot be assumed.