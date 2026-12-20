<!-- task_key=pk_cmax_audit:15pgdh_BROAD_00206 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Adavivint (Lorecivivint) -> 15-PGDH (`15pgdh_BROAD_00206`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Route of Administration, and Human Plasma Exposure
- **Clinical Formulation & Route**: Lorecivivint (`SM04690`, `CHEMBL4297639`, `max_phase=3.0`, `oral=false`, OpenFDA `404`) is formulated strictly as an **intra-articular (IA) knee suspension** dosed at **`0.07 mg` in `2 mL`** (`0.03–0.23 mg` in dose-finding; `NCT02095548`, `NCT03122860`, `NCT05603754`, `PMID:39808288`, `PMID:39808286`). There is **no oral formulation or human oral `%F`**.
- **Systemic Plasma `Cmax` & Unbound Exposure (`PMID:37902943`)**: In an open-label PK interaction study (`n=40` healthy volunteers receiving IA `0.07 mg` lorecivivint + IA triamcinolone 7 days apart), **plasma lorecivivint concentrations were below the limit of quantification (`<0.100 ng/mL` = `<0.20 nM` total at MW `505.56 g/mol`) in ALL participants at ALL time points out to Day 22**. Human plasma protein binding `%` is unquantified given absent systemic exposure.
- **BBB Penetration**: High MW (`505.56`), extreme lipophilicity (`ALogP 6.35`, `2` Ro5 violations), high `PSA` (`112.24 A^2`, `HBD 3`, `QED 0.24`), and IA-restricted delivery preclude systemic or CNS/CSF exposure.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL4297639`)**: `max_phase=3.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` drug warnings, `2` Ro5 violations (`MW > 500`, `ALogP > 5`), `QED 0.24`.
- **Targets vs. 15-PGDH**: Ultra-potent **CLK/DYRK kinase inhibitor**: **`DYRK1A` (`EC50 = 5.0 nM`, `Kd = 19.95 nM`)**, **`CLK1` (`Kd = 5.89 nM`)**, **`CLK2` (`EC50 = 6.0 nM`, `IC50 = 7.8 nM`)**, **`CLK4` (`21 nM`)**, **`CLK3` (`44.3 nM`)**, **`DYRK1B` (`89 nM`)**, and **`GSK3B` (`Kd = 155 nM`)**. Zero `15-PGDH` bioactivity (`33` potent ChEMBL records); docking `-10.448 kcal/mol` (`STABLE_BINDER`, `1.521 A`).
- **Safety & Efficacy**: IA `0.07 mg` showed placebo-like AE/SAE rates (`5.4%` non-treatment-related SAEs in extension `PMID:39755925`), but failed primary pain/structural endpoints in Phase 3 OA-10 (`PMID:39808288`) and OA-11 (`PMID:39808286`) and meta-analyses (`PMID:42402776`, `PMID:42753488`), with `NCT04931667` terminated by sponsor decision.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `12` knee osteoarthritis IA trials (`NCT02095548`, `NCT03122860`, `NCT03928184`, `NCT05603754`, `NCT03706521`, `NCT04931667`); zero systemic or `15-PGDH` trials.
- **Conclusion**: Non-oral IA microdosing (`0.07 mg`) producing undetectable human plasma levels (`<0.100 ng/mL` = `<0.20 nM`) and poor oral-druglikeness (`2` Ro5 violations) establish `PK_LOW_EXPOSURE`.