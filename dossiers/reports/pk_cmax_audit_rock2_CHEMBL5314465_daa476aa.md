<!-- task_key=pk_cmax_audit:rock2_CHEMBL5314465 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Gemlapodect -> ROCK2 (`rock2_CHEMBL5314465`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Absence of Human PK Evidence
- **Clinical Development & Trials**: Investigational oral selective **PDE10A inhibitor** (`NOE-105`, `RO554965`; OpenFDA `not_found_or_404`) evaluated in two Phase 2 CNS trials: `NCT06315751` (Tourette syndrome, `N=164`, active/not recruiting, oral capsules) and `NCT05583955` (childhood-onset fluency disorder/stuttering, `N=75`, completed with posted results; escalating oral dose up to MTD over `10` weeks).
- **PK & BBB Parameters**: Despite CNS-targeted Phase 2 trials (`PMID:39714607`), **zero human plasma `Cmax`, `AUC`, `%F`, `fu`/protein binding, `t1/2`, or CSF/PET occupancy values** were reported in retrieved EuropePMC abstracts or ClinicalTrials.gov results (`NCT05583955` posted only efficacy scales and AE counts). Physicochemically, `MW 431.46`, `ALogP 1.85`, `PSA 106.65 Å²`, `HBD 1`, `HBA 8`.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL5314465`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations, `QED 0.53`.
- **Targets vs. ROCK2**: ChEMBL records **`0` experimental bioactivity values, `0` annotated mechanisms, `0` drug warnings, and `0` ROCK2 measurements** (docking `-10.216 kcal/mol`, `md_verdict: null`).
- **Tolerability (`NCT05583955`)**: Serious AEs were `0/34` (active) vs `0/31` (placebo) with `0` deaths; non-serious AEs occurred in `23/34` (`67.6%`) active vs `13/31` (`41.9%`) placebo.

## 3. Audit Conclusion
- Because human `Cmax`, `%F`, `fu`, `t1/2`, and CSF concentrations are completely unpublished and ROCK2 potency is unverified (`0` ChEMBL records), target engagement cannot be confirmed (`PK_LOW_EXPOSURE`).