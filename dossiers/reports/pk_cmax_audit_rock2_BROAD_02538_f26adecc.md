<!-- task_key=pk_cmax_audit:rock2_BROAD_02538 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Lixivaptan -> ROCK2 (`rock2_BROAD_02538`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral PK, and Human Plasma Exposure
- **Clinical Dosing & Regulatory Status**: Investigational Phase 3 oral vasopressin V2 receptor antagonist (**unapproved; FDA declined approval** and Phase 3 ADPKD trial `NCT04064346` was **terminated**, `OpenFDA 404`; ChEMBL `CHEMBL49429` `max_phase=3.0`). Studied at **`25–100 mg/day`** in hyponatremia (`PMID:22932122`, `PMID:22932119`), `100 mg QD` in heart failure (`NCT01055912`, `PMID:22510424`), and `25–300 mg` single doses in cirrhosis (`PMID:12395330`).
- **Human Plasma Cmax & PK**: Rapidly absorbed (`Tmax ≈ 1.0 h`, `t1/2 = 9.0–22.6 h`, PMID:12395330). In the Phase 2 ADPKD **ELiSA** trial (`NCT03487913`), Day 7 geometric mean **`Cmax` reached `276.9–339.5 ng/mL` (`584–716 nM` at MW `473.94`) at low dose and `1,422–1,442 ng/mL` (`3.00–3.04 µM`) at high dose**, alongside major metabolites (`WAY-141624` `214–652 ng/mL`, `WAY-138758`, `WAY-138451`). Exact human `%F`, `fu`, and CSF PK are unreported (`ALogP 6.05`, `PSA 54.34 Å²`).

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL49429`)**: `max_phase=3.0`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 473.94`, `ALogP 6.05`, `PSA 54.34`, `1` Ro5 violation, `QED 0.39`.
- **Targets vs. ROCK2**: Potent, wash-resistant **Vasopressin V2 receptor (`AVPR2`)** antagonist (`IC50 = 1.0–1.2 nM` human, `0.5 nM` rat, `pChEMBL = 8.92–9.30`; PMID:32360346). Zero `ROCK2` bioactivity in ChEMBL (`33` records); docking `-10.157 kcal/mol` (`md_verdict: null`).
- **Safety Blockers**: Causes **3-fold aquaretic polyuria/thirst/dehydration** (PMID:31117065, `NCT03487913`), **risk of rapid serum Na+ overcorrection and osmotic demyelination syndrome** (PMID:18436727), and **decompensated heart failure safety concerns** (`THE BALANCE` `NCT00578695`, PMID:23570283) that prevented FDA approval (though DILIsym/T-cell studies predicted lower IDILI risk than tolvaptan, PMID:31909447, PMID:36503817).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `12` total (`NCT00578695`, `NCT00876798`, `NCT00660959`, `NCT03487913`, `NCT04064346` terminated, `NCT00876876` withdrawn); `0` aging trials.
- **Conclusion**: Failed regulatory approval, potent `1 nM` V2R aquaresis/electrolyte/HF hazards, terminated development, and zero `ROCK2` evidence require `PK_SAFETY_BLOCK`.