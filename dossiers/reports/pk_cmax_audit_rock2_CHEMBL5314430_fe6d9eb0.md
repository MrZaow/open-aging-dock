<!-- task_key=pk_cmax_audit:rock2_CHEMBL5314430 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Tinengotinib (TT-00420) -> ROCK2 (`rock2_CHEMBL5314430`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Investigational oral tablet **`10 mg` or `12 mg` once daily** in advanced solid tumors / cholangiocarcinoma (Phase Ib/II `NCT04742959` `PMID:42489683` / `PMC13725326`; `NCT05253053` `PMID:42115188`; Phase 3 `NCT07328919`; OpenFDA `not_found_or_404`).
- **Human Plasma PK (`PMC13725326`, `PMID:38297981`, `PMID:39231890` / `PMC11455736`, `MW = 394.87 g/mol`)**:
  - **Single/Day 1 (`NCT04742959` Arm C)**: `5 mg` `Cmax = 21.3 ng/mL`; `8 mg` `28.6 ng/mL`; `10 mg` `52.1 ± 22.9 ng/mL` (`132 nM`, `t1/2 = 32.7 h`); `12 mg` `46.8 ng/mL` (`Tmax = 2.1–4.1 h`).
  - **Healthy `[14C]` Mass Balance (`10 mg`, `PMID:39231890`)**: `Cmax = 63.3 ± 7.52 ng/mL` (`160 nM`), `AUC0-inf = 1,640 h·ng/mL`, `Tmax = 2.0 h`, `t1/2 = 23.7 h`, `CL/F = 6.20 L/h`, `Vz/F = 210 L`; `92.46%` excreted in feces (`68.65%` unchanged) and `7.11%` in urine via CYP3A4.
  - **Steady-State (Day 15, `PMC13725326`)**: `5 mg QD` `Cmax,ss = 55.2 ng/mL`; `8 mg QD` `89.4 ng/mL`; **`10 mg QD` `Cmax,ss = 107 ± 56.2 ng/mL` (`271 nM`)**; `12 mg QD` `110.6 ng/mL` (`280 nM`; `AR_AUC = 2.8–4.4`, `AR_Cmax = 2.4–3.9`). Preclinical plasma protein binding is high (`PMID:38048851`), but numerical human `%F` and `fu` are unpublished.
- **BBB Penetration**: Preclinical `[14C]` distribution showed tinengotinib **"could not easily pass through the blood-brain barrier"** (`PMID:38048851`; `ALogP 3.83`, `PSA 78.43 Å²`, `HBD 2`, `0` Ro5 violations, `QED 0.54`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL5314430`)**: `max_phase=3.0`, `oral=false`, `parenteral=false`, `black_box_warning=0`, `withdrawn_flag=false`, **`0` ChEMBL bioactivity records** (`0` `ROCK2` or `hERG` data; docking `-10.109 kcal/mol`).
- **Multi-Kinase Activity & Toxicity**: Potently inhibits **Aurora A/B, FGFR1–3, VEGFR2, JAK1/2, and CSF1R** (`PMID:36223547`, `PMID:42489683`). In Phase I (`PMID:38297981`), DLTs were **hypertension (`50.0%` TRAE)** and **palmar-plantar erythrodysesthesia**. In Phase Ib/II (`PMID:42489683`, `N=197`), `81.2%` had TRAEs; in `PMID:42115188`, **tinengotinib-related Grade ≥3 TEAEs occurred in `70.5%`** in Phase II (`66.7%` at `8–10 mg QD`, `100%` at `12 mg QD`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `14` oncology trials (`0` aging-filtered).
- **Conclusion**: Sub-micromolar total exposure (`~271 nM` `Cmax,ss`), poor BBB penetration, and severe Aurora/VEGFR/JAK cytotoxic kinase toxicity (`70.5%` Grade ≥3 TRAEs) enforce `PK_SAFETY_BLOCK`.