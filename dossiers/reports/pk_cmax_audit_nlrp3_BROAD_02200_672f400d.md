<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02200 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: IDH-305 -> NLRP3 (`nlrp3_BROAD_02200`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Dosing, PK, and Brain Penetration
- **Development & Regimen**: Discontinued/halted investigational oral mutant-IDH1 inhibitor (`NVP-IDH305`; OpenFDA not found). Evaluated orally at **`75–750 mg` BID** in `41` patients with `IDH1-R132` AML/MDS (`NCT02381886`, `PMID:35353219`), dosed with light meals (`PMID:42537564`).
- **Human Plasma PK**: Rapid absorption with mean **`t1/2 = 4–10 h`**, moderate interpatient variability, and less-than-dose-proportional exposure (`PMID:35353219`). Acts as a **CYP3A4 substrate, time-dependent inhibitor, and inducer**, yielding a net accumulation ratio of `1.5–1.9×` (`PMID:42537564`). Quantitative human `Cmax`, `%F`, `fu`, and human CSF concentrations were not reported in retrieved abstracts (`PMID:29057061` demonstrated rodent brain exposure).

## 2. ChEMBL Properties, Potency, and Clinical Safety Halt
- **ChEMBL (`CHEMBL3947537`, verified by InChIKey)**: `max_phase=None` (clinical Phase 1/2), `black_box_warning=0`, `withdrawn_flag=false`, `MW 490.46`, **`ALogP 5.12`** (`1` Ro5 violation), `PSA 93.13 Å²`, `HBD 1`, `QED 0.48`.
- **Targets vs. NLRP3**: Potent allosteric **mutant IDH1 (`CHEMBL2007625`) inhibitor (`IC50 = 11.0–24.0 nM`, `pChEMBL = 7.96`)**. Zero `NLRP3` bioactivity in ChEMBL (`MARGINAL_BINDER` docking `-10.396 kcal/mol`, **`RMSD 3.373 Å`**; `PMID:41699684` notes indirect α-KG lowering on AIM2, not direct NLRP3 binding).
- **Safety Blockers (Clinical Halt & Trial Withdrawals)**:
  1. **Premature Phase 1 Termination (`NCT02381886`, `PMID:35353219`)**: Halted prematurely and **RP2D could not be declared** due to a **narrow therapeutic window**: `53.7%` drug-related AEs, **hepatotoxicity** (**blood bilirubin increased `14.6%`**, **ALT increased `12.2%`**, **AST increased `12.2%`**), plus Grade 3/4 **differentiation syndrome (`7.3%`)** and **tumor lysis syndrome (`7.3%`)**.
  2. **Phase 2 Safety Pause (`NCT02977689`)**: Withdrawn before enrollment with explicit CT.gov reason: *"Novartis paused all study start-up activities due to safety evaluation of IDH305 compound."* (`NCT02826642` and `NCT02987010` also withdrawn).

## 3. ClinicalTrials.gov & Rationale
- **Trials**: `5` trials (`3` withdrawn, `2` active_not_recruiting); `0` aging trials.
- **Conclusion**: Premature Phase 1 halt without an RP2D for hepatotoxicity/narrow therapeutic window and Phase 2 safety withdrawals definitively trigger `PK_SAFETY_BLOCK`.