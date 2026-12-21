<!-- task_key=pk_cmax_audit:rock2_CHEMBL4091762 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Cabamiquine -> ROCK2 (`rock2_CHEMBL4091762`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Human Plasma Exposure, and Long Half-Life
- **Clinical Regimen**: Investigational single-dose oral antimalarial (`M5717`, `DDD107498`, `CHEMBL4091762`, `max_phase=2.0`, OpenFDA label not found). Tested at `50–2,100 mg` SAD and `150–800 mg` infection challenge (`NCT03261401`, `PMID:34715032`), `30 mg` prophylaxis (`NCT04250363`), and `60, 330, 500, 660 mg` with pyronaridine (`NCT05689047` CAPTURE 1, `NCT05974267` CAPTURE 2, `PMID:42462745`).
- **Human Plasma Cmax & Clearance (`NCT03261401`, `PMID:34715032`)**:
  - `Tmax = 1–7 h` (`median 2.0–3.75 h`), with an ultra-long elimination **`t1/2 = 146–193 h`** at doses `≥200 mg` (`λz = 0.00653–0.00358 h⁻¹` in `NCT03261401`).
  - Measured `Cmax`: **`36.3 ng/mL` (`78.5 nM` at MW `462.57`) at `150 mg`**, **`174 ng/mL` (`376.2 nM`) at `400 mg`**, and **`269 ng/mL` (`581.5 nM` total) at `800 mg`** (`NCT03261401`). In CAPTURE 1 (`NCT05689047`), `AUC0-inf` jumped from `11,195 h·ng/mL` (`330 mg`) to `33,756 h·ng/mL` (`660 mg`). Human `%F`, `PPB`/`fu`, and CSF levels are unpublished.
- **BBB Profile**: `MW 462.57`, `ALogP 3.70`, `PSA 57.70 Å²`, `HBD 1`, `0` Ro5 violations (`QED 0.58`).

## 2. Targets and Critical Safety Halts
- **Targets vs. ROCK2**: Sub-nanomolar inhibitor of *Plasmodium falciparum* translation elongation factor 2 (**`CHEMBL364` `IC50 = 0.13 nM`**, `EC50 = 0.3 nM`, `pChEMBL = 9.52–9.89`). Zero experimental `ROCK2` bioactivity in ChEMBL; docking `-9.896 kcal/mol`.
- **Safety Halts**: In `NCT03261401` (`PMID:34715032`), **transient oral hypoesthesia (`3/6`) and blurred vision (`4/6`) at `1,800–2,100 mg` forced suspension of dosing** as an unknown risk. In Phase 2a CAPTURE 1 (`PMID:42462745`), **planned cohorts B1–B3 were terminated early due to higher-than-predicted cabamiquine exposure and DMC concerns over 2-day dosing**. Preclinical GLP daily dosing failed NOAEL due to extreme `t1/2` accumulation (`PMID:35367236`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `4` trials under `M5717` (`NCT03261401`, `NCT04250363`, `NCT05689047`, `NCT05974267`; `0` aging trials).
- **Conclusion**: Neuro-ophthalmic SAD halt, Phase 2a excess-exposure cohort termination, `146–193 h` accumulation risk, and zero ROCK2 potency force `PK_SAFETY_BLOCK`.