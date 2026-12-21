<!-- task_key=pk_cmax_audit:rock2_CHEMBL4217292 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Apinocaltamide -> ROCK2 (`rock2_CHEMBL4217292`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Status & Regulatory**: Unapproved Phase 2 CNS agent (`ACT-709478`, `NBI-827104`; `OpenFDA` `404`, `0` FAERS; note `CX-8998`/`suvecaltamide` is a distinct molecule `CHEMBL1684950`). `6` CT.gov trials for `ACT-709478`/`NBI-827104`: `5` completed (`NCT03165097`, `NCT04123288`, `NCT03239691`, `NCT04880616`, `NCT04625101`) and `1` terminated for business decision (`NCT05301894`). Reported to fail statistical efficacy in essential tremor (`PMID:42744684`).
- **Clinical Dosing & Human PK (`PMID:31004346`, `PMID:31994022`)**:
  - **FIH SAD (`PMID:31004346`, `n=65` healthy males, `1–400 mg` PO)**: `Tmax = 3–4 h` (`≤60 mg`) and `20–28 h` (`>60 mg`), terminal `t1/2 = 36–43 h`, less-than-dose-proportional `Cmax` and `AUC0-∞`, `1.6-fold` food increase in `Cmax` at `60 mg` (unchanged `AUC`), strong plasma-saliva correlation (`P < 0.0001`).
  - **MAD (`NCT03165097`, `PMID:31994022`, `n=46`, `10–100 mg QD`)**: `Tmax = 3.5–4.0 h`, `t1/2 = 45–53 h`, steady state in `5–7 days`, `~3-fold` accumulation, dose-proportional up to `100 mg QD` with up-titration. Weak GI CYP3A4 induction at `60–100 mg` (lowered midazolam AUC, unchanged `t1/2`).
  - **PK Gaps**: Quantitative human `%F`, numeric plasma `Cmax` (`ng/mL`), and human `fu` were **not reported** in retrieved EuropePMC abstracts or CT.gov results (`NCT04625101` posted efficacy/AE data only).
- **BBB Penetration**: Explicitly optimized for brain penetration (`MW 425.41`, `ALogP 3.97`, `PSA 83.60 Å²`, `HBD 1`, `0` Ro5 violations; `PMID:29116786`), suppressing spike-and-wave seizures orally in rodents (`PMID:40165594`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL4217292`)**: `max_phase=2.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `QED 0.65`, `22` total bioactivities.
- **On-Target Potency vs. ROCK2**: Potent triple **T-type calcium channel** (`CHEMBL2362995`) blocker: `Cav3.3` (`CHEMBL5459`, `IC50 = 1.8 nM`, `pChEMBL = 8.74`), `Cav3.1` (`CHEMBL4641`, `IC50 = 6.4 nM`), `Cav3.2` (`CHEMBL5134`, `IC50 = 13.0 nM`). Moderate **hERG (`CHEMBL240`) `IC50 = 5,500 nM` (`5.5 µM`)**. Zero `ROCK2` bioactivity in ChEMBL; docking `-9.936 kcal/mol`.
- **Safety & Tolerability**: Untitrated `30 mg QD` caused a CNS tolerability signal requiring down-titration to `10 mg QD` start; up-titrated dosing to `100 mg QD` was tolerated with dizziness, somnolence, and headache as main AEs and no Holter ECG/lab changes (`PMID:31994022`). In pediatric CSWS (`NCT04625101`, `NCT05301894`), `1/16` and `2/19` experienced SAEs (seizure/seizure cluster/osteomyelitis; `0` deaths).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `6` epilepsy/tremor/healthy trials (`0` aging trials).
- **Conclusion**: Unquantified human `Cmax`, `%F`, and `fu` in public APIs, `1.8–13 nM` pan-Cav3 CNS blockade causing untitrated tolerability limits (`≥30 mg`), `5.5 µM` hERG liability, and zero `ROCK2` bioactivity support `PK_LOW_EXPOSURE`.