<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL16303 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL16303 -> 15-PGDH (`15pgdh_CHEMBL16303`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Human PK Availability
- **Development Stage (`CHEMBL16303`)**: Preclinical catalog compound (`source=ChEMBL37`, `phase=Catalog`, ChEMBL `max_phase=None`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` mechanisms, `0` drug indications, `0` drug warnings).
- **ClinicalTrials.gov & OpenFDA**: `0` registered clinical trials (`ct_all=0`) and `0` FDA drug labels (OpenFDA `404` not found); EuropePMC direct queries for `CHEMBL16303` and InChIKey `SXLQOFYKBAOYAZ-UHFFFAOYSA-N` returned `0` hits.
- **Human PK Parameters**: **0 human PK data** — human plasma `Cmax`, unbound fraction (`fu`/PPB), oral bioavailability (`%F`), `t1/2`, and human CSF/BBB concentrations are completely unmeasured.

## 2. RDKit Physicochemical Profile & Structural Alerts
- **RDKit Descriptors (`SXLQOFYKBAOYAZ-UHFFFAOYSA-N`)**: `MW = 327.39`, `ALogP = 1.81`, `TPSA (PSA) = 103.79 Å²`, `HBD = 3`, `HBA = 5`, `RotB = 3`, `Ro5 violations = 0`, `QED = 0.7942`, formal charge `0` (Aryl-spaced decahydroisoquinoline-3-carboxylic acid tetrazole).
- **Structural Alerts**: `PAINS = 0`, `Brenk = 0`, `NIH = 0`.

## 3. ChEMBL Bioactivities, PubChem Assays & Safety Check
- **ChEMBL Bioactivities (`12` records, doc `CHEMBL1129921`)**: Weak-to-moderate affinity for rat **Glutamate receptor ionotropic, AMPA (`CHEMBL2093871`)** (`[3H]AMPA` binding `IC50 = 1,300 nM`, `3,200 nM`, `55,400 nM`; cortical slice functional `IC50 = 13,400–58,700 nM`) and negligible **NMDA receptor (`CHEMBL1907608`)** activity (`IC50 = 98,000 nM` to `>100,000 nM`). Zero `15-PGDH` bioactivity.
- **PubChem (`CID 44270821`)**: `45` ChEMBL-imported assay rows across `AID 31581` (`1.3 µM` and `3.2 µM` flagged Active for rat AMPA binding; `55.4 µM` Unspecified) and `AID 144976` (NMDA `98–100 µM`), with zero cytotoxicity or hERG screens.
- **Literature & PK Gaps**: `CHEMBL1129921` (*Bioorg Med Chem Lett*, 1997) has no indexed PMID in ChEMBL/EuropePMC (`hitCount=0` for `CHEMBL16303` and InChIKey `SXLQOFYKBAOYAZ-UHFFFAOYSA-N`); zero human or animal PK (`Cmax`, `%F`, `fu`, `t1/2`), and high `TPSA 103.79 Å²` (`HBD 3`) limits passive BBB/oral permeability.
- **Target Docking Context**: Docking consensus `-10.122 kcal/mol` (`max_tanimoto = 0.1765`); zero experimental `15-PGDH` bioactivity in ChEMBL.
- **Safety Assessment**: No <1 µM off-targets (`≥1.3 µM` AMPA only), no cytotoxic/hERG flags, and `0` PAINS/Brenk/NIH alerts.

## 4. Audit Rationale
- **Conclusion**: Preclinical AMPA-series catalog compound with zero human trials/PK (`Cmax`, `fu`, `%F`, `t1/2`) and high polarity (`TPSA 103.79 Å²`) -> `PK_LOW_EXPOSURE`.