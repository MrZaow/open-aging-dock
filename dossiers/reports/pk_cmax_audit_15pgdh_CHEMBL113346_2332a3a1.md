<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL113346 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `15pgdh_CHEMBL113346` (`CHEMBL113346`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog`

## 1. Clinical Status & Human PK Verification (Live HTTP)
- **ChEMBL (`CHEMBL113346`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `oral = False`, `parenteral = False`, `black_box_warning = 0`, `withdrawn_flag = False`, `activities = 1` records.
- **Registry Checks:** PubChem `CID 44340725` (`1` bioassay rows); ClinicalTrials.gov v2 = `0` studies; OpenFDA drug/label = `HTTP 404` (`0` labels); EuropePMC direct ID search (`"CHEMBL113346"`) = `hitCount=0`.
- **Human PK Parameters:** `0` human PK trials; **`Cmax = N/A`**, **`fu = N/A`**, **`%F = N/A`**, **`t1/2 (human) = N/A`**.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors:** `MW = 315.35 Da`, `ALogP = 2.72`, `TPSA = 98.22 A^2`, `HBD = 2`, `HBA = 5`, `RotB = 4`, `FormalCharge = 0`, `Ro5 violations = 0`, `QED = 0.7213`.
- **InChIKey:** `HLZIBNXMFTXXQS-UHFFFAOYSA-N` | **Consensus Docking:** `-9.784 kcal/mol`
- **Structural Alerts:** RDKit `PAINS = 0` | RDKit `BRENK = aniline` | ChEMBL alerts = `Dundee:aniline, MLSMR:Hetero_hetero`.

## 3. Verified ChEMBL / PubChem Bioactivities & Literature
- **Rattus norvegicus A10 VSM cells** (`CHEMBL614513`, doc `CHEMBL1127313`, `PMID:8308857`): `IC50 > 32000.0 nM` (inhibition of [125I]ET-1 binding; PubChem `AID 9634`).
- **Literature (`PMID:8308857`, 1994)**: Sulfonamide endothelin antagonist discovery paper; zero CYP2C9, genotoxicity/reactive-metabolite, hERG, 15-PGDH, or human PK data.

## 4. Audit Verdict Rationale
Assigned `PK_SAFETY_BLOCK`: carries **RDKit Brenk `aniline`** and **ChEMBL `Dundee:aniline`** primary aromatic amine alerts (plus `MLSMR:Hetero_hetero`) on a sulfaphenazole-like sulfanilamide scaffold prone to metabolic bioactivation/reactive-metabolite toxicity and CYP2C9 inhibition, with `0` human PK or safety data.
