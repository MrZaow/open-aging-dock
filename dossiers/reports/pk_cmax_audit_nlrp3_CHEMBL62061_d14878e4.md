<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL62061 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `nlrp3_CHEMBL62061` (`CHEMBL62061`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `nlrp3` | **Phase:** `Catalog`

## 1. Clinical Status & Human PK Verification (Live HTTP)
- **ChEMBL (`CHEMBL62061`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `oral = False`, `parenteral = False`, `black_box_warning = 0`, `withdrawn_flag = False`, `activities = 1` records.
- **Registry Checks:** PubChem `CID 14459995` (`1` bioassay rows); ClinicalTrials.gov v2 = `0` studies; OpenFDA drug/label = `HTTP 404` (`0` labels); EuropePMC direct ID search (`"CHEMBL62061"`) = `hitCount=0`.
- **Human PK Parameters:** `0` human PK trials; **`Cmax = N/A`**, **`fu = N/A`**, **`%F = N/A`**, **`t1/2 (human) = N/A`**.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors:** `MW = 374.83 Da`, `ALogP = 4.64`, `TPSA = 49.41 A^2`, `HBD = 1`, `HBA = 2`, `RotB = 2`, `FormalCharge = 0`, `Ro5 violations = 0`, `QED = 0.6639`.
- **InChIKey:** `KZZQXZUVFBOUBG-UHFFFAOYSA-N` | **Consensus Docking:** `-9.788 kcal/mol`
- **Structural Alerts:** RDKit `PAINS = 0` | RDKit `BRENK = beta-keto/anhydride` | ChEMBL alerts = `Dundee:beta-keto/anhydride, MLSMR:Dye 11`.

## 3. Verified ChEMBL / PubChem Bioactivities & Literature
- **Rattus norvegicus in vivo** (`CHEMBL376`, doc `CHEMBL1125134`, `PMID:2113951`): `33.0 %` inhibition of rat foot edema (RFE) at `33 mg/kg` oral dose (PubChem `AID 193937`).
- **Literature (`PMID:2113951`, 1990)**: 1,2-Dihydro-1-oxopyrrolo[3,2,1-kl]phenothiazine-2-carboxamides reported as potent dual cyclooxygenase / 5-lipoxygenase inhibitors with in vivo anti-inflammatory activity.

## 4. Audit Verdict Rationale
Assigned `PK_SAFETY_BLOCK`: triggers **RDKit Brenk `beta-keto/anhydride`**, **ChEMBL `Dundee:beta-keto/anhydride`**, and **ChEMBL `MLSMR:Dye 11`** reactive/dye structural alerts, and belongs to a dual COX/5-LOX inhibitor series with documented in vivo rat edema perturbation (`33.0%` at `33 mg/kg` p.o., `PMID:2113951`), with `0` human PK/NLRP3 data.
