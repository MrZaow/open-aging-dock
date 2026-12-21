<!-- task_key=pk_cmax_audit:rock2_CHEMBL6068010 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Flezurafenib -> ROCK2 (`rock2_CHEMBL6068010`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Bioavailability (%F), and Human Exposure
- **Clinical Dosing Regimen**: PubChem (`CID:162772363`) links `flezurafenib` to **`JZP815` (`JZP-815`)**, an oral capsule pan-RAF inhibitor evaluated in `1` active, non-recruiting Phase 1 oncology trial (`NCT05557045`, `n=98`) starting at **`20 mg` BID** in patients with MAPK-altered advanced/metastatic solid tumors.
- **PK Parameters & BBB**: `NCT05557045` has `hasResults=False`, OpenFDA returns `404`, and EuropePMC returns **0 compound-specific PK, Cmax, or clinical publications** (only generic MAPK pathway reviews). Human `%F`, `Cmax`, `fu`, `t1/2`, and BBB/CSF penetration are completely unpublished.

## 2. ChEMBL Properties, Target Status, and Safety Context
- **ChEMBL (`CHEMBL6068010`)**: `max_phase=2.0`, `first_approval=None`, `MW 456.48`, `ALogP 5.01`, `PSA 89.13 Å²`, `HBA 5`, `HBD 2`, `1` Ro5 violation, `QED 0.45`.
- **Target Validation**: Zero curated mechanisms and zero experimental bioactivity records in ChEMBL (`total_acts=0`), including zero `ROCK2` validation (docking `-11.86 kcal/mol`, `md_verdict: null`); PubChem annotations identify it as a pan-RAF kinase inhibitor (`JZP815`).
- **Safety Profile**: Compound-specific human DLT/AE data have not been published; pan-RAF oncology inhibitors carry class MAPK cutaneous, GI, and pyrexia risks.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `1` trial (`NCT05557045`, Phase 1 solid tumors, `n=98`); `0` aging trials.
- **Conclusion**: Without any published human `%F`, `Cmax`, `fu`, or ROCK2 potency data—only an ongoing Phase 1 oncology dose-escalation starting at `20 mg` BID—exposure adequacy cannot be established (`PK_LOW_EXPOSURE`).