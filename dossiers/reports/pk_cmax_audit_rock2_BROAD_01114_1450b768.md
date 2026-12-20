<!-- task_key=pk_cmax_audit:rock2_BROAD_01114 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Cinacalcet -> ROCK2 (`rock2_BROAD_01114`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `30–180 mg` orally once daily (CKD-sHPT) or `30–90 mg` BID–QID (parathyroid carcinoma/PHPT), taken with food (OpenFDA).
- **Bioavailability (%F) & Food Effect**: Low oral bioavailability **`20%–25%`** due to poor solubility and first-pass metabolism (PMID:32486863); high-fat meal increases `Cmax` **`82%`** and `AUC` **`68%`** (`Tmax = 2–6 h`, biphasic `t1/2 = 6 h` initial / `30–40 h` terminal, `Vd = 1,000 L`, `2–5×` steady-state accumulation, OpenFDA).
- **Total & Unbound Plasma Cmax**: Linear PK over `30–180 mg QD` (OpenFDA). In dialysis patients after `25 mg` oral (`PMID:30935461`), `Cmax = 21.8 ± 18.6 ng/mL` (HD) and `30.9 ± 7.9 ng/mL` (HDF) (`61–86 nM` at MW `357.42`); in transplant patients (`30–60 mg QD`, `PMID:18318784`), `CL/F = 92.8–131.1 L/h` and PTH-lowering **`EC50 = 13 ng/mL` (`36.4 nM`)**, corresponding to typical `30–180 mg` total `Cmax ~70–560 nM`. Plasma protein binding is **`93%–97%`** (`fu = 0.03–0.07`, OpenFDA) -> **unbound `Cmax ~2–39 nM`**.
- **BBB / CSF Penetration**: Highly lipophilic (`ALogP 6.14`, `PSA 12.03 Å²`, `HBD 1`), favoring passive BBB entry, though direct human CSF PK was not identified.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL1201284`)**: Phase `4`, `oral=true`, `black_box_warning=0`, `withdrawn_flag=false`, first approved `2004`, `MW 357.42`, `ALogP 6.14`, `PSA 12.03`, `1` Ro5 violation, `QED 0.52`.
- **Known Targets vs. ROCK2**: Potent **CaSR (`CHEMBL1878`)** allosteric modulator (`EC50 = 4.0 nM`, `pChEMBL = 8.40`), **CYP2D6 (`CHEMBL289`)** inhibitor (`IC50 = 50 nM`), `GLRA1` (`320 nM`), `HTR2C` (`730 nM`). Zero `ROCK2` (`CHEMBL2973`) bioactivity across `260` ChEMBL records; docking `-10.168 kcal/mol` (`md=None`).
- **Safety & DDI Profile**: **Strong CYP2D6 inhibitor** (increases desipramine `AUC` **`+264%`** and `Cmax +75%`, OpenFDA; CNS victim DDI risk in elderly polypharmacy, PMID:42085924); **hypocalcemia** (`32%`, PMID:43030414), severe **GI intolerance** (`68%` nausea, `8%` vomiting, PMID:43030414, PMID:39404956), and null primary composite result in `3,883`-patient EVOLVE trial (PMID:42319888).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `86` total trials (`10` aging/CKD, e.g., `NCT00325104`, `NCT03603444`); zero `ROCK2` endpoints.
- **Conclusion**: Low `%F` (`20%–25%`) and `93%–97%` binding limit unbound `Cmax` to `<40 nM`—insufficient for unvalidated `ROCK2` while saturating `CaSR` (`EC50 = 4 nM`) and `CYP2D6` (`50 nM`).