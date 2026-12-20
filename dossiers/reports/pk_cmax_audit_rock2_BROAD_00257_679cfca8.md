<!-- task_key=pk_cmax_audit:rock2_BROAD_00257 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Alectinib -> ROCK2 (`rock2_BROAD_00257`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: **`600 mg` orally twice daily with food** (`1,200 mg/day`; `Alecensa`, OpenFDA; `450 mg` BID in severe hepatic impairment).
- **Bioavailability (%F) & Clearance**: Absolute oral **`%F = 37%`** (`90% CI: 34–40%`) under fed conditions (`3.1-fold` AUC increase with high-fat meal; `Tmax = 4 h`, `t1/2 = 33 h`, `CL/F = 81.9 L/h`, `Vd = 4,016 L`, `6×` accumulation, `98%` fecal excretion; OpenFDA).
- **Total & Unbound Plasma Cmax (OpenFDA)**: In ALK+ NSCLC patients at `600 mg` BID fed, geometric mean steady-state **`Cmax,ss = 665 ng/mL` (`44% CV`; `1,378 nM` at MW `482.63 g/mol`)**, plus active metabolite M4 `246 ng/mL` (`45% CV`, `AUC` ratio `0.40`). Plasma protein binding is **`>99%`** (`fu < 0.01`; OpenFDA), yielding **`unbound Cmax < 13.8 nM`**.
- **BBB / CSF Penetration**: Parent alectinib is **not a P-gp or BCRP substrate** (OpenFDA); CSF concentrations in ALK+ NSCLC patients **approximate estimated unbound plasma levels** (`<13.8 nM`, OpenFDA; `PMID:27324494` reported CSF-to-serum ratio `0.001–0.003`; `PMID:36638566` measured CSF trough `≥3.37 ng/mL` [`7.0 nM`] with BSA stabilization), driving robust CNS metastasis control (PMID:28586279, PMID:26708155).

## 2. ChEMBL Direct Negative Proof (`ROCK2`) and Safety Warnings
- **ChEMBL (`CHEMBL1738797`)**: Phase `4`, `oral=true`, `black_box_warning=0`, `withdrawn_flag=false`, first approved `2015`, `MW 482.63`, `ALogP 4.77`, `PSA 72.36`, `0` Ro5 violations, `QED 0.58`.
- **Direct Experimental `ROCK2` Inactivity**: In ChEMBL Kinobeads profiling (`CHEMBL3991871` / `CHEMBL3991601`), alectinib was directly tested against human **`ROCK2` (`CHEMBL2973`)** and measured **`Kd > 30,000 nM` (`>30 µM`, `Inactive`)** (and `ROCK1 Kd > 30,000 nM`), whereas primary targets **ALK (`IC50 = 1.9–5.3 nM`)** and **RET (`IC50 = 4.8 nM`)** are potently inhibited (`>2,170-fold` gap vs `<13.8 nM` unbound `Cmax`). Docking `-9.919 kcal/mol` (`md_verdict: null`) is a false positive.
- **OpenFDA Warnings (`Alecensa`)**: **Hepatotoxicity in `41%` (`61%` in ALINA; Grade ≥3 `4.7–8%`)**, **ILD/pneumonitis**, **severe renal impairment**, **bradycardia**, **severe myalgia/CPK elevation**, **hemolytic anemia**, **hypertriglyceridemia/pancreatitis**, and **embryo-fetal toxicity**.

## 3. ClinicalTrials.gov & Audit Conclusion
- `100` trials (`1` aging-indexed solid tumor study `NCT04589845`), all oncology. Experimental proof of `ROCK2 Kd > 30,000 nM` paired with `<13.8 nM` unbound plasma/CSF exposure decisively establishes `PK_LOW_EXPOSURE`.