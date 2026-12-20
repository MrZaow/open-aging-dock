<!-- task_key=pk_cmax_audit:ephx2_BROAD_00167 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Acalabrutinib -> EPHX2 (`ephx2_BROAD_00167`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `100 mg` orally every 12 hours (`CALQUENCE`, OpenFDA).
- **Bioavailability (%F) & Clearance**: Geometric mean absolute oral bioavailability is **`25%`** (`Tmax = 0.5 h`, OpenFDA), limited by pH-dependent capsule solubility (impaired by PPIs; mitigated in maleate tablet formulation, PMID:36029150), high-fat meal (`Cmax` `-54%`), CYP3A4 metabolism, and P-gp efflux (PMID:40970085). Rapid elimination with **`t1/2 = 1.4 h`** (`CL/F = 148 L/h`) for parent and `t1/2 = 6.4 h` for active metabolite `ACP-5862` (OpenFDA).
- **Total & Unbound Plasma Cmax (OpenFDA, `100 mg BID`)**:
  - Geometric mean parent **`Cmax = 563 ng/mL` (`1,209 nM` / `1.21 µM` at MW `465.52`, CV `29%`)**, `AUC24h = 1,843 ng·h/mL`; `ACP-5862` `Cmax = 451 ng/mL`.
  - Plasma protein binding is **`97.5%`** (`fu = 0.025`; `98.6%` for `ACP-5862`, OpenFDA) -> **unbound parent `Cmax = 30.2 nM`**.
- **BBB / CSF Penetration**: High polarity (`PSA = 118.51 Å²`, `ALogP 3.31`, `HBD 2`) and P-gp efflux limit passive BBB entry; quantitative human CSF PK was not identified in retrieved studies (only CNS lymphoma/CLL clinical case reports, e.g., PMID:35732356, PMID:42440393, PMID:39866943).

## 2. ChEMBL Properties, Target Potency, and Safety Profile
- **ChEMBL (`CHEMBL3707348`)**: Phase `4`, `oral=true`, `black_box_warning=0`, `withdrawn_flag=false`, first approved `2017`, `MW 465.52`, `ALogP 3.31`, `PSA 118.51`, `0` Ro5 violations, `QED 0.45`.
- **Known Targets vs. EPHX2**: Covalent **BTK (`CHEMBL5251`)** inhibitor (`Kd = 2.6 nM`, `IC50 = 3.0 nM`, `pChEMBL = 8.59`), **Tec (`CHEMBL4246`)** (`Kd = 5.5 nM`), and **ERBB2 (`CHEMBL1824`)** (`Kd = 7.4 nM`). Zero `EPHX2` (`CHEMBL2409`) experimental bioactivity across `842` ChEMBL records; docking `-11.269 kcal/mol` (`STABLE_BINDER 1.049 Å`).
- **Safety**: Long-term CLL follow-up (PMID:41915892) showed atrial fibrillation (`6.1%–9.0%`), hypertension (`23.1%–29.3%`), major hemorrhage (`8.1%–8.2%`), and non-melanoma/other malignancies (`14.1%–17.2%`), alongside fatal disseminated/CNS fungal infections (PMID:42910170, PMID:42740785) and strong CYP3A DDI restrictions (OpenFDA).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `195` total trials (`18` in older/frail oncology cohorts, e.g., `NCT05214183`, PMID:40906922); zero `EPHX2` or non-oncology aging trials.
- **Conclusion**: Low `%F` (`25%`), rapid clearance (`t1/2 = 1.4 h`), and transient `30.2 nM` unbound `Cmax` cannot justify repurposing a covalent `3 nM` BTK immunosuppressant for unvalidated `EPHX2` inhibition.