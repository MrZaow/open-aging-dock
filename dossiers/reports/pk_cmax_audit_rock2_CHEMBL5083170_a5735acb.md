<!-- task_key=pk_cmax_audit:rock2_CHEMBL5083170 | type=pk_cmax_audit | verdict=PK_REACHABLE_CHRONIC | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Inaxaplin -> ROCK2 (`rock2_CHEMBL5083170`)

## Verdict: `PK_REACHABLE_CHRONIC`

## 1. Dosing, Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Evaluated orally at `7.5–165 mg` SAD and `15–120 mg` QD MAD ×14 days (`PMID:38600955` / `PMC11006409`, `n=178`), `15 mg` QD (2w) followed by `45 mg` QD (11w) in Phase 2a FSGS (`NCT04340362`, `PMID:36920755`), and up to `96+96` weeks in pivotal Phase 2/3 AMPLITUDE (`NCT05312879`, `n=522`).
- **Verified Human Cmax & PK**:
  - **NCT04340362 Posted Results**: Mean `Cmax = 0.168 µg/mL` (`SD 0.0630`; **`402.5 nM`** at MW `417.39`) at `15 mg` QD and **`0.846 µg/mL` (`SD 0.303`; `2.03 µM`)** at `45 mg` QD.
  - **Phase 1 PK (`PMID:38600955`)**: Dose-proportional PK with low variability, **`t1/2 = 13.3–22.9 h`** supporting QD dosing, minor renal clearance (no renal dose adjustment anticipated), and **no clinically significant CYP3A4 DDI** with midazolam. Numeric `%F` and `fu` are unpublished.
- **BBB Penetration**: `PSA 94.22 Å²` and `4` H-bond donors (`HBD 4`) restrict passive BBB permeability; zero human CNS/CSF PK data exist.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL5083170`)**: `max_phase=2.0`, `first_approval=None`, `MW 417.39`, `ALogP 2.16`, `PSA 94.22`, `HBA 3`, `HBD 4`, `0` Ro5 violations, `QED 0.51`; OpenFDA `404`.
- **Targets vs. ROCK2**: Selective **APOL1** channel inhibitor (`-47.6%` UPCR in Phase 2a, `PMID:36920755`). Zero experimental `ROCK2` bioactivity in ChEMBL (`0` records; docking `-10.448 kcal/mol`).
- **Safety**: Clean Phase 1 profile (`24.6%` AEs vs `22.7%` placebo, all mild/moderate, `0` SAEs, `0` drug discontinuations, no ECG/lab trends; `PMID:38600955`). In `NCT04340362` (`n=16`), `1` SAE occurred (`0` deaths, `0` AE discontinuations).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `6` Phase 1–3 renal/PK trials (`NCT04340362`, `NCT05312879`, `NCT05955872`, `NCT06529796`, `NCT05865171`, `NCT06794996`); `0` aging trials.
- **Conclusion**: Verified micromolar total plasma exposure (`2.03 µM` at `45 mg` QD), `13.3–22.9 h` half-life, clean chronic Phase 1/2 safety, and absence of CYP3A4 DDI justify `PK_REACHABLE_CHRONIC` for peripheral evaluation (pending ROCK2 verification and `fu`/CNS data).