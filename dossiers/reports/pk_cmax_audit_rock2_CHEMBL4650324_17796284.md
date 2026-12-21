<!-- task_key=pk_cmax_audit:rock2_CHEMBL4650324 | type=pk_cmax_audit | verdict=PK_REACHABLE_CHRONIC | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Vebicorvir (ABI-H0731) -> ROCK2 (`rock2_CHEMBL4650324`)

## Verdict: `PK_REACHABLE_CHRONIC`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `300 mg` orally once daily in Phase 2 chronic HBV trials (`NCT03576066`, `NCT03577171`, `NCT03780543` ≥52-week extension, `NCT05238844`; `100–1,000 mg` single / `800 mg BID` x7d / `100–400 mg QD` x28d in Phase 1 `NCT02908191`, `PMID:31711752`; `OpenFDA` not found).
- **Bioavailability (%F) & Clearance**: Rapid oral absorption (`Tmax = 2.50–4.17 h`) and terminal **`t1/2 = 23.5–28.4 h`** supporting QD dosing (`PMID:31711752`). Preclinical `%F` ranged from `49%` (dog) to `55%` (monkey) and `84%–95%` (rodent, `PMID:32868329` / `PMC7577125`); human absolute `%F` (`NCT04637139` mass balance) and exact human `Cmax` were not published in retrieved sources.
- **Steady-State Human Exposure (`NCT03576066`, `300 mg QD`, `MW = 467.45 g/mol`)**:
  - Mean steady-state **`Ctrough = 1,330–1,390 ng/mL` (`2.85–2.97 µM` total)** at Weeks 4–24 (peak `Cmax` necessarily exceeds `2.97 µM`).
  - **Protein Binding**: `PMC7577125` reports human PPB is similar to mouse (`96.6%–97.0%`), rat (`94.8%–98.0%`), and monkey (`96.4%–97.6%`) across `3–30 µM` (`fu ≈ 0.024–0.036`), indicating **unbound `Ctrough ≈ 70–107 nM`** (with higher unbound `Cmax`).
- **BBB Penetration**: High polar surface area (**`PSA = 105.23 Å²`**, `HBD = 2`, `MW 467.45`, `ALogP 3.49`, `0` Ro5 violations, `QED 0.61`) indicates peripheral restriction with low passive CNS entry; human CSF data are absent.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL4650324`)**: Phase `2.0`, `oral=false`, `parenteral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` structural alerts.
- **Primary Target vs. ROCK2**: Direct-acting **HBV core antigen inhibitor (`EC50 = 154–307 nM` viral DNA, `CHEMBL1075091`)** with no mammalian host target. Zero `ROCK2` or `hERG` bioactivity (`8` records).
- **Safety Profile**: Well tolerated up to `300 mg QD` (`PMID:31711752`, `1` Grade 3 rash at `400 mg`). In 24-week Phase 2 (`PMID:35697332`), all TEAEs were Grade 1/2 with **0 SAEs, 0 deaths, and 0 DILI**; `NCT03576066` had `0` AE discontinuations and `0` ECG abnormalities; ≥52-week extension (`PMID:38510983`) had `0` deaths (programs terminated strategically for lack of HBV functional cure).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `10` chronic HBV trials (`NCT03576066`, `NCT03577171`, `NCT03109730`, `NCT04637139`), `0` aging trials.
- **Conclusion**: Multi-micromolar total trough exposure (`2.85–2.97 µM`), `23.5–28.4 h` half-life, and clean ≥52-week non-cytotoxic tolerability support `PK_REACHABLE_CHRONIC` for peripheral ROCK2, noting BBB restriction (`PSA 105.23 Å²`).