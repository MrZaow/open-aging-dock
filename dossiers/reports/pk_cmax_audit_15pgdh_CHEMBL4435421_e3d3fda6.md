<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4435421 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL4435421 -> 15-PGDH (`15pgdh_CHEMBL4435421`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Human PK Availability
- **Development Stage (`CHEMBL4435421`)**: Preclinical catalog compound (`source=ChEMBL37`, `phase=Catalog`, ChEMBL `max_phase=None`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` mechanisms, `0` drug indications, `0` drug warnings).
- **ClinicalTrials.gov & OpenFDA**: `0` registered clinical trials (`ct_all=0`) and `0` FDA drug labels (OpenFDA `404` not found); EuropePMC direct queries for `CHEMBL4435421` and InChIKey `ZEAZYZJHBHLZMU-UHFFFAOYSA-N` returned `0` hits.
- **Human PK Parameters**: **0 human PK data** — human plasma `Cmax`, unbound fraction (`fu`/PPB), oral bioavailability (`%F`), `t1/2`, and human CSF/BBB concentrations are completely unmeasured.

## 2. RDKit Physicochemical Profile & Structural Alerts
- **RDKit Descriptors (`ZEAZYZJHBHLZMU-UHFFFAOYSA-N`)**: `MW = 278.23`, `ALogP = 4.59`, `TPSA (PSA) = 38.06 Å²`, `HBD = 1`, `HBA = 3`, `RotB = 2`, `Ro5 violations = 0`, `QED = 0.7446`, formal charge `0` (N-(3-(Trifluoromethyl)phenyl)benzo[d]oxazol-2-amine).
- **Structural Alerts**: `PAINS = 0`, `Brenk = 0`, `NIH = 0`.

## 3. ChEMBL Bioactivities, PubChem Assays & Safety Check
- **ChEMBL Bioactivities (`1` record, doc `CHEMBL4428106`, `PMID:27614916`)**: Very weak inhibition of baker's yeast alpha-glucosidase (`CHEMBL612545`) with `IC50 = 120,240.0 nM` (`120.24 µM`). Zero `15-PGDH` bioactivity.
- **PubChem (`CID 4440850`)**: `5` assay records total (`1` non-inactive `AID 1630583` at `120.24 µM`; `4` inactive); no Tox21, hERG, or cytotoxicity flags.
- **Literature & PK Gaps**: `PMID:27614916` (2016) reported enzyme kinetics/docking only; zero human or animal PK (`Cmax`, `%F`, `fu`, `t1/2`) and `0` EuropePMC/CT.gov/OpenFDA hits (`ZEAZYZJHBHLZMU-UHFFFAOYSA-N`).
- **Target Docking Context**: Docking consensus `-9.95 kcal/mol` (`max_tanimoto = 0.2353`); zero experimental `15-PGDH` bioactivity in ChEMBL.
- **Safety Assessment**: No <1 µM off-targets, no cytotoxic/hERG flags, and `0` PAINS/Brenk/NIH alerts.

## 4. Audit Rationale
- **Conclusion**: Compact preclinical catalog fragment (`>120 µM` alpha-glucosidase) with zero human trials and zero human PK (`Cmax`, `fu`, `%F`, `t1/2`) -> `PK_LOW_EXPOSURE`.