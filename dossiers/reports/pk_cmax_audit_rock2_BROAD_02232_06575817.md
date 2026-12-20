<!-- task_key=pk_cmax_audit:rock2_BROAD_02232 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: INC-280 (Capmatinib) -> ROCK2 (`rock2_BROAD_02232`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: **`400 mg` orally twice daily** (`800 mg/day`) with or without food (`TABRECTA`, OpenFDA).
- **Absorption & PK**: Oral absorption estimated **`>70%`** (`Tmax = 1–2 h`, `t1/2 = 6.5 h`, steady state by Day 3 with `1.5×` accumulation, `CL/F = 24 L/h`, `Vd = 164 L`; metabolized by `CYP3A4` and aldehyde oxidase; `78%` feces, `22%` urine; OpenFDA).
- **Total & Unbound Plasma Cmax (ClinicalTrials.gov posted PK)**:
  - `NCT03647488` (`400 mg BID`): **`Cmax = 3,260 ng/mL` (`7,904 nM` at MW `412.43`; `Tmax = 1.42 h`)**.
  - `NCT04139317` (`400 mg BID`): **`Cmax = 2,730 ng/mL` (`6,619 nM`; `Tmax = 1.33 h`)**.
  - Plasma protein binding is **`96%`** (`fu = 0.04`, OpenFDA), yielding **unbound `Cmax = 265–316 nM`**.
- **BBB / CNS Penetration**: In vitro P-gp substrate (OpenFDA), yet achieves clinically active brain/CNS exposure in MET-altered NSCLC brain metastases (PMID:40799414, PMID:41981677; `100%` intracranial DCR in `n=4`, PMID:33545388) and high-grade glioma (`400 mg BID` RP2D, PMID:39925637, PMID:42130628, PMID:38849845).

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL3188267` `CAPMATINIB` / `CHEMBL3582305`)**: Phase `4`, `oral=True`, `black_box_warning=0`, `withdrawn_flag=False`, first approved `2020`, `MW 412.43`, `ALogP 3.43`, `PSA 85.07`, `0` Ro5 violations, `QED 0.49`.
- **Targets vs. ROCK2**: Picomolar **c-MET (`HGFR`, `CHEMBL3717`)** inhibitor (`IC50 = 0.13 nM`, `Kd = 0.30 nM`, `pChEMBL = 9.52–9.89`), with `>15,000-fold` selectivity over the next ChEMBL hit (`CDKL5 Kd = 2,042 nM`). Zero `ROCK2` bioactivity in ChEMBL (`354` records) or EuropePMC; `md_verdict: null`.
- **Safety & DDI Blockers**: In `GEOMETRY mono-1` (`N = 373`, OpenFDA), **serious adverse reactions occurred in `53%` of patients**, including **fatal/severe ILD/pneumonitis**, **hepatotoxicity**, **pancreatic toxicity**, **hypersensitivity**, **acute kidney injury**, and **severe peripheral edema/multi-organ intolerance** (PMID:43005273; `79` FAERS signals, PMID:39889151). Strongly inhibits **BCRP** (rosuvastatin `Cmax +204%`, `AUC +108%`), **CYP1A2** (caffeine `AUC +134%`), **P-gp** (digoxin `Cmax +74%`, `AUC +47%`), and **MATE1/2K** (OpenFDA).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `60` total trials (`1` in aging search `NCT04677595`), exclusively oncology (`NCT05243641` and `NCT05435846` terminated early due to toxicity/DLTs).
- **Conclusion**: Despite `265–316 nM` unbound `Cmax` and CNS access, `53%` SAEs, ILD/hepatotoxicity/pancreatic/renal toxicities, major DDIs, and `0.13 nM` c-MET blockade enforce `PK_SAFETY_BLOCK`.