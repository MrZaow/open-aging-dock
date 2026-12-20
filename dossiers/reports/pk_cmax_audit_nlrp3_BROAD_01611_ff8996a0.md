<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01611 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Enasidenib -> NLRP3 (`nlrp3_BROAD_01611`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `100 mg` orally once daily (`IDHIFA`, OpenFDA).
- **Bioavailability (%F) & Accumulation**: Absolute oral bioavailability is **`~57%`** (`Tmax = 4 h`, `Vd = 55.8 L`, `CL/F = 0.70 L/h`, OpenFDA). Very slow elimination (**`t1/2 = 7.9 days`**) produces **`~10-fold` accumulation** to Day 29 steady state (OpenFDA).
- **Total & Unbound Plasma Cmax (OpenFDA, `100 mg` QD)**:
  - Single dose `Cmax = 1.4 µg/mL` (`2.96 µM`, CV `50%`); **steady-state `Cmax = 13.1 µg/mL` (`27.67 µM` at MW `473.38`, CV `45%`)** (`PMID:40643669` confirms unaffected single-dose PK across Child-Pugh A–C hepatic impairment).
  - Plasma protein binding is **`98.5%`** (`fu = 0.015`; `96.6%` for metabolite `AGI-16903`, OpenFDA) -> **unbound steady-state `Cmax = 415 nM` (`0.42 µM`)**.
- **BBB / CSF Penetration**: `ALogP 4.29`, `PSA 108.74 Å²`, `HBD 3`; glioma literature notes **modest BBB penetration** (PMID:36484830, PMID:31768950, PMID:40748516), with no quantitative human CSF concentration reported.

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL3989908`)**: Phase `4`, `oral=true`, **`black_box_warning=1`**, `withdrawn_flag=false`, first approved `2017`, `MW 473.38`, `ALogP 4.29`, `PSA 108.74`, `0` Ro5 violations, `QED 0.46`.
- **Known Targets vs. NLRP3**: Potent **Adenosine A3 receptor (`CHEMBL256`)** (`AC50 = 3.0 nM`, `IC50 = 12 nM`) and **mitochondrial IDH2 (`CHEMBL3991501`)** (`IC50 = 9.0 nM`) inhibitor (`IDH1` `677 nM`). Zero `NLRP3` (`CHEMBL1741208`/`CHEMBL3627556`) bioactivity across `149` ChEMBL records; docking `-9.996 kcal/mol` (`STABLE_BINDER 2.614 Å`).
- **Safety & DDI Blockers**:
  1. **FDA Boxed Warning (OpenFDA)**: Potentially fatal **Differentiation Syndrome** (fever, dyspnea, ARDS, pleural/pericardial effusions, multi-organ dysfunction; e.g., PMID:32547385), plus indirect hyperbilirubinemia (`UGT1A1` inhibition) and embryo-fetal toxicity.
  2. **Severe Multi-Enzyme DDIs (OpenFDA)**: Strong `CYP1A2` inhibitor (increases caffeine `AUC0-inf` by **`655%`**) and inhibits/induces `CYP2C19`, `CYP3A`, `OATP1B1`, `OATP1B3`, and `BCRP`.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `49` total trials (`6` in older/frail AML cohorts, e.g., `NCT03680677`, `NCT06672146`, `NCT04092179` / PMID:41075807); zero `NLRP3` or non-oncology aging trials.
- **Conclusion**: Although steady-state unbound `Cmax` reaches `415 nM`, the fatal Differentiation Syndrome Boxed Warning, extreme `7.9-day` half-life, and severe `CYP1A2`/`UGT1A1`/transporter DDIs enforce `PK_SAFETY_BLOCK`.