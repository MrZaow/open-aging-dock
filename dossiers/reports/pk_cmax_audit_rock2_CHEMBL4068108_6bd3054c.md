<!-- task_key=pk_cmax_audit:rock2_CHEMBL4068108 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CP-461 -> ROCK2 (`rock2_CHEMBL4068108`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Food Effect, and Human Exposure
- **Clinical Dosing Regimen**: Evaluated orally twice daily at `100–800 mg/day` (`PMID:12374677`, `n=21`) and `400–1,200 mg` BID (`800–2,400 mg/day`, `RP2D = 800 mg` BID with food, `PMID:18509645`, `n=33`).
- **PK Parameters (%F, Cmax, t1/2)**:
  - `Tmax = 1–2 h`, terminal `t1/2 = 6.7 h`, undetectable at `24 h`, dose-proportional AUC from `200–800 mg/day` (`PMID:12374677`).
  - Administering with food produced an **`~2-fold` increase in `AUC(0-24)`** (`PMID:18509645`).
  - Doses `>200 mg/day` exceeded the in vitro cancer apoptosis `EC50` of **`1–2 µM` (`384–769 ng/mL` at MW `384.45`)** (`PMID:12374677`). Quantitative `%F`, exact numeric `Cmax`, `fu`, and human BBB/CSF PK were not reported (`ALogP 5.25`, `PSA 41.99 Å²`).

## 2. ChEMBL Properties, Mechanism, and Safety Blockers
- **ChEMBL (`CHEMBL4068108`)**: `max_phase=2.0`, `MW 384.45`, `ALogP 5.25`, `PSA 41.99`, `1` Ro5 violation, `QED 0.65`, `0` ChEMBL bioactivity records (zero ROCK2 data; docking `-10.695 kcal/mol`); OpenFDA `404`.
- **Mechanism**: Non-COX sulindac sulfone analog inhibiting cGMP-specific PDEs (`PDE5`/`PDE10`, `PMID:12374677`, `PMID:32562844`).
- **Clinical Safety Blockers**:
  1. **Hepatotoxicity & Hyperbilirubinemia**: Grade 3 asymptomatic AST/ALT elevation DLT at `800 mg/day` (`PMID:12374677`) and mild bilirubin elevations (`PMID:18509645`).
  2. **Severe GI/Constitutional DLTs**: At `1,000–1,200 mg` BID fed, DLTs included **Grade 3 abdominal pain (100% of `1,200 mg` BID patients)**, Grade 3 fatigue, and Grade 3 constipation (`PMID:18509645`).
  3. **Program Halt**: Dose escalation with mitoxantrone was stopped due to toxicities in a concurrent Phase 1 trial (`PMID:20445979`), and melanoma Phase 2 `NCT00060710` was terminated.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `6` Phase 1/2 trials (`NCT00036257`, `NCT00036075`, `NCT00073489`, `NCT00042055`, `NCT00036036`, terminated `NCT00060710`); `0` aging trials.
- **Conclusion**: High-dose (`1,600 mg/day`) requirement, Grade 3 hepatotoxicity/GI pain DLTs, and toxicity-halted development enforce `PK_SAFETY_BLOCK`.