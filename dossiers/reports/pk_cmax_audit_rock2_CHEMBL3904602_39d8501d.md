<!-- task_key=pk_cmax_audit:rock2_CHEMBL3904602 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Lerociclib (`G1T38` / `GB491`) -> ROCK2 (`rock2_CHEMBL3904602`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Clinical Status, and Human Plasma PK
- **Clinical Development & Regimen**: Investigational oral CDK4/6 inhibitor (`CHEMBL3904602`, `max_phase=3.0`; OpenFDA returned not found). Evaluated at **`150 mg` orally twice daily** with fulvestrant in the Phase III **LEONARDA-1** trial (`NCT05054751`, `n=275`, `PMID:39820749`/`PMC11739584`) and `200–400 mg QD` or `150–200 mg BID` in `NCT03455829` (NSCLC) and `NCT05085002` (breast cancer).
- **Human Plasma PK (`NCT03455829` & `PMC11739584`)**:
  - Single/multiple-dose (`200 / 300 / 400 mg QD` Cycle 1 Day -16, `NCT03455829`): mean **`Cmax = 27.229 / 33.375 / 43.850 ng/mL`** (**`57.4 / 70.3 / 92.4 nM` total** at MW `474.61`), `AUCinf = 319.6 / 391.0 / 715.6 h·ng/mL`, **`t1/2 = 13.83 / 16.30 / 15.59 h`** (`12.61–13.93 h` at Day -2), and very high **`Vd = 14,000–18,700 L`**. Active metabolite `G1T30` `Cmax = 3.08–4.22 ng/mL`.
  - Steady-state trough (`150 mg BID`, `PMC11739584`): pre-dose mean serum concentrations ranged `11.515–16.556 ng/mL` (`24.3–34.9 nM`) for lerociclib and `1.25–1.93 ng/mL` for `G1T30`.
- **%F, Protein Binding, and BBB Gaps**: Quantitative human oral `%F` (`NCT05860582` `[14C]GB491` completed without posted results), plasma `fu`, and human CSF/BBB PK were not reported (`MW 474.61`, `ALogP 3.50`, `PSA 91.21 Å²`, `HBD 2`).

## 2. ChEMBL Properties, Off-Target Potency, and Safety Blockers
- **ChEMBL (`CHEMBL3904602`)**: `max_phase=3.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `MW 474.61`, `ALogP 3.50`, `PSA 91.21`, `0` Ro5 violations, `QED 0.60`.
- **On/Off-Target Potency vs. ROCK2**: Zero experimental `ROCK2` bioactivity in ChEMBL (docking `-10.101 kcal/mol`). Instead, potently binds **NEK10** (`CHEMBL3108655`, **`Kd = 0.2 nM`**, `pChEMBL = 9.70`), **NUAK2** (`CHEMBL5698`, `Kd = 0.7 nM`), **CDK4/cyclin D1** (`CHEMBL1907601`/`CHEMBL331`, `IC50 = 1.0 nM`), **CDK2** (`CHEMBL301`, `IC50 = 1.51 nM`), **CDK6/cyclin D3** (`CHEMBL2508`/`CHEMBL2111448`, `IC50 = 2.0 nM`), and **CDK9/cyclin T** (`IC50 = 28 nM`, `PMC11739584`).
- **Safety Blockers (`PMC11739584`, `NCT05085002`, `NCT03455829`)**: In LEONARDA-1 (`n=137`), **`≥Grade 3` TEAEs occurred in `57.7%`** (vs `15.2%` placebo), driven by **Grade 3/4 neutropenia (`46.7%`; Grade 4 `5.1%`)** and leukopenia, requiring **dose reductions in `38.0%`** (`52/137`; `5.8%` SAEs, `2.9%` Grade 1 QTc prolongation). In `NCT05085002` (`n=100`), `8` deaths (`5` in 1L, `3` in 2L) and `6` SAEs (bacterial sepsis, pneumonitis, psychosis, anemia) were recorded (`NCT05085002`/`NCT05712941` later terminated/withdrawn due to EQRx corporate changes).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `11` registered trials across `LEROCICLIB` (`4`), `G1T38` (`3`), and `GB491` (`4`); `0` aging/longevity trials.
- **Conclusion**: `0.2–2.0 nM` NEK10/NUAK2/CDK4/6/2 cell-cycle arrest driving `46.7%` Grade 3/4 neutropenia and `38%` dose reductions at `57–92 nM` Cmax mandates `PK_SAFETY_BLOCK`.