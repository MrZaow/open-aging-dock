<!-- task_key=pk_cmax_audit:rock2_CHEMBL4802163 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Nezulcitinib -> ROCK2 (`rock2_CHEMBL4802163`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Inhaled Route, Dosing, and Sub-Therapeutic Systemic PK
- **Clinical Route & Regimen (`CTGov`, `PMID:34318597`, `37460276`)**: **Nebulized inhaled solution** (`1, 3, or 10 mg QD` for up to `7` days; `3 mg QD` in Phase 2 Part 2 `n=205`, `NCT04402866`; `NCT04350736` Phase 1 SAD/MAD `n=54`; `NCT05091723` `n=14`). **OpenFDA returned 404**.
- **Systemic Exposure (`PMID:34318597`, `37460276`)**: Explicitly engineered for **high lung exposure while minimizing systemic plasma exposure** to avoid systemic pan-JAK toxicity. In healthy SAD/MAD cohorts (`1–10 mg`, `PMID:34318597`), plasma `AUC` and **`Cmax` were low**, dose-proportional without clinically meaningful accumulation, and **"maximal plasma exposures were below levels expected to result in systemic target engagement"** (corroborated by zero reduction in circulating NK-cell counts). Exact numeric `Cmax`, `%F`, `t1/2`, and `PPB` were not printed in the retrieved abstracts.
- **BBB Penetration**: `MW 527.67`, `ALogP 3.80`, `PSA 104.38 Å²`, `HBD 3` (`1` Ro5 violation) and intentionally minimal systemic absorption preclude meaningful CNS/BBB exposure.

## 2. ChEMBL Properties, Potency, and Safety
- **ChEMBL (`CHEMBL4802163`)**: `max_phase = 2.0`, `black_box_warning = 0`, `withdrawn_flag = false`, `QED = 0.35`. Picomolar **pan-JAK inhibitor (`CHEMBL2971` JAK2 `Ki = 0.032 nM`, `pChEMBL = 10.49`; JAK1/JAK3 `Ki = 0.063 nM`; TYK2 `Ki = 0.794 nM`, `IC50 = 2.51 nM`)** (`16` records). Zero `ROCK2` bioactivity and zero `hERG` data; docking `-10.403 kcal/mol`.
- **Clinical Tolerability (`PMID:37460276`, `NCT04402866`)**: Over `7`-day nebulized dosing (`n=103` `3 mg` vs `n=102` placebo), nezulcitinib was well tolerated (Part 1 SAEs `1/6` at `1 mg`, `1/7` at `3 mg`, `0/6` at `10 mg` vs `3/6` placebo; `1` death at `1 mg` vs `2` placebo), but failed primary/secondary COVID-19 efficacy endpoints (`RFF days 21.0 vs 21.0, p=0.6137`).

## 3. Audit Conclusion
- Nebulized lung-restricted delivery yielding systemic `Cmax` explicitly below target engagement (`PMID:34318597`), plus `0.032 nM` pan-JAK potency and `0` ROCK2 activity, confirms `PK_LOW_EXPOSURE`.