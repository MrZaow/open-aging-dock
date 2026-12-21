<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03345 | type=pk_cmax_audit | verdict=PK_REACHABLE_CHRONIC | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: PF-04937319 -> 15-PGDH (`15pgdh_BROAD_03345`)

## Verdict: `PK_REACHABLE_CHRONIC`

## 1. Dosing, Oral Exposure, and Human Plasma PK
- **Clinical Dosing Regimen**: Orally administered at `10–640 mg` single dose (`NCT01044537`), `10–300 mg QD` x14 days (`NCT01272804`), `10–100 mg QD` x12 weeks in Phase 2 T2DM (`NCT01517373`, `NCT01475461`, `PMID:25885172`), and `300 mg QD` or `150+100 mg` split-dose (`NCT01933672`, `PMID:27870481`). OpenFDA label: not found.
- **Human Plasma Cmax & Clearance (`NCT01044537`, `NCT01272804`, `NCT01933672`)**:
  - Single oral doses (`10, 30, 100, 300, 480, 640 mg`, `NCT01044537`): `Cmax = 72.29, 124.9, 339.8, 756.6, 769.9, 1,050 ng/mL` (`167 nM` to `2.43 µM` at MW `432.44`); `t1/2 = 5.20–12.79 h` (`8.63 h` at 100 mg); `CL/F = 344.8–690.3 mL/min`; `Vz/F = 154.0–399.3 L`.
  - 14-day MAD (`10, 30, 50, 100, 300 mg QD`, `NCT01272804`): Day 14 **`Cmax,ss = 51.09, 79.30, 171.3, 251.5, 555.9 ng/mL`** (**`396 nM` at 50 mg, `582 nM` at 100 mg, `1.29 µM` at 300 mg QD**); `Cmin,ss = 22.73, 41.68, 129.8 ng/mL`; `Tmax = 3.0 h`; `t1/2 = 6.35–8.48 h`; `Rac = 1.07–1.30`. In `NCT01933672`, Day 14 `Cmax = 776.6–980.5 ng/mL` (**`1.80–2.27 µM`**).
- **%F, PPB & Metabolism**: Human `%F` and human `fu` were not reported; ChEMBL (`CHEMBL2165615`) reports **rat `fu = 0.24` (`76%` bound)**, `RRCK Papp = 20.1 ucm/s`, `HLM CL < 8.0 mL/min/kg`, and solubility `463 µM` (inferred ~`140–309 nM` unbound at `100–300 mg QD` if human `fu` mirrors rat). CYP3A/2C N-demethylation forms metabolite `M1` (`~65%` steady-state exposure, `PMID:25142735`, `PMID:27389028`).
- **BBB Penetration**: Low CNS permeability expected (`PSA 123.34 Å²`); peripheral 15-PGDH tissues remain accessible.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL2165615`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 432.44`, `ALogP 3.38`, `Ro5=0`, `QED 0.51`, **`hERG = 0.0%` inhibition**.
- **Targets vs. 15-PGDH**: Partial **glucokinase (`CHEMBL3820`) activator (`EC50 = 174–190 nM`, `Kd = 189.2 nM`; `M1 EC50 = 4.69 µM`)**. Zero `15-PGDH` bioactivity in ChEMBL; docking `-9.88 kcal/mol` (`STABLE_BINDER`, `RMSD 1.231 Å`).
- **Safety Notes**: Well tolerated for 12 weeks in `639` T2DM patients up to `100 mg QD` (`PMID:25885172`; `NCT01517373` hypoglycemia `3.3–6.6%` vs `4.9%` placebo and `34.4%` glimepiride; 0 SAEs in `NCT01044537`/`NCT01272804`). Severe prolonged hypoglycemia in animals caused arteriopathy/neuronal necrosis (`PMID:24771080`), requiring glycemic monitoring.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `9` completed trials (`NCT01475461` n=345, `NCT01517373` n=304, `NCT01272804`, `NCT01044537`, `NCT01933672`, `NCT02206607`).
- **Conclusion**: Linear `0.58–2.27 µM` total (`~140–309 nM` inferred unbound) chronic QD oral exposure, `t1/2 6.3–8.6 h`, `hERG=0%`, and clean Phase 2 tolerability support `PK_REACHABLE_CHRONIC` (conditional on 15-PGDH assay confirmation and glycemic monitoring).