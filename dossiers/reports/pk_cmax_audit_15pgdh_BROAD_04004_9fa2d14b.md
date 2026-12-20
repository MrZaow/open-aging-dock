<!-- task_key=pk_cmax_audit:15pgdh_BROAD_04004 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: SGX523 -> 15-PGDH (`15pgdh_BROAD_04004`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Trial Regimen & Status**: Tested in `2` Phase 1 oral capsule dose-escalation trials in advanced solid tumors (`NCT00606879`: `60 mg PO BID` intermittent 14d on/7d off; `NCT00607399`: `20 mg PO BID` continuous 28d; both **TERMINATED**). Only `10` total patients were enrolled (`2` intermittent, `8` continuous; `PMID:22547164`). No US FDA label (OpenFDA `404`).
- **PK Parameters (%F, Cmax, fu) & BBB**: Quantitative human `%F`, `Cmax` (`ng/mL`), `fu`, and BBB/CSF values were **not reported** in `PMID:22547164` due to abrupt early termination (`PMID:27804848` notes inferior PK relative to newer analogues). Physicochemically (`MW 359.42`, `ALogP 3.22`, `PSA 73.79 A^2`, `HBD 0`), `SGX523` is rapidly oxidized by human **aldehyde oxidase (AOX)** into the poorly soluble **`2-quinolinone-SGX523`** metabolite (`PMID:37806366`).

## 2. ChEMBL Properties, Potency, and Disqualifying Nephrotoxicity
- **ChEMBL (`CHEMBL1236107`)**: `max_phase=1.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` drug warnings, `0` Ro5 violations, `QED 0.49`.
- **Targets vs. 15-PGDH**: Picomolar **MET (`HGFR`, `CHEMBL3717`) inhibitor** (`Kd = 0.19 nM`, `IC50 = 3.1 nM`), also inhibiting **`NQO2` (`Kd = 124 nM`)** and **`DYRK1A` (`Kd = 780 nM`)**. Zero `15-PGDH` bioactivity (`27` potent ChEMBL records); docking `-9.825 kcal/mol` (`STABLE_BINDER`, `1.543 A`).
- **Clinical Renal Failure (`PMID:22547164`, `PMID:37806366`)**: **All `6/6` patients receiving daily oral doses `>=80 mg/day` developed acute, unexpected renal failure** (rapid elevations in BUN and serum creatinine). Human PK and chimeric humanized-liver mouse/primate studies established that human AOX converts `SGX523` into insoluble `2-quinolinone-SGX523` (two insoluble metabolites absent in rat/dog tox), forming **obstructive crystals in renal tubules and giant cell macrophages**. `SGX523` is permanently discontinued (`PMID:22547164`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `2` terminated Phase 1 trials (`NCT00606879`, `NCT00607399`); zero aging or `15-PGDH` trials.
- **Conclusion**: `100%` (`6/6`) acute obstructive crystal nephropathy / renal failure at `>=80 mg/day` via human AOX metabolism enforces an unequivocal `PK_SAFETY_BLOCK`.