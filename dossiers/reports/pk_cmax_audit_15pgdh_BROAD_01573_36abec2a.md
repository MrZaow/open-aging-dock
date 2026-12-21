<!-- task_key=pk_cmax_audit:15pgdh_BROAD_01573 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Efatutazone -> 15-PGDH (`15pgdh_BROAD_01573`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Exposure, and Plasma PK
- **Clinical Dosing Regimen**: Tested orally at `0.10–1.15 mg PO BID` (`PMID:22570147`, `NCT00408434`: `0.05–3.2 mg BID`) in advanced solid tumors; global and Japanese Phase 1 trials (`PMID:22570147`, `PMID:25202104`, `PMID:24337768`) established **RP2D = `0.5 mg PO BID`**. OpenFDA label: not found.
- **Human Plasma Cmax & PK**: Dose-proportional systemic exposure (`PMID:25202104`). In `PMID:23589525` (combined with paclitaxel in anaplastic thyroid cancer), median peak blood concentrations were **`8.6 ng/mL` (`17.1 nM` total at MW `502.60`)** for `0.15 mg BID` and **`22.0 ng/mL` (`43.8 nM` total)** for `0.3 mg BID` (extrapolating to low-nanomolar exposure at `0.5 mg BID`). Human `%F`, `t1/2`, and plasma protein binding (`fu`) were not reported in retrieved abstracts.
- **BBB Penetration**: Unquantified (`MW 502.60`, `ALogP 5.04`, `PSA 108.47 Å²`, `HBD 2`, `2` Ro5 violations).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL3545280`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `QED 0.34`.
- **Targets vs. 15-PGDH**: Picomolar/sub-nanomolar **PPARγ (`CHEMBL235`) agonist** (**`EC50 = 0.038 nM`**, `pChEMBL = 10.42`; `1.0 nM` in DRO cells; `IC50 ≈ 0.8 nM` growth inhibition in `PMID:16331265`). Zero `15-PGDH` bioactivity in ChEMBL; docking `-10.46 kcal/mol` (`STABLE_BINDER`, `RMSD 1.258 Å`).
- **Safety Blockers**: Mechanism-based thiazolidinedione (TZD) fluid retention is dose-limiting: peripheral edema occurred in **`53.3%`** (`PMID:22570147`, with `3` fluid-retention DLTs at `0.10`, `0.25`, and `1.15 mg BID`), **`53%`** incl. Grade ≥3 edema and anemia (`PMID:23589525`), and **`80.0%` edema / `100%` weight gain** (`PMID:24337768`). Dose escalation stopped upon PPARγ biomarker saturation.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `12` trials (`NCT00408434`, `NCT00967616`, `NCT00806286`, `NCT02152137`, `NCT02249949`; `3` terminated: `NCT00986440`, `NCT00603941`, `NCT01504490`); `0` aging/15-PGDH trials.
- **Conclusion**: `0.038 nM` PPARγ activation, fluid-retention DLTs, and low-nM RP2D exposure (`17–44 nM` total) mandate `PK_SAFETY_BLOCK`.