<!-- task_key=pk_cmax_audit:ephx2_BROAD_00763 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: BMS-986205 (Linrodostat) -> sEH / EPHX2 (`ephx2_BROAD_00763`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Investigational oral tablet/capsule dosed at `25–400 mg` once daily (`100–200 mg QD` in Phase 1/2 expansion, MTD `200 mg`, PMID:39670852; reduced to `50 mg QD` RP2D in GBM due to transaminase DLTs, `NCT04047706`, PMID:42189896). Not FDA-approved (`OpenFDA` 404).
- **Human Oral Cmax (ClinicalTrials.gov posted PK)**:
  - `NCT02658890` (`Cycle 0 Day 1`): `25 mg -> 94.88 ng/mL` (`231 nM` at MW `410.92`), `50 mg -> 148.98 ng/mL` (`363 nM`), `100 mg -> 349.77 ng/mL` (`851 nM`), with steady-state accumulation index **`AI = 1.36–1.65`**.
  - `NCT03792750` (`100 mg QD`, Chinese cohort): `C0D1 = 596.0 ng/mL` (`1.45 µM`), **`C0D14 steady-state = 701.9 ng/mL` (`1.71 µM`)**, `C1D1 = 781.0 ng/mL` (`1.90 µM`), `Tmax = 2.5 h`, `AI = 1.2`.
- **%F, PPB, & BBB**: Absolute `%F` study `NCT03374228` (`n=7`) completed without posted results; plasma protein binding `%` and CSF concentrations were not quantitatively reported (high lipophilicity `ALogP 6.58` suggests `fu << 0.05`; clinically tested in GBM `NCT04047706`, PMID:42189896).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL4297598` / `CHEMBL4298147`)**: `max_phase=3.0`, `black_box_warning=0`, `withdrawn_flag=False`, `MW 410.92`, **`ALogP 6.58` (`1` Ro5 violation)**, `PSA 41.99`, `QED 0.53`.
- **Targets vs. EPHX2**: Sub-nanomolar **IDO1** heme-site inhibitor (`CHEMBL4685`, `IC50 = 0.5 nM`, `pChEMBL = 9.30`, PMID:33298590; therapeutic threshold exceeded at `≥50 mg`, PMID:39670852) and **OXPHOS** inhibitor (PMID:40550880). Zero experimental `EPHX2` bioactivity in ChEMBL (`0–2` records) or EuropePMC.
- **Safety & Program Blockers**:
  1. **Hepatotoxicity DLT**: Grade 3 transaminase elevations at `50 mg` (`n=2`) and `100 mg` (`n=3`) in GBM (PMID:42189896).
  2. **Severe Systemic Toxicity**: Grade 3/4 AE rates of **`50.1%–63.4%`** across `590` patients (PMID:39670852), `98.9%–100%` any-grade AEs in `NCT02750514`, and markedly worse survival in older GBM patients (`≥65 y: 108.5 vs 368 days`, `HR = 4.8`, `p = 0.032`).
  3. **Clinical Discontinuation**: Phase 3 NSCLC `NCT03417037` **WITHDRAWN**; `NCT02750514` **TERMINATED**.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `25` total trials (`0` in aging search).
- **Conclusion**: Dose-limiting Grade 3 hepatotoxicity at `50–100 mg`, `50–63%` Grade 3/4 AEs, potent IDO1/OXPHOS disruption, and Phase 3 withdrawal mandate `PK_SAFETY_BLOCK`.