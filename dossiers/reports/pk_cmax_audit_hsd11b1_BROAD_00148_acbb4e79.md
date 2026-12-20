<!-- task_key=pk_cmax_audit:hsd11b1_BROAD_00148 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Abiraterone -> 11β-HSD1 (`hsd11b1_BROAD_00148`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Oral prodrug **abiraterone acetate** (`Zytiga`, `CHEMBL271227`) **`1,000 mg` once daily on an empty stomach** (`≥2 h` after / `≥1 h` before food), co-administered with **prednisone `5 mg` QD or BID** plus GnRH analog/orchiectomy (OpenFDA).
- **Bioavailability (%F) & Food Effect**: Absolute `%F` is not established (`88%` fecal, `5%` urinary recovery; `55%` unchanged prodrug + `22%` abiraterone in feces; OpenFDA). Food causes a massive **10-fold (`AUC0-inf`) and 17-fold (`Cmax`)** exposure spike with high-fat meals (`5- to 7-fold` with low-fat meals); `Tmax = 2 h`, `t1/2 = 12 ± 5 h`, `Vd = 19,669 ± 13,358 L`, `2×` steady-state accumulation (OpenFDA).
- **Total & Unbound Plasma Cmax (OpenFDA)**: In mCRPC patients at `1,000 mg` QD fasted, active **abiraterone** (`CHEMBL254328`, MW `349.52 g/mol`) reaches steady-state **`Cmax = 226 ± 178 ng/mL` (`646.6 nM`)** and `AUC = 993 ± 639 ng·h/mL` (prodrug `<0.2 ng/mL` in `>99%` of samples). Plasma protein binding is **`>99%`** (albumin and α1-acid glycoprotein), yielding **`unbound Cmax < 6.5 nM`**.
- **BBB / CNS Profile**: Lipophilic (`ALogP 5.40`, `PSA 33.12 Å²`), yet clinical reviews report a low CNS adverse-event profile relative to enzalutamide (PMID:31844181) and quantitative human CSF PK was not retrieved.

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL254328` parent / `CHEMBL271227` acetate)**: Phase `4`, `oral=true`, `black_box_warning=0`, `withdrawn_flag=false`, first approved `2011`, parent `MW 349.52`, `ALogP 5.40`, `PSA 33.12`, `1` Ro5 violation (`ALogP > 5`), `QED 0.46` (acetate).
- **Targets vs. 11β-HSD1**: Potent **CYP17A1** inhibitor (`IC50 = 1.0–4.0 nM`, `pChEMBL = 8.40–8.54`), with secondary inhibition of `CYP11B1` (`1,608 nM`), `CYP11B2` (`1,751 nM`), and `CYP3A4` (`2,704 nM`). Zero experimental `HSD11B1` (`CHEMBL4235`) or `HSD11B2` (`CHEMBL3746`) activity in ChEMBL (`265` parent records); docking `-11.638 kcal/mol` (`MARGINAL_BINDER`).
- **OpenFDA Warnings (`Zytiga`)**: Causes **adrenocortical insufficiency** (requiring chronic exogenous prednisone), **mineralocorticoid excess** (Grade 3–4 hypertension `20%` vs `10%`, hypokalemia `10%` vs `1%` in LATITUDE), **severe/fatal hepatotoxicity**, **embryo-fetal toxicity**, and **severe hypoglycemia** with TZDs/repaglinide, plus systemic sterol/desmosterol dysregulation (PMID:20159824).

## 3. ClinicalTrials.gov & Audit Conclusion
- `491` trials (`6` elderly prostate cancer queries, e.g. `NCT04056754`), all oncologic. Mandatory chronic glucocorticoid co-therapy, CYP17A1 endocrine ablation, severe hepatotoxicity, and `<6.5 nM` unbound exposure establish a clear `PK_SAFETY_BLOCK`.