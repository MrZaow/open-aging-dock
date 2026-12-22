<!-- task_key=pk_cmax_audit:cd38_CHEMBL60502 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK / Cmax Audit: cd38_CHEMBL60502 (PK_LOW_EXPOSURE)

## 1. Candidate & Clinical / Regulatory Status
- **Target**: `cd38` | **Molecule**: `CHEMBL60502` | **Source Phase**: `Catalog`
- **InChIKey**: `JYBCTNZEOLJGAZ-UHFFFAOYSA-N` | **PubChem CID**: `14969533`
- **ChEMBL Development**: `max_phase=None`, `pref_name=None`, `oral=False`, `prodrug=-1`, `black_box_warning=0`
- **Human Trials & Labels**: ClinicalTrials.gov v2 = `0` studies; OpenFDA drug labels = `0` (status `404`); EuropePMC direct molecule-ID query hits = `0`.
- **Human PK Parameters**: `Cmax`: not available (0 human studies); `AUC`: not available; `fu` (fraction unbound): not available; `%F` (oral bioavailability): not available; `t1/2`: not available.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors**: MW = `352.41` Da, ALogP = `3.41`, TPSA = `40.62` A^2, HBD = `0`, HBA = `2`, RotB = `2`, Formal Charge = `0`, Ro5 violations = `0`, QED = `0.831`.
- **Structural Alerts**: PAINS: 0; BRENK: 0; ChEMBL_Dundee: 0; ChEMBL_MLSMR: 0; ChEMBL_Glaxo: 0.

## 3. Verified ChEMBL & PubChem Bioactivity / Literature Evidence
- **Vasopressin V1a receptor** (Rattus norvegicus): `IC50 = 1400.0 nM`, pChEMBL=5.85 [PMID:8393113] — Ability to displace [3H]- Arginine Vasopressin (AVP) from its specific binding sites in rat liver (V1 receptor)
  - EuropePMC `PMID:8393113` (1993): *Orally active, nonpeptide vasopressin V1 antagonists. A novel series of 1-(1-substituted 4-piperidyl)-3,4-dihdyro-2(1H)-quinolinone.*
- **Vasopressin V2 receptor** (Rattus norvegicus): `IC50 > 100000.0 nM` [PMID:8393113] — Ability to displace [3H]- Arginine Vasopressin (AVP) from its specific binding sites in rat liver (V2 receptor)
  - EuropePMC `PMID:8393113` (1993): *Orally active, nonpeptide vasopressin V1 antagonists. A novel series of 1-(1-substituted 4-piperidyl)-3,4-dihdyro-2(1H)-quinolinone.*
- **PubChem BioAssay (`CID 14969533`)**: `2` total assay rows, `1` active.

## 4. PK / Safety Audit Verdict Rationale
- **Verdict (`PK_LOW_EXPOSURE`)**: Strictly a preclinical catalog molecule (`max_phase=null`, ClinicalTrials=0, OpenFDA=0) with zero human PK (`Cmax`, `fu`, `%F`) and zero target-validation/ADME measurements on `cd38`. No potent (<1 uM) cytotoxic, hERG, or severe reactive alert is documented in ChEMBL/RDKit, so systemic human exposure cannot be assumed.