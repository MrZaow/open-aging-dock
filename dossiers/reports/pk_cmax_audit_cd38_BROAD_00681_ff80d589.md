<!-- task_key=pk_cmax_audit:cd38_BROAD_00681 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: BFH772 -> CD38 (`cd38_BROAD_00681`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Route of Administration, and Human PK
- **Clinical Route & Formulation**: Developed strictly as a **topical dermatological agent** (`BFH772 1% ointment` and `1% cream`) in rosacea (`NCT01449591`, Phase 2) and psoriasis (`NCT00987870`, Phase 1/2), with no US FDA approval (OpenFDA `404`).
- **%F, Plasma Cmax, Protein Binding, and BBB**: **Zero human oral dosing, `%F`, plasma `Cmax`, protein binding (`fu`), or CNS/CSF PK studies** exist in EuropePMC, PubMed, ChEMBL, or ClinicalTrials.gov (`PMID:39168013` is purely an in silico docking study). Topical `1%` dermal delivery targets local cutaneous vasculature with negligible expected systemic exposure; high lipophilicity (`ALogP 5.19`, `MW 439.39`, `PSA 84.34 A^2`) further disfavors aqueous oral formulation.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL4080062`)**: `max_phase=2.0`, `oral=false`, `parenteral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` drug warnings, `1` Ro5 violation (`ALogP 5.19`), `QED 0.45`.
- **Targets vs. CD38**: Ultra-potent **VEGFR2 inhibitor** (`CHEMBL279`, `IC50 = 1.3 nM`, `pChEMBL = 8.89`) with potent off-target inhibition of **RET (`IC50 = 30 nM`)**, **PDGFR-beta (`IC50 = 30 nM`)**, **c-KIT (`IC50 = 30 nM`)**, **VEGFR3 (`1,100 nM`)**, and **VEGFR1 (`1,700 nM`)**. Zero experimental `CD38` bioactivity in ChEMBL (`16` potent records); docking `-10.685 kcal/mol` (`STABLE_BINDER`, `1.226 A`).
- **Safety**: Although topical rosacea/psoriasis trials completed without public safety stops, systemic VEGFR2/PDGFR/RET/KIT blockade carries well-established class liabilities (hypertension, proteinuria, hemorrhage, impaired wound healing) that preclude systemic dose escalation for an unvalidated `CD38` target.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: Only `2` completed topical dermatology trials (`NCT01449591`, `NCT00987870`); zero oral or aging trials.
- **Conclusion**: Topical-only clinical development (`1%` cream/ointment), complete absence of human oral PK (`%F`/`Cmax`/`fu`), and `1.3 nM` VEGFR2 / `30 nM` multi-RTK potency enforce `PK_LOW_EXPOSURE`.