<!-- task_key=pk_cmax_audit:15pgdh_BROAD_02861 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Mocetinostat -> 15-PGDH (`15pgdh_BROAD_02861`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Dosing, Oral PK, and BBB Profile
- **Development & Dosing**: Unapproved Phase 2 oral benzamide Class I/IV HDAC inhibitor (`MGCD0103`; OpenFDA not found). Administered orally at **`70–110 mg` three times weekly (TIW)** in 28-day cycles (`NCT00358982`, `NCT02236195`, `NCT02805660`; `PMID:22033282`, `PMID:30570744`, `PMID:36890020`).
- **Human Plasma PK**: In `NCT02805660` (`50–90 mg` TIW), Cycle 1 Day 1 1-h post-dose geometric mean plasma concentrations were **`19.85 ng/mL` (`50.1 nM` at `50 mg`)**, **`106.61 ng/mL` (`268.9 nM` at `70 mg`)**, and **`92.56 ng/mL` (`233.5 nM` at `90 mg`)**, decaying to `0.91–1.02 ng/mL` pre-dose (`2.3–2.6 nM`). In `NCT02236195` (`70–90 mg` TIW, `PMID:30570744`), dose-normalized `Cmax` was lower at `0.2 ng/mL/mg` (`~14–18 ng/mL` = `35–45 nM`). Rat oral `%F = 29.3%` (`PMID:24588344`); quantitative human `%F`, `t1/2`, `fu`, and human CSF PK were not reported (`PSA 105.82 Å²`, `HBD 3`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL272980`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 396.45`, `ALogP 3.99`, `PSA 105.82`, `HBD 3`, `0` Ro5 violations, `QED 0.43`.
- **Off-Target Cytotoxicity vs. 15-PGDH**: Potent **HDAC1** (`Ki = 9.0 nM`, `pChEMBL = 8.05`), **HDAC2** (`IC50 = 22.0 nM`, `Ki = 32.4 nM`), and **HDAC3/NCoR1** (`IC50 = 22.0 nM`) inhibitor; direct `hERG` `IC50 > 30,000 nM` (`30%` inhibition), though `PMID:42193911` showed mocetinostat downregulates cardiac `Kcnh2`/`Kcnq1` via HDAC3 inhibition and prolongs QT in mice. Zero `15-PGDH` bioactivity across `133` ChEMBL records, and MD pose is **`UNSTABLE_EJECTED` (`RMSD 4.824 Å`)**.
- **Safety Blockers**: Enrollment in clinical trials was **temporarily suspended in 2008** over cardiac/pericardial complications (`PMID:21554162`); `NCT02805660` (`n=83`) recorded **pericardial effusion (`3` SAEs)**, **pericarditis (`3` SAEs)**, **cardiac tamponade (`1` SAE)**, and **atrial fibrillation (`3` SAEs)**, and `PMID:30473623` reported a serious pericardial AE. In `NCT00358982` (`PMID:22033282`), `24%` discontinued for AEs (`17%` Grade 3/4 neutropenia, `22%` fatigue, `17%` pneumonia); `NCT02236195` had `82%` treatment interruptions (`PMID:30570744`); and rat study `PMID:26464683` showed dose-dependent hepatotoxicity.

## 3. ClinicalTrials.gov & Rationale
- **Trials**: `23` total trials (`2` in aging-filtered queries: `NCT00666497` terminated, `NCT02805660`); zero `15-PGDH` studies.
- **Conclusion**: Pericardial effusion/tamponade, HDAC3-mediated QT liability, myelosuppression/pneumonia, `9 nM` HDAC1–3 cytotoxicity, and `UNSTABLE_EJECTED` docking mandate `PK_SAFETY_BLOCK`.