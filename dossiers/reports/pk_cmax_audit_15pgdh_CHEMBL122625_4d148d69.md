<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL122625 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `15pgdh_CHEMBL122625` (`CHEMBL122625`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog`

## 1. Clinical Status & Human PK Verification (Live HTTP)
- **ChEMBL (`CHEMBL122625`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `oral = False`, `parenteral = False`, `black_box_warning = 0`, `withdrawn_flag = False`, `activities = 3` records.
- **Registry Checks:** PubChem `CID 15617862` (`3` bioassay rows); ClinicalTrials.gov v2 = `0` studies; OpenFDA drug/label = `HTTP 404` (`0` labels); EuropePMC direct ID search (`"CHEMBL122625"`) = `hitCount=0`.
- **Human PK Parameters:** `0` human PK trials; **`Cmax = N/A`**, **`fu = N/A`**, **`%F = N/A`**, **`t1/2 (human) = N/A`**.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors:** `MW = 235.29 Da`, `ALogP = 3.53`, `TPSA = 33.12 A^2`, `HBD = 1`, `HBA = 2`, `RotB = 2`, `FormalCharge = 0`, `Ro5 violations = 0`, `QED = 0.7367`.
- **InChIKey:** `VMEXOJDBHGJJSS-UHFFFAOYSA-N` | **Consensus Docking:** `-9.802 kcal/mol`
- **Structural Alerts:** RDKit `PAINS = 0` | RDKit `BRENK = 0` | ChEMBL alerts = `0`.

## 3. Verified ChEMBL / PubChem Bioactivities & Literature
- **Polyunsaturated fatty acid 5-lipoxygenase** (Rattus norvegicus RBL-1, `CHEMBL312`): **`IC50 = 140.0 nM`** (`pChEMBL = 6.85`, docs `CHEMBL1124955`/`CHEMBL3044746`, `PMID:2104936`; PubChem `AID 6790`/`1116759` Active).
- **Mus musculus in vivo** (`CHEMBL375`, doc `CHEMBL1124955`, `PMID:2104936`): `62.0 %` inhibition in mouse arachidonic-acid-induced ear edema at `100 ug/ear` (`AID 133223`).
- **Literature (`PMID:2104936`, 1990)**: 2-(Arylmethyl)-1-naphthols are potent 5-LOX inhibitors that also inhibit COX.

## 4. Audit Verdict Rationale
Assigned `PK_SAFETY_BLOCK`: confirmed sub-micromolar eicosanoid off-target pharmacology (**5-LOX `IC50 = 140.0 nM`**) and in vivo inflammatory pathway perturbation (`62.0%` ear edema inhibition) in a series with known COX cross-activity (`PMID:2104936`), combined with low TPSA (`33.12 A^2`), `0` human PK/safety data, and `0` 15-PGDH selectivity data.
