<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03331 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Pexidartinib -> 15-PGDH (`15pgdh_BROAD_03331`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `250 mg` orally twice daily with a low-fat meal (`11–14 g` fat) per US label (`Turalio`, OpenFDA), or `400 mg` BID fasted in Phase 3 ENLIVEN (`NCT02371369`, PMID:31229240, PMID:32700568).
- **Absorption & Food Effect**: Absolute `%F` is not established in the OpenFDA label (`65%` fecal recovery [`44%` unchanged], `27%` urine metabolites; `Tmax = 2.5 h`, `t1/2 = 26.6 h`, `Vz/F = 187 L`, `CL/F = 5.1 L/h`). High-fat meals increase `Cmax` and `AUC` by `100%` (elevating hepatotoxicity risk), and esomeprazole reduces `Cmax` by `55%` (OpenFDA).
- **Total & Unbound Plasma Cmax**: Steady-state exposure at `400 mg` BID fasted (exposure-equivalent to `250 mg` BID low-fat) reaches mean **`Cmax = 8,625 ± 2,746 ng/mL` (`20.64 µM` at MW `417.82`)** and `AUC0-12h = 77,465 ng·h/mL` (OpenFDA). Protein binding is **`>99%` (`99.9%` HSA, `89.9%` AGP; `fu ≈ 0.001`)**, restricting **unbound `Cmax` to `~20.6 nM`** (up to `<206 nM` at `1%`).
- **BBB Penetration**: Not a P-gp/BCRP substrate (OpenFDA; `ALogP 5.23`, `PSA 66.49 Å²`) and depletes brain microglia in rodents (PMID:36936786, PMID:39475839); human CSF PK is unquantified (`NCT01790503` glioblastoma).

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL3813873`)**: Phase `4`, `oral=true`, **`black_box_warning=1`**, `withdrawn_flag=false`, approved `2019`, `MW 417.82`, `ALogP 5.23`, `PSA 66.49`, `1` Ro5 violation, `QED 0.47`.
- **Potency vs. 15-PGDH**: Potent **`CSF1R`** (`IC50 = 1.7–4.7 nM`, `pChEMBL = 8.33–8.77`), `FLT3`, and `KIT` inhibitor (`BaF3 IC50 = 0.11–0.19 nM`). Zero experimental `15-PGDH` (`HPGD`) activity in ChEMBL (`118` records); docking `-10.33 kcal/mol` (`STABLE_BINDER`, `RMSD 1.715 Å`).
- **Safety Blockers**: FDA **Boxed Warning & REMS** for serious/fatal **hepatotoxicity and vanishing bile duct syndrome** (OpenFDA). In 6-year tREMS surveillance (PMID:43022703), `51/878` (`5.8%`) patients had serious liver injury events (`3%` mixed/cholestatic in PMID:33197285; `844` FAERS reports in PMID:40877383; hepatic study `NCT04635111`); impairs human hepatocyte mitochondria at clinical levels. Also depletes dendritic cells via `FLT3` inhibition (PMID:38266104), causes neutropenia, and induces CYP3A4 (`-59%` midazolam AUC).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `30` total (`3` aging/hepatic/GBM: `NCT01217229`, `NCT04223635`, `NCT01790503`, plus `NCT02371369`, `NCT02777710`); zero `15-PGDH` or geroprotection trials.
- **Conclusion**: Boxed Warning/REMS hepatotoxicity, mitochondrial injury, `CSF1R`/`FLT3` immune ablation, and zero `15-PGDH` potency enforce `PK_SAFETY_BLOCK`.