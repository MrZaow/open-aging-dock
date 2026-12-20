<!-- task_key=pk_cmax_audit:rock2_CHEMBL113051 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Gimatecan -> ROCK2 (`rock2_CHEMBL113051`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral PK, and BBB Access
- **Clinical Development & Regimen**: Unapproved Phase 2 lipophilic camptothecin analog (`ST1481`, `LBQ707`, `CHEMBL113051`, `max_phase=2.0`, OpenFDA not found). Dosed orally at `0.8–7.2 mg/m²/cycle` (MTD `4.5, 5.6, and 6.4 mg/m²` for 1-, 2-, and 3-week schedules q28d in `n=108`, `PMID:17150998`) and `1.0–1.22 mg/m²/day` x5 days q28d in recurrent glioblastoma (`NCT00032903`, `PMID:23232808`).
- **Human PK & Lactone Stability**: Displays a **prolonged human plasma `t1/2 ≈ 77 h`** causing substantial multi-day drug accumulation (`PMID:17150998`). Circulates predominantly (`80–100%`) as the active intact lactone across a `5–200 ng/mL` validated human assay range with negligible `ST1698` metabolite (`PMID:19553057`). Numerical human `Cmax`, absolute `%F`, `fu`/PPB, and human CSF levels were not reported in retrieved abstracts.
- **BBB Penetration**: Despite preclinical orthotopic brain tumor activity (`PMID:30275200`) and `ALogP 3.23` (`PSA 103.01 Å²`), the Phase II oral recurrent GBM trial (`PMID:23232808`, `n=29`) showed minimal efficacy (`12%` 6-month PFS).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL113051`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `MW 447.49`, `ALogP 3.23`, `PSA 103.01`, `HBD 1`, `0` Ro5 violations, `QED 0.29`.
- **Targets vs. ROCK2**: Cytotoxic **DNA Topoisomerase I (`CHEMBL1781`) inhibitor** (`NON-PROTEIN TARGET IC50 = 15.0 nM`, `NCI-H460 IC50 = 15.0 nM`, `HT-29 IC50 = 56.0 nM`, HCC `IC50 = 12.1–1,085 nM`, `PMID:28030910`). Zero `ROCK2` bioactivity across `51` ChEMBL records; docking `-10.027 kcal/mol` (`md_verdict: null`).
- **Safety Blockers**: Severe **dose-limiting myelosuppression** — in Phase II GBM (`PMID:23232808`), `4/10` patients at `1.22 mg/m²/d` developed **Grade 4 hematologic toxicity** requiring reduction to `1.0 mg/m²/d`, with overall **Grade 3/4 thrombocytopenia (`17.2%`), leukopenia (`17.2%`), and neutropenia (`10.3%`)**; thrombocytopenia was similarly dose-limiting in `108` Phase I solid-tumor patients (`PMID:17150998`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `12` oncology trials (`NCT00032903`, `NCT00033202`, `NCT00420485`, `NCT00493571`), `0` aging trials.
- **Conclusion**: Cytotoxic Topoisomerase I DNA damage with severe Grade 3/4 myelosuppression over a `~77 h` half-life forces `PK_SAFETY_BLOCK`.