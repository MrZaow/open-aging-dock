<!-- task_key=pk_cmax_audit:rock2_BROAD_02527 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Linsitinib -> ROCK2 (`rock2_BROAD_02527`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status, Dosing, and Human Plasma Exposure
- **Regulatory & Clinical Status**: Unapproved investigational oral TKI (`CHEMBL1091644`, **no OpenFDA label**). Dosed at **`150 mg` oral BID** continuous (PMID:26972330, PMID:27694157) or `600 mg` QD intermittent MTD (PMID:25208878); failed Phase 2 SCLC (`PFS 1.2 vs 3.0 mo`, `p=0.0001`, PMID:27694157) and Phase 3 ACC (PMID:33075426).
- **Bioavailability (%F) & Clearance**: Rapidly absorbed (`Tmax = 3.0 h`), extensively metabolized (`18` metabolites via oxidation/sulfation; `76.4%` fecal vs `5.44%` urinary recovery, `CL/F = 12.45 L/h`), and rapidly cleared (**`t1/2 = 2.4 h`** [2–6 h], PMID:26972330, PMID:25208878). Absolute `%F` and human plasma protein binding `%` were not reported in retrieved abstracts.
- **Human Plasma Cmax (PMID:26972330, `[14C]-linsitinib 150 mg` oral)**:
  - Median **`Cmax = 1,789 ng/mL` (`4,244 nM` / `4.24 µM` total at MW `421.50`)** (`>1 µM` needed in vitro for ACC cell growth reduction, PMID:27185872). Unbound `Cmax` is lower proportionally to plasma protein binding (`ALogP 4.82`).
- **BBB / CSF Penetration**: `ALogP 4.82`, `PSA 89.33 Å²`, `HBD 2`; no quantitative human CSF PK reported (vascular endothelial IGF1R normalization studied preclinically, PMID:42102817).

## 2. ChEMBL Direct ROCK2 Potency & Safety Blockers
- **ChEMBL (`CHEMBL1091644`)**: Phase `3`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 421.50`, `ALogP 4.82`, `PSA 89.33`, `0` Ro5 violations, `QED 0.44`.
- **Verified Primary Targets vs. Direct ROCK2 Assay**:
  - Potent **IGF1R (`CHEMBL1957`)** (`IC50 = 2.0 nM`, `pChEMBL = 8.70`), **MAPK11 (`CHEMBL3961`)** (`Kd = 10 nM`), **INSR (`CHEMBL1981`)** (`IC50 = 16 nM`), and `ERK1/2` (`28 nM`) inhibitor.
  - **Experimental `ROCK2` (`CHEMBL2973`) bioactivity in ChEMBL**: **`Kd = 30,000 nM` (`30 µM`)** (and `50%` / `-17.21%` screening inhibition)—`7×` above total human `Cmax` (`4.24 µM`) and **`15,000×` weaker** than `IGF1R` (`2 nM`)!
- **Safety**: Dose-limiting toxicities include **grade 3–4 hyperglycemia**, **QTc interval prolongation**, vomiting, fatigue, thrombocytopenia, and AST/ALT elevations (PMID:25208878, PMID:25212606, PMID:27694157).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `27` total trials (`NCT01529684`, `NCT01221077`), `0` aging trials.
- **Conclusion**: Directly measured `ROCK2 Kd = 30 µM` exceeds total clinical `Cmax` (`4.24 µM`) by `7-fold` (`t1/2 = 2.4 h`) while `IGF1R`/`INSR` are fully saturated (`2–16 nM`), confirming `PK_LOW_EXPOSURE`.