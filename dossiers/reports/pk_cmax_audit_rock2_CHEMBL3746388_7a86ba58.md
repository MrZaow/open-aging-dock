<!-- task_key=pk_cmax_audit:rock2_CHEMBL3746388 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: TERN-101 (LY2562175) -> ROCK2 (`rock2_CHEMBL3746388`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Investigational oral non-steroidal **FXR agonist** dosed at **`5, 10, or 15 mg` once daily** (tablets) for `12` weeks in Phase 2a NASH (`LIFT`, `NCT04328077`) and **`10 mg QD`** in `DUET` (`NCT05415722`, `PMID:40500414`), after healthy-volunteer `25–150 mg` capsule / `5–25 mg` tablet studies (`PMID:34302449`; OpenFDA `not_found_or_404`).
- **Verified Human Plasma PK (`NCT04328077` Posted Results, `MW = 540.45 g/mol`)**:
  - `5 mg QD` tablet: **`Cmax = 116 ng/mL` (`215 nM`)**, `AUC0-24 = 1,380 h·ng/mL`, `Tmax = 1 h`, `t1/2 = 14.6 h` (`8.7–67.8 h`).
  - `10 mg QD` tablet (`DUET` dose): **`Cmax = 155 ng/mL` (`287 nM`)**, `AUC0-24 = 1,470 h·ng/mL`, `Tmax = 1 h`, `t1/2 = 6.75 h` (`4–7.9 h`).
  - `15 mg QD` tablet: **`Cmax = 389 ng/mL` (`720 nM`)**, `AUC0-24 = 2,510 h·ng/mL`, `Tmax = 0.5 h`, `t1/2 = 6.0 h` (`5.8–11.3 h`).
  - Tablets had ~`5×` higher relative bioavailability than capsules (`5 mg` tablet matched `25 mg` capsule `AUC0-24`; food had no significant effect; `PMID:34302449`). However, **absolute `%F`, plasma protein binding (`fu`), and CSF PK are unpublished**.
- **Hepatic Sequestration & Physicochemical Limits**: Explicitly characterized as a **liver-distributed** agonist (`PMID:34302449`, achieving `91%` C4 suppression at `24 h`). High `MW = 540.45` and extreme **`ALogP = 6.90`** (**`2` Ro5 violations**, `PSA = 80.73 Å²`, **`QED = 0.27`**) predict very high plasma protein binding (`low fu`) and poor CNS penetration.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL3746388`)**: `max_phase=2.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`.
- **Primary Target vs. ROCK2**: Potent **Bile acid receptor (`FXR`, `CHEMBL2047`) agonist (`EC50 = 4.0 nM`, `pChEMBL = 8.40`)** (`GPBAR1/TGR5 EC50 = 1,497 nM`). Zero experimental `ROCK2` or `hERG` bioactivity across `173` ChEMBL records (docking `-9.857 kcal/mol`).
- **Safety Profile (`NCT04328077`)**: `0` deaths; `1/23` serious AE (UTI at `15 mg`) vs `1/26` placebo; dose-related **pruritus** in `3/25` (`5 mg`), `3/26` (`10 mg`), and `4/23` (`15 mg`) vs `0/26` placebo (FXR class effect alongside dyslipidemia noted in `PMID:43163360`).

## 3. Audit Conclusion
- Sub-micromolar total plasma `Cmax` (`215–720 nM`; `287 nM` at `10 mg QD`), hepatic distribution, extreme lipophilicity (`ALogP 6.90`), unpublished `fu`/`%F`, and `4.0 nM` FXR target saturation prevent meaningful systemic/CNS ROCK2 engagement (`PK_LOW_EXPOSURE`).