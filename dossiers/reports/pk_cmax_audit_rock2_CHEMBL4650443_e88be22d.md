<!-- task_key=pk_cmax_audit:rock2_CHEMBL4650443 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Vebreltinib -> ROCK2 (`rock2_CHEMBL4650443`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Dosing, Human Plasma Exposure, and BBB Penetration
- **Clinical Dosing & Trials**: Selective Type I **c-MET inhibitor** (`APL-101`, `PLB-1001`, `bozitinib`; `25` CT.gov trials, `23` PK/safety-filtered; OpenFDA `not_found_or_404`), dosed orally at **`200 mg BID`** in METex14 NSCLC (`NCT04258033` KUNPENG, `NCT05989542` KUNPENG-2) and **`300 mg BID`** in high-grade glioma (`PMID:41821581` FUGEN Phase III).
- **Verified Human Plasma PK (`PMID:42348314`, `PMC13296813`, `PMID:42098960`)**:
  - Single **`200 mg` oral dose** in healthy adults (`n=14/arm`): mean **`Cmax = 1,063.36 ± 550.50 ng/mL` (`2.51 µM` at `MW 424.39`)** in induction cohort and **`1,282.71 ± 761.86 ng/mL` (`3.02 µM`)** in inhibition cohort; `AUC0-∞ = 48.83–50.87 µg·h/mL`, median `Tmax = 9–16 h`, **`t1/2 = 20.1 ± 5.3 h`**.
  - `[14C]` mass balance (`n=6`, `200 mg`): `93.0%` recovery (`79.5%` fecal mostly unchanged parent; `13.5%` urinary), major `CYP3A4` N-demethylated metabolite `M2`; rifampin lowered `AUC` `65%–66%`, while itraconazole raised `AUC` `56%` and `Cmax` `46%`. Human `%F` and `fu` were not stated.
- **BBB Penetration**: Clinically active in **CNS glioma**—Phase III FUGEN (`PMID:41821581`, `n=81`) improved median OS (`6.3 vs 3.4 mo`, `HR 0.52`, `P=0.007`) in *PTPRZ1-MET* fusion glioma (`ALogP 3.49`, `PSA 78.72 Å²`, `HBD 0`), with preclinical brain-metastasis suppression (`PMID:39760691`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL4650443`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations, `QED 0.44`.
- **Targets vs. ROCK2**: Inhibits **c-MET (`CHEMBL3717`) at `IC50 = 32.0 nM`** (`pChEMBL = 7.50`); **zero experimental `ROCK2` bioactivity** across `3` ChEMBL records (docking `-10.318 kcal/mol`).
- **Safety Blockers**: Oncology-grade toxicities block chronic geroprotective repurposing—in Phase III FUGEN (`PMID:41821581`), **Grade ≥3 AEs were comparable to chemotherapy (`temozolomide` or `cisplatin/etoposide`)**; MET TKIs cause **peripheral edema** via vascular permeability and hypoalbuminemia (`PMID:40386723`); and a **suspected life-threatening SJS/TEN-like generalized exfoliative dermatitis and severe oral mucositis (`SCORTEN 4`)** occurred with vebreltinib plus aumolertinib (`PMID:43016463`).

## 3. Audit Conclusion
- High systemic exposure (`2.51–3.02 µM` total `Cmax`) saturates `32 nM` c-MET with oncology-grade toxicity (Grade ≥3 AEs, peripheral edema, SJS/TEN signal) and zero ROCK2 data, requiring `PK_SAFETY_BLOCK`.