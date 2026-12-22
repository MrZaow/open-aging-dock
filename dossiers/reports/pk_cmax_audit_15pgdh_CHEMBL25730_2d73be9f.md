<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL25730 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL25730 -> 15-PGDH (`15pgdh_CHEMBL25730`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Human PK Availability
- **Development Stage (`CHEMBL25730`)**: Preclinical catalog compound (`source=ChEMBL37`, `phase=Catalog`, ChEMBL `max_phase=None`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` mechanisms, `0` drug indications, `0` drug warnings).
- **ClinicalTrials.gov & OpenFDA**: `0` registered clinical trials (`ct_all=0`) and `0` FDA drug labels (OpenFDA `404` not found); EuropePMC direct queries for `CHEMBL25730` and InChIKey `HADQVLLXWGMTEP-UHFFFAOYSA-N` returned `0` hits.
- **Human PK Parameters**: **0 human PK data** — human plasma `Cmax`, unbound fraction (`fu`/PPB), oral bioavailability (`%F`), `t1/2`, and human CSF/BBB concentrations are completely unmeasured.

## 2. RDKit Physicochemical Profile & Structural Alerts
- **RDKit Descriptors (`HADQVLLXWGMTEP-UHFFFAOYSA-N`)**: `MW = 357.44`, `ALogP = 3.70`, `TPSA (PSA) = 84.23 Å²`, `HBD = 2`, `HBA = 5`, `RotB = 6`, `Ro5 violations = 0`, `QED = 0.7025`, formal charge `0` (4-(Benzylamino)-N-(3,4-dimethylisoxazol-5-yl)benzenesulfonamide).
- **Structural Alerts**: `PAINS = 0`, `Brenk = 0`, `NIH = 0`.

## 3. ChEMBL Bioactivities, PubChem Assays & Safety Check
- **ChEMBL Bioactivities (`4` records, docs `CHEMBL1127313` `PMID:8308857`, `CHEMBL1128709` `PMID:7731020`)**: Weak antagonism of **Endothelin-1 receptor** (`[125I]ET-1` binding in VSM-A10 cells, mapped to rat `CHEMBL4566` and human `CHEMBL252`: `IC50 = 9,800.0 nM`, `9.8 µM`, `pChEMBL = 5.01`) and weak functional antagonism in rabbit (`CHEMBL374`) carotid artery rings (`Kb = 100,000 nM` / `100.0 µM`). Zero `15-PGDH` bioactivity.
- **PubChem (`CID 10021240`)**: `4` ChEMBL-imported ET-1 assay rows (`AID 66040`, `66057`, `68661`, `167576`); no hERG or cytotoxicity screens.
- **Literature & PK Gaps**: `PMID:8308857` (1994) and `PMID:7731020` (1995) prioritized naphthalene-sulfonamides (`BMS-182874` class) over `CHEMBL25730`; zero human PK (`Cmax`, `%F`, `fu`, `t1/2`) and `0` EuropePMC/CT.gov/OpenFDA hits (`HADQVLLXWGMTEP-UHFFFAOYSA-N`).
- **Target Docking Context**: Docking consensus `-9.782 kcal/mol` (`max_tanimoto = 0.1507`); zero experimental `15-PGDH` bioactivity in ChEMBL.
- **Safety Assessment**: No <1 µM off-targets (`9.8 µM` ET-1 binding / `100 µM` functional `Kb`), no cytotoxic/hERG flags, and `0` PAINS/Brenk/NIH alerts.

## 4. Audit Rationale
- **Conclusion**: Preclinical ET-1 SAR analog with weak `9.8–100 µM` off-target activity and zero human PK (`Cmax`, `fu`, `%F`, `t1/2`) -> `PK_LOW_EXPOSURE`.