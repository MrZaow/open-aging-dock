<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL123947 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `15pgdh_CHEMBL123947` (`CHEMBL123947`)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Phase:** `Catalog`

## 1. Clinical Status & Human PK Verification (Live HTTP)
- **ChEMBL (`CHEMBL123947`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `oral = False`, `parenteral = False`, `black_box_warning = 0`, `withdrawn_flag = False`, `activities = 4` records.
- **Registry Checks:** PubChem `CID 11163843` (`4` bioassay rows); ClinicalTrials.gov v2 = `0` studies; OpenFDA drug/label = `HTTP 404` (`0` labels); EuropePMC direct ID search (`"CHEMBL123947"`) = `HTTP/err -1`.
- **Human PK Parameters:** `0` human PK trials; **`Cmax = N/A`**, **`fu = N/A`**, **`%F = N/A`**, **`t1/2 (human) = N/A`**.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors:** `MW = 347.46 Da`, `ALogP = 4.13`, `TPSA = 39.08 A^2`, `HBD = 1`, `HBA = 3`, `RotB = 5`, `FormalCharge = 0`, `Ro5 violations = 0`, `QED = 0.7541`.
- **InChIKey:** `MINOMAKPQGKDCF-UHFFFAOYSA-N` | **Consensus Docking:** `-9.781 kcal/mol`
- **Structural Alerts:** RDKit `PAINS = 0` | RDKit `BRENK = 0` | ChEMBL alerts = `0`.

## 3. Verified ChEMBL / PubChem Bioactivities & Literature
- **Staphylococcus aureus** (`CHEMBL352`, doc `CHEMBL1148360`, `PMID:15214796`): FDA 209P `MIC = 32.0 ug.mL-1` (`AID 206876`) and MRSA KMP9 `MIC = 32.0 ug.mL-1` (`AID 206878`).
- **Escherichia coli** (`CHEMBL354`, doc `CHEMBL1148360`, `PMID:15214796`): K 901 `MIC = 64.0 ug.mL-1` (`AID 69620`) and NIHJ JC-2 `MIC = 128.0 ug.mL-1` (`AID 69623`).

## 4. Audit Verdict Rationale
Assigned `PK_LOW_EXPOSURE`: strictly preclinical (`max_phase = None`, `0` trials, `0` OpenFDA labels, `0` human `Cmax`/`fu`/`%F`). RDKit shows `0` Ro5 violations (`QED 0.7541`), `0` PAINS/Brenk alerts, and `0` ChEMBL structural alerts, with only weak antibacterial MICs (`32–128 ug/mL`) and zero mammalian cytotoxicity, hERG, or potent off-target records (though the basic piperidine secondary amine and `ALogP 4.13`/`TPSA 39.08` warrant hERG/GPCR profiling).
