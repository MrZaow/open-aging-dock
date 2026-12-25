<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318217 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `15pgdh_CHEMBL3318217` (`CHEMBL3318217`)

**Verdict:** `PK_LOW_EXPOSURE` | **Target:** `15pgdh` | **Phase:** `Catalog`

## 1. Clinical Status & Human PK Verification (Live HTTP)
- **ChEMBL (`CHEMBL3318217`):** `max_phase = None`, `pref_name = None`, `molecule_type = Small molecule`, `oral = False`, `parenteral = False`, `black_box_warning = 0`, `withdrawn_flag = False`, `activities = 6` records.
- **Registry Checks:** PubChem `CID 5398976` (`6` bioassay rows); ClinicalTrials.gov v2 = `0` studies; OpenFDA drug/label = `HTTP 404` (`0` labels); EuropePMC direct ID search (`"CHEMBL3318217"`) = `hitCount=0`.
- **Human PK Parameters:** `0` human PK trials; **`Cmax = N/A`**, **`fu = N/A`**, **`%F = N/A`**, **`t1/2 (human) = N/A`**.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors:** `MW = 309.32 Da`, `ALogP = 2.47`, `TPSA = 79.54 A^2`, `HBD = 2`, `HBA = 4`, `RotB = 4`, `FormalCharge = 0`, `Ro5 violations = 0`, `QED = 0.7256`.
- **InChIKey:** `SRJOXGVVMKIZMF-UHFFFAOYSA-N` | **Consensus Docking:** `-9.803 kcal/mol`
- **Structural Alerts:** RDKit `PAINS = 0` | RDKit `BRENK = cumarine` | ChEMBL alerts = `Dundee:cumarine`.

## 3. Verified ChEMBL / PubChem Bioactivities & Literature
- **Non-target antioxidant assays (`CHEMBL2362975`, doc `CHEMBL3352361`, `PMID:25011038`)**: Protection against Cu2+/GSH-induced DNA oxidation at `150 uM`; OH-induced DNA oxidation `Activity = 75.3 %` at `150 uM`; ABTS+ scavenging rate `3.6 microM/s` and `K = 2.77 /nM/s` at `20 uM` (PubChem `AID 1182959`–`1182962`).
- **Human PANC-1 cells (`CHEMBL614139`, doc `CHEMBL4340559`, `PMID:31097375`)**: Nutrient-rich cytotoxicity unquantified (`AID 1544920`); nutrient-deprived anti-austerity `PC50 > 100.0 uM` (`AID 1544911`).

## 4. Audit Verdict Rationale
Assigned `PK_LOW_EXPOSURE`: strictly preclinical (`max_phase = None`, `0` trials, `0` FDA labels, `0` human `Cmax`/`fu`/`%F`). RDKit shows `0` Ro5 violations (`QED 0.7256`, `PAINS 0`), with only the scaffold `cumarine` alert (`BRENK`/`Dundee:cumarine`), non-potent high-uM radical-scavenging/PANC-1 (`>100 uM`) readouts, and zero potent mammalian cytotoxicity, sub-uM off-targets, or hERG alerts (redox phenol requires non-NADH 15-PGDH validation).
