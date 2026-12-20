<!-- task_key=pk_cmax_audit:nlrp3_BROAD_00533 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: AZD3839 -> NLRP3 (`nlrp3_BROAD_00533`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Dosing, Oral PK, and BBB Profile
- **Development & Regimen**: Discontinued AstraZeneca Phase 1 oral BACE1 inhibitor (`CHEMBL2177913`; OpenFDA not found). Evaluated in `1` randomized, placebo-controlled SAD trial (`NCT01348737`, `n=72` total / `54` modeled in `PMID:27129013`, `1–300 mg` single oral doses in healthy volunteers; `hasResults=False`).
- **Human PK/PD (`PMID:27129013`)**: Displayed **non-linear 3-compartment kinetics** with a saturable binding compartment and **dose-dependent increase in oral bioavailability (`%F`)**, achieving clinical peripheral proof-of-mechanism by lowering plasma `Aβ40`/`Aβ42` (`EC50 = 46 nM` and `59 nM`, `Emax ≈ 55%`). Exact human `Cmax`, `t1/2`, `fu`, and human CSF concentrations were not printed in retrieved abstracts (preclinically brain/CSF Aβ-lowering in mouse, guinea pig, and NHP, `PMID:23048024`).

## 2. ChEMBL Properties, hERG Block, and Clinical QTc Prolongation
- **ChEMBL (`CHEMBL2177913`)**: `max_phase=1.0`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 431.42`, `ALogP 4.63`, `PSA 77.05 Å²`, `HBD 1`, `0` Ro5 violations, `QED 0.51`.
- **Targets & hERG vs. NLRP3**: Picomolar/nanomolar **BACE1 (`IC50 = 0.6–35.1 nM`, `Ki = 25.7 nM`)** and **BACE2 (`IC50 = 0.9 nM`)** inhibitor, plus confirmed **`KCNH2` (`hERG`) channel blockade (`IC50 = 4,800 nM`, `pChEMBL = 5.32`)**. Zero `NLRP3` bioactivity (`8` ChEMBL records; docking `-10.828 kcal/mol`, `RMSD 1.41 Å`).
- **Safety Blockers**: In `NCT01348737` (`PMID:27129013`), AZD3839 produced **dose-dependent clinical QTcF prolongation (mean `20 ms` at `300 mg`)**, confirming preclinical hERG, guinea-pig MAP, and dog telemetry repolarization liabilities (`PMID:24917547`). Also exhibits **time-dependent CYP3A4 inhibition** in human liver microsomes (`PMID:23073735`), and `PMID:40184913` noted rebound excitatory postsynaptic potential shifts on hippocampal washout.

## 3. ClinicalTrials.gov & Rationale
- **Trials**: `1` SAD trial (`NCT01348737`), `0` aging trials.
- **Conclusion**: Confirmed human clinical QTcF prolongation (`mean 20 ms` at `300 mg`) driven by `4,800 nM` hERG blockade, CYP3A4 TDI, and `0.6–0.9 nM` BACE1/2 inhibition impose `PK_SAFETY_BLOCK`.