<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02457 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Larotrectinib -> NLRP3 (`nlrp3_BROAD_02457`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `100 mg` orally twice daily (`VITRAKVI` capsules or oral solution) continuously in adults/pediatrics with `BSA ≥ 1.0 m²` (`100 mg/m²` BID if `<1.0 m²`; OpenFDA, `PMID:29466156`, `PMID:32105622`).
- **Bioavailability (%F) & Clearance (OpenFDA)**: Mean absolute oral **`%F = 34%`** (range `32%–37%`; oral solution `Cmax` `36%` higher; high-fat meal lowers `Cmax` `35%` with unchanged AUC). `Tmax ≈ 1 h`, steady state reached within `3 days`, `Vss = 48 L` (`CV 38%`), `CL/F = 98 L/h` (`CV 44%`), **`t1/2 = 2.9 h`**; metabolized primarily by CYP3A4 (strong CYP3A inhibitor itraconazole raises `AUC` `4.3-fold` and `Cmax` `2.8-fold`).
- **Total & Unbound Plasma Cmax (OpenFDA)**: At `100 mg BID`, mean (`%CV`) steady-state **`Cmax = 788 ng/mL` (`1,839 nM` at MW `428.44`)** and `AUC0-24 = 4,351 ng·h/mL` (`CV 81–97%`). Plasma protein binding is **`70%`** (**`fu = 0.30`**), yielding a high **unbound steady-state `Cmax = 552 nM`**.
- **BBB / CNS Penetration**: **Clinically CNS-active** (`ALogP 2.95`, `PSA 86.00 Å²`). Pooled Phase I/II trials (`NCT02637687`, `NCT02576431`; `n=33`, `PMID:34850167`) demonstrated `30%` ORR and `73%` 24-week disease control rate in TRK-fusion primary CNS tumors (also `PMID:42454511`, `PMID:42830620`, `PMID:42701716`), though CNS EFS lagged extra-CNS tumors in `PMID:42372634`.

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL3889654`)**: Phase `4`, `oral=true`, `black_box_warning=0`, `withdrawn_flag=false`, first approved `2018`, `MW 428.44`, `ALogP 2.95`, `PSA 86.00`, `0` Ro5 violations, `QED 0.67`.
- **On-Target TRK Potency vs. NLRP3**: Inhibits **TRKC** (`IC50 = 0.2 nM`, `pChEMBL = 9.70`), **TRKA** (`IC50 = 0.4 nM`), and **TRKB** (`IC50 = 0.98 nM`) (`5–11 nM` in OpenFDA; `TNK2 IC50 = 576 nM`). Zero experimental `NLRP3` bioactivity in ChEMBL (`321` records) or EuropePMC; docking `-9.342 kcal/mol` (`STABLE_BINDER`, `RMSD 2.69 Å`).
- **Safety Blockers**: Although `552 nM` unbound `Cmax` is high, it saturates physiological neurotrophin receptors `TRKA/B/C` by **`>500-fold`**, causing **OpenFDA Warnings & Precautions** for **CNS neurotoxicity** (cognitive impairment, mood disorders, dizziness, sleep disturbances—advising patients not to drive), **skeletal fractures**, **hepatotoxicity** (transaminase elevations), and **embryo-fetal toxicity**.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `28` total trials (`5` in aging queries, e.g., `NCT04945330`, `NCT04814667`, `NCT07908147`), all oncology/NTRK-fusion; zero NLRP3 endpoints.
- **Conclusion**: Chronic systemic `0.2–1.0 nM` TrkA/B/C neurotrophin blockade at `552 nM` free drug produces CNS cognitive/mood neurotoxicity, skeletal fractures, and hepatotoxicity (`PK_SAFETY_BLOCK`).