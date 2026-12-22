<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL11988 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL11988 -> NLRP3 (`nlrp3_CHEMBL11988`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Human PK Availability
- **Development Stage (`CHEMBL11988`)**: Preclinical catalog compound (`source=ChEMBL37`, `phase=Catalog`, ChEMBL `max_phase=None`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` mechanisms, `0` drug indications, `0` drug warnings).
- **ClinicalTrials.gov & OpenFDA**: `0` registered clinical trials (`ct_all=0`) and `0` FDA drug labels (OpenFDA `404` not found); EuropePMC direct queries for `CHEMBL11988` and InChIKey `DCDFECYBRFGHIX-UHFFFAOYSA-N` returned `0` hits.
- **Human PK Parameters**: **0 human PK data** — human plasma `Cmax`, unbound fraction (`fu`/PPB), oral bioavailability (`%F`), `t1/2`, and human CSF/BBB concentrations are completely unmeasured.

## 2. RDKit Physicochemical Profile & Structural Alerts
- **RDKit Descriptors (`DCDFECYBRFGHIX-UHFFFAOYSA-N`)**: `MW = 457.55`, `ALogP = 3.23`, `TPSA (PSA) = 106.50 Å²`, `HBD = 2`, `HBA = 5`, `RotB = 4`, `Ro5 violations = 0`, `QED = 0.7332`, formal charge `0` (Chromene-pyridone acylsulfonylurea).
- **Structural Alerts**: `PAINS = 0`, `Brenk = 0`, `NIH = 0`.

## 3. ChEMBL Bioactivities, PubChem Assays & Safety Check
- **ChEMBL Bioactivities (`2` records, doc `CHEMBL1135733`, `PMID:11855989`)**: Weak binding to rat myocardial **SUR2A (`CHEMBL3244`, ABCC9)** (`pKD = 5.25`, `Kd = 5.62 µM`); SUR2B not tested. Zero `NLRP3` bioactivity.
- **PubChem (`CID 10994144`)**: `2` ChEMBL-imported records (`AID 208988`, `208990`); no hERG or cytotoxicity screens.
- **Literature & PK Gaps**: `PMID:11855989` (2002) studied `K(ATP)`-channel openers in rat aorta/trachea/myocardium without human PK (`Cmax`, `%F`, `fu`, `t1/2`); `0` EuropePMC/CT.gov/OpenFDA hits (`DCDFECYBRFGHIX-UHFFFAOYSA-N`), and `TPSA 106.50 Å²` (`HBD 2`) suggests modest passive permeability.
- **Target Docking Context**: Docking consensus `-9.845 kcal/mol` (`max_tanimoto = 0.2632`); zero experimental `NLRP3` bioactivity in ChEMBL.
- **Safety Assessment**: No <1 µM off-targets (`5.62 µM` rat SUR2A only), no cytotoxic/hERG flags, and `0` PAINS/Brenk/NIH alerts (counter-screen human SUR1/SUR2 recommended).

## 4. Audit Rationale
- **Conclusion**: Preclinical sulfonylurea chromene-pyridone with zero human trials, zero human PK (`Cmax`, `fu`, `%F`, `t1/2`), and `TPSA 106.50 Å²` -> `PK_LOW_EXPOSURE`.