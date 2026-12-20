<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03264 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Paroxetine -> 15-PGDH (`15pgdh_BROAD_03264`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `10–50 mg` (up to `60 mg`) orally once daily (`10–40 mg/day` in elderly or severe renal/hepatic impairment, OpenFDA).
- **Bioavailability (%F) & Nonlinear Accumulation**: Well absorbed orally as solution, but saturable hepatic CYP2D6 first-pass metabolism limits oral bioavailability to **`30%–60%`** (`<50%`, PMID:7959522, PMID:34834284). Steady-state `Cmax` and `AUC0-24` are `~6–8×` higher than single-dose predictions due to CYP2D6 auto-saturation (OpenFDA).
- **Total & Unbound Plasma Cmax (OpenFDA, `30 mg/day` × 30 days in healthy males, `n=15`)**:
  - Steady-state mean **`Cmax = 61.7 ng/mL` (`187.3 nM` at MW `329.37`, CV `45%`)**, `Cmin = 30.7 ng/mL` (`93.2 nM`), `Tmax = 5.2 h`, `t1/2 = 21 h`.
  - Plasma protein binding is **`93%–95%`** (`fu = 0.05–0.07`, OpenFDA, PMID:7959522), yielding **unbound steady-state `Cmax = 9.4–13.1 nM`**.
- **BBB / CSF Penetration**: Crosses the BBB (`ALogP 3.33`, `PSA 39.72 Å²`, `HBD 1`); distributes widely into CNS tissues with only `1%` remaining in plasma (OpenFDA) and measurable parent paroxetine in human CSF after `30 mg/day` (PMID:7515737).

## 2. ChEMBL Properties, Target Potency, and Safety Warnings
- **ChEMBL (`CHEMBL490`)**: Phase `4`, `oral=true`, `black_box_warning=1`, `withdrawn_flag=false`, first approved `1992`, `MW 329.37`, `ALogP 3.33`, `PSA 39.72`, `0` Ro5 violations, `QED 0.93`.
- **Known Targets vs. 15-PGDH**: Ultra-potent **SERT (`CHEMBL228`)** inhibitor (`Ki = 0.04 nM`, `IC50 = 0.08 nM`, `pChEMBL = 10.40`) and **5-HT6 (`CHEMBL3371`)** ligand (`Ki = 0.6 nM`). Zero experimental bioactivity against `15-PGDH` (`CHEMBL2424504`/`CHEMBL5650`) across `1,401` ChEMBL records; docking `-9.918 kcal/mol` (`STABLE_BINDER 1.174 Å`).
- **Safety & DDI Liabilities**: FDA **Boxed Warning** for suicidal thoughts/behaviors in pediatric/young adult patients (OpenFDA); **strong CYP2D6 inhibitor** (`4.8-fold` desipramine AUC increase, PMID:14730412; contraindicated with MAOIs, pimozide, thioridazine); anticholinergic urinary retention risk in older adults (PMID:42839797).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `321` total trials (`36` in elderly/aging queries, e.g., `NCT00067444`, `NCT00178100`); zero `15-PGDH` trials.
- **Conclusion**: Unbound steady-state `Cmax` (`9.4–13.1 nM`) is `>230×` above SERT `Ki` (`0.04 nM`) yet too low to engage an unvalidated `15-PGDH` off-target without severe serotonergic, CYP2D6 DDI, and anticholinergic liabilities.