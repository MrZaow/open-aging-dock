<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL100212 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `15pgdh_CHEMBL100212` (`CHEMBL100212`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog`

## 1. Clinical Status & Human PK Verification (Live HTTP)
- **ChEMBL (`CHEMBL100212`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `oral = False`, `parenteral = False`, `black_box_warning = 0`, `withdrawn_flag = False`, `activities = 2` records.
- **Registry Checks:** PubChem `CID 10662593` (`2` bioassay rows); ClinicalTrials.gov v2 = `0` studies; OpenFDA drug/label = `HTTP 404` (`0` labels); EuropePMC direct ID search (`"CHEMBL100212"`) = `hitCount=0`.
- **Human PK Parameters:** `0` human PK trials; **`Cmax = N/A`**, **`fu = N/A`**, **`%F = N/A`**, **`t1/2 (human) = N/A`**.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors:** `MW = 308.38 Da`, `ALogP = 2.78`, `TPSA = 49.41 A^2`, `HBD = 1`, `HBA = 2`, `RotB = 5`, `FormalCharge = 0`, `Ro5 violations = 0`, `QED = 0.8635`.
- **InChIKey:** `NVQYETKLHIBPLH-KRWDZBQOSA-N` | **Consensus Docking:** `-9.809 kcal/mol`
- **Structural Alerts:** RDKit `PAINS = 0` | RDKit `BRENK = 0` | ChEMBL alerts = `Glaxo:I16 Betalactams, BMS:betalactam, MLSMR:b-lactam`.

## 3. Verified ChEMBL / PubChem Bioactivities & Literature
- **Human rhinovirus A protease** (`CHEMBL2857`): `IC50 = 24000.0 nM` (`pChEMBL = 4.62`, doc `CHEMBL1131042`, `PMID:9667976`; assay description cites inhibitory activity against human cytomegalovirus [HCMV] protease; PubChem `AID 161707`).
- **ADMET** (`CHEMBL612558`): `T1/2 = 36.0 hr` (blood plasma stability in vitro, doc `CHEMBL1131042`, `PMID:9667976`; PubChem `AID 8167`).
- **Literature (`PMID:9667976`, 1998)**: Monobactam beta-lactam HCMV protease inhibitors; authors explicitly noted *a lack of selectivity against other serine proteases*.

## 4. Audit Verdict Rationale
Assigned `PK_SAFETY_BLOCK`: although `max_phase = None` with `0` human trials, `0` OpenFDA labels, and `0` human `Cmax`/`fu`/`%F` data, the molecule contains an electrophilic beta-lactam acylating warhead flagged by three ChEMBL structural alerts (`Glaxo:I16 Betalactams`, `BMS:betalactam`, `MLSMR:b-lactam`) and documented serine-protease non-selectivity (`PMID:9667976`), alongside zero `15-PGDH` or `hERG` data.
