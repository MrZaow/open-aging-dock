<!-- task_key=pk_cmax_audit:cd38_BROAD_01553 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: E7449 (Stenoparib) -> CD38 (`cd38_BROAD_01553`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Exposure, and Human Plasma PK
- **Clinical Dosing Regimen**: Investigated orally at `50–800 mg QD` (`NCT01618136`, `PMID:32523090`, **MTD/RP2D = `600 mg QD`**) and `600–800 mg/day` split (`200 mg AM + 400 mg PM` or `400 mg BID`, `NCT03878849`, `NCT03562832`, `NCT05571969`). OpenFDA label: not found.
- **Human Plasma Cmax & PK (`PMC7434893` / `PMID:32523090`)**:
  - Single oral dose `Cmax` scaled roughly linearly from `50 mg` (**`265 ng/mL` = `835 nM`**), `100 mg` (**`284 ng/mL` = `895 nM`**), `200 mg` (**`996 ng/mL` = `3.14 µM`**), and `400 mg` (**`999 ng/mL` = `3.15 µM`**) to `600 mg` MTD (**`2,250 ng/mL` = `7.09 µM` total** at MW `317.35`).
  - `Tmax = 0.5–4 h`, **`t1/2 ≈ 8 h`**, accumulation `Rac < 1.2`, `<1.5%` excreted unchanged in urine. A high-fat meal shifted `Tmax` by `+2 h` and reduced `Cmax` by `60%` (`AUC` `+10%`). Human `%F` and `fu` were not reported in retrieved data.
- **BBB Penetration**: Unquantified clinically (`MW 317.35`, `ALogP 2.39`, `PSA 73.38 Å²`, `HBD 2`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL3644587`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `Ro5=0`, `QED 0.76`.
- **Targets vs. CD38**: Dual **PARP1 (`IC50 = 1.0–2.0 nM`) / PARP2 (`IC50 = 1.0–2.0 nM`)** inhibitor with **DNA-trapping** activity (`PMID:26513298`), plus **tankyrase-1 (`IC50 = 50 nM`)** and **tankyrase-2 (`IC50 = 120 nM`)** inhibition blocking Wnt/β-catenin signaling. Zero `CD38` bioactivity in ChEMBL; docking `-11.146 kcal/mol` (`STABLE_BINDER`, `RMSD 1.664 Å`).
- **Safety Blockers**: In `PMID:32523090`, Grade ≥3 treatment-related fatigue occurred in `17.1%` (`7/41`), with `5` DLTs (**`4` fatigue DLTs at `800 mg` and `1` Grade 3 anaphylactic reaction at `600 mg`**). Chronic nanomolar DNA-trapping PARP1/2 inhibition (`>800–7,000×` `IC50` at clinical `Cmax`) and `50–120 nM` Wnt/tankyrase blockade carry genotoxic, hematologic, and Wnt-axis safety liabilities (`PMID:26513298`, `PMID:39065798`, `PMID:41395847`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `7` oncology trials (`NCT01618136`, `NCT03562832`, `NCT03878849`, `NCT06681220`, `NCT07954843`; `NCT05571969` terminated, `NCT02396433` withdrawn); `0` aging/CD38 studies.
- **Conclusion**: Oncology PARP1/2 DNA-trapping + tankyrase/Wnt suppression and Grade 3 anaphylaxis/fatigue DLTs enforce `PK_SAFETY_BLOCK`.