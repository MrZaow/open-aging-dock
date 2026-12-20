<!-- task_key=pk_cmax_audit:ephx2_BROAD_01725 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Etrasimod -> EPHX2 (`ephx2_BROAD_01725`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `2 mg` orally once daily with or without food (`VELSIPITY`, FDA-approved 2023, OpenFDA).
- **Bioavailability (%F) & Clearance**: Absolute `%F` was not determined in OpenFDA (`82%` fecal radioactivity with `11%` unchanged parent, `5%` urine; `Tmax = 4 h`, `t1/2 = 30 h`, `Vd = 66 L`, `CL/F = 1 L/h`, steady state Day 7 with `2–3×` accumulation, OpenFDA).
- **Total & Unbound Plasma Cmax (OpenFDA, `2 mg QD` steady state)**:
  - Mean (SD) **`Cmax = 113 (27.5) ng/mL` (`247 nM` at MW `457.49`)**, `AUCtau = 2,162 ng·h/mL`.
  - Plasma protein binding is **`97.9%`** (`fu = 0.021`, OpenFDA) -> **unbound steady-state `Cmax = 5.19 nM`**.
- **BBB / CSF Penetration**: Lipophilic (`ALogP 6.93`, `1` Ro5 violation, `PSA 62.32 Å²`, `HBD 2`); S1PR modulators can cross the BBB (PMID:38676503), though quantitative human CSF PK for etrasimod was not identified.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL3358920`)**: Phase `4` (launched 2023; listed Phase 3 in input), `oral=true`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 457.49`, `ALogP 6.93`, `PSA 62.32`, `1` Ro5 violation, `QED 0.42`.
- **Known Targets vs. EPHX2**: Picomolar **S1PR1 (`CHEMBL4333`)** modulator (`EC50 = 0.04 nM`, `IC50 = 1.88 nM`, `pChEMBL = 10.40`) and **S1PR5 (`CHEMBL2274`)** modulator (`EC50 = 24.4 nM`). Zero `EPHX2` (`CHEMBL2409`) bioactivity across `203` ChEMBL records; docking `-11.226 kcal/mol` (`MARGINAL_BINDER 3.572 Å`).
- **Safety Profile**: At `2 mg QD` (`5.19 nM` unbound), etrasimod causes **`~50%` peripheral blood lymphopenia** (`0.9 × 10^9/L`, `2.6–4.7` weeks recovery), first-dose **heart rate reduction** (`-7.2 bpm` in UC; `-15.1 bpm` in healthy TQT without QTc prolongation, PMID:38441346) and AV delays, FEV1 reductions, macular edema, and cutaneous malignancy/infection risks requiring baseline CBC, ECG, LFT, fundus, and skin screening (OpenFDA; invasive fungal risk PMID:42655205; acute hemolytic anemia PMID:42495480).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `34` total trials (`8` in older/adolescent/PK cohorts, e.g., `NCT05956002`, `NCT03945188` / PMID:42848715, PMID:40184206); zero `EPHX2` trials.
- **Conclusion**: Unbound `Cmax` of only `5.19 nM` (`2 mg QD`) saturates `S1PR1` (`0.04 nM`) causing immunosuppression and bradyarrhythmia while remaining incapable of engaging `MARGINAL_BINDER EPHX2`.