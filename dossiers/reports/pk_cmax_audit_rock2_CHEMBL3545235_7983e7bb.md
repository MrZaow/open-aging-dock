<!-- task_key=pk_cmax_audit:rock2_CHEMBL3545235 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Simotinib -> ROCK2 (`rock2_CHEMBL3545235`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Status & Regulatory**: Unapproved Phase 3 investigational **EGFR (ErbB1)** tyrosine kinase inhibitor (`SIM6802`, `OpenFDA` `404`, `0` FAERS; `2` CT.gov trials: `NCT01469910` Phase 1 healthy `n=63` COMPLETED, `NCT01772732` Phase 1b NSCLC `n=30/41` UNKNOWN).
- **Human Plasma Cmax & PK (`PMID:24440798`, `PMID:31191007` / `PMC6525002`)**:
  - **Healthy volunteers (`PMID:24440798`, `n=12`)**: Single oral dose yielded `Cmax = 254.79 ± 98.30 µg/L` (`ng/mL` = **`508.6 nM`** at MW `500.96`), `Tmax = 1.71 ± 0.48 h`, `t1/2 = 5.37 ± 2.32 h`, `AUC0-inf = 1,329.95 ± 517.42 µg·h/L`.
  - **Phase 1b NSCLC MAD (`NCT01772732`, `100–650 mg BID x 28 days`, `N=41`, `PMC6525002`)**:
    - Day 1 single-dose `Cmax`: `56.5` (`100 mg`), `333.0` (`200 mg`), `552.5` (`300 mg`), `566.4` (`400 mg`), `514.5` (`500 mg`), `828.5 ng/mL` (`650 mg` = `1,654 nM`).
    - Steady-state multiple-dose `Cmax`: **`130.3 ± 70.3 ng/mL` (`260 nM` at `100 mg BID`)**, `447.0 ± 258.8 ng/mL` (`892 nM` at `200 mg`), **`1,519.0 ± 1,132.8 ng/mL` (`3,032 nM` at `300 mg`)**, `767.9 ± 338.1 ng/mL` (`1,533 nM` at `400 mg`), `1,396.0 ± 534.8 ng/mL` (`2,787 nM` at `500 mg`), `650.8 ± 234.7 ng/mL` (`1,299 nM` at `650 mg`); `Tmax = 1–4 h`, multi-dose `t1/2 = 6.2–13.0 h`. Exposure plateaued without consistent dose-proportionality above `300 mg`. Quantitative `%F` and human `fu` were not reported.
- **BBB Penetration**: `MW 500.96`, `ALogP 4.39`, `PSA 77.97 Å²`, `HBD 1`, `1` Ro5 violation. Not a P-gp substrate (acts as P-gp inhibitor, `PMID:26766493`). Clinically CNS-active: `5/18` (`27.8%`) NSCLC patients with brain metastases achieved partial response at `500–650 mg BID` (`PMC6525002`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL3545235`)**: `max_phase=3.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `QED 0.51`, `0` experimental ChEMBL bioactivities.
- **Target Gap vs. ROCK2**: Selective **EGFR (ErbB1)** (`CHEMBL203`) inhibitor; zero `ROCK2` bioactivity (`0` records; docking `-10.043 kcal/mol`).
- **Safety Blockers (`PMC6525002`, `PMID:24522198`)**:
  - In `NCT01772732` (`N=41`), `95.1%` experienced AEs: **diarrhea (`56.1%`)**—driven by simotinib-induced loss of intestinal tight-junction `afadin-6` and non-selective paracellular gut permeability (`PMID:24522198`)—**rash (`41.5%`), pruritus (`24.4%`), fatigue (`24.4%`), anemia (`22.0%`), elevated aminotransferases (`19.5%`), hyperbilirubinemia (`17.1%`), and neutropenia**.
  - **Grade ≥3 AEs occurred in `17.1%` (`7/41`)**, SAEs in `4.8%` (`2/41`, with `1` treatment-phase death at `400 mg`), and cardiovascular toxicity at `≥400 mg` (hypotension `<90/60 mmHg`, bradycardia, dose reduction).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `2` oncology/healthy Phase 1 trials (`NCT01469910`, `NCT01772732`), `0` aging trials.
- **Conclusion**: Oncology EGFR-TKI toxicities (`56.1%` diarrhea via gut barrier disruption, `41.5%` rash, `19.5%` LFT elevations, `17.1%` grade ≥3 AEs, cardiovascular events at `≥400 mg`) and zero `ROCK2` potency compel `PK_SAFETY_BLOCK`.