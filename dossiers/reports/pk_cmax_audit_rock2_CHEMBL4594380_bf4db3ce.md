<!-- task_key=pk_cmax_audit:rock2_CHEMBL4594380 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Deudomperidone -> ROCK2 (`rock2_CHEMBL4594380`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Dosing, Human Plasma Cmax, and BBB Restriction
- **Clinical Dosing & Trials**: Deuterated dopamine D2 antagonist (`CIN-102`, `domperidone-d4`; OpenFDA `not_found_or_404`) evaluated orally at **`10–15 mg BID`** for `12 weeks` in two completed Phase 2 gastroparesis trials (`NCT06899217` N=416; `NCT05832151` N=382; two earlier Phase 2 trials `NCT04026997` and `NCT04208698` terminated due to GEBT kit recall/COVID-19).
- **Verified Human Plasma PK (`PMID:41797689`, `PMC12969247`, `N=62`)**:
  - **Therapeutic `30 mg` single oral dose** (approximating steady-state exposure): mean **`Cmax = 16.61 ± 8.52 ng/mL` (`39.0 nM` at `MW 425.92`)**, `Tmax = 1.99 ± 1.15 h`, `AUC0-24h = 86.95 ± 39.16 h·ng/mL`, **`t1/2 = 16.64 ± 2.90 h`** (text notes `≈92 ng/mL` is `≈6×` therapeutic steady-state `Cmax`, implying steady-state `Cmax ≈ 15 ng/mL ≈ 35 nM`).
  - **Supratherapeutic `100 mg` single oral dose**: mean **`Cmax = 51.64 ± 27.81 ng/mL` (`121.2 nM`)**, `Tmax = 1.95 h`, `AUC0-24h = 235.71 h·ng/mL`, `t1/2 = 17.75 ± 3.39 h`. Major metabolite `CIN-102-M3` reached `83.13` (`30 mg`) and `247.66 ng/mL` (`100 mg`), with `t1/2 2.25–3.04 h`.
  - **Missing %F, fu & BBB**: Human `%F`, `fu`/protein binding, and CSF concentrations were not reported in retrieved abstracts; domperidone is specifically developed as a **peripherally restricted** D2 antagonist with low CNS penetration (`MW 425.92`, `ALogP 3.35`, `PSA 78.82 Å²`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL4594380`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations, `QED 0.51`, **`0` bioactivity records** (`0` ROCK2 potency; docking `-10.254 kcal/mol`).
- **Cardiovascular/Tolerability Profile**: Thorough QT study (`PMID:41797689`) excluded `ΔΔQTcF > 10 ms` up to `≈92 ng/mL` (predicted `+1.10 ms` at `30 mg`, `+3.50 ms` at `100 mg`; `0` SAEs/deaths). In `NCT04026997`, `0/54` CIN-102 subjects had SAEs (`14/54` other AEs vs `2/18` placebo). Parent domperidone carries class QTc (`5%`, `PMID:36749528`) and endocrine/prolactin risks.

## 3. Audit Conclusion
- Although blunted `Cmax` improved the QT margin (`PMID:41797689`), low therapeutic total plasma exposure (`~35–39 nM` total `Cmax`, unreported `fu`/`%F`), peripheral CNS restriction, and zero verified ROCK2 potency yield `PK_LOW_EXPOSURE`.