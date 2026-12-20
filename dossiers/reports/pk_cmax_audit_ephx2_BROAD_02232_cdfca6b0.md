<!-- task_key=pk_cmax_audit:ephx2_BROAD_02232 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Capmatinib (INC-280) -> sEH/EPHX2 (`ephx2_BROAD_02232`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: FDA-approved (`Tabrecta`, `2020`, OpenFDA) at **`400 mg` orally twice daily** with or without food for `METex14`-mutated NSCLC.
- **Absorption & Elimination**: Oral absorption **`>70%`** (`Tmax = 1–2 h`, effective `t1/2 = 6.5 h`, `CLss/F = 24 L/h`, `Vss/F = 164 L`, steady-state Day 3 accumulation `1.5×`; CYP3A4 and aldehyde oxidase metabolism; `78%` fecal / `22%` urine, OpenFDA).
- **Total & Unbound Plasma Cmax (`NCT02414139` GEOMETRY mono-1)**: In fasted `400 mg` BID patients, Cycle 1 Day 15 steady-state mean **`Cmax = 5,450 ± 2,560 ng/mL` (`13.18 µM` at MW `413.42`)**, `2h post-dose = 4,100–4,340 ng/mL`, and `Ctrough = 663–727 ng/mL` (`1.60–1.76 µM`), plus metabolite `CMN288` (`1,420 ng/mL`). With **`96%` protein binding (`fu = 0.04`, OpenFDA)**, **unbound steady-state `Cmax ≈ 527 nM`**.
- **BBB / CNS Penetration**: Despite P-gp substrate status (OpenFDA; `PSA 97.96 Å²`), demonstrates clinically meaningful CNS penetration with `41%` intracranial RR in `17` brain-metastatic NSCLC patients (PMID:39214048; `3.0 mo` brain PFS, PMID:39277916) and superior brain PK in glioma models (PMID:38849845).

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL3582305`)**: `MW 413.42`, `ALogP 2.82`, `PSA 97.96`, `0` Ro5 violations, `QED 0.49`, `withdrawn_flag=false` (ChEMBL record unlinked to `Tabrecta` phase 4).
- **Targets vs. EPHX2**: Picomolar **c-MET (`HGFR`)** inhibitor (`IC50 = 0.13 nM`, `pChEMBL = 9.89`). Zero experimental `EPHX2` bioactivity in ChEMBL (`1` record); docking `-11.498 kcal/mol` (`STABLE_BINDER`, `RMSD 2.241 Å`).
- **Safety Blockers**: OpenFDA Warnings/Precautions for **ILD/fatal pneumonitis** (fatal event in PMID:39214048), **hepatotoxicity** (liver failure cessation in PMID:42802808), **pancreatic toxicity**, **photosensitivity**, **embryo-fetal toxicity**, **`49–68%` peripheral edema** (PMID:42728536), **ototoxicity** FAERS signal (PMID:40486073), and `CYP1A2` (`+134%` caffeine AUC) / `P-gp` (`+74%` digoxin `Cmax`) / `BCRP` (`+204%` rosuvastatin `Cmax`) / `MATE1/2K` inhibition.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `60` total (`2` aging/older NSCLC cohorts `NCT04677595`, `NCT06161051`, plus `NCT02414139`, `NCT02520752`); zero EPHX2 trials.
- **Conclusion**: Fatal ILD/pneumonitis, hepatotoxicity, pancreatic/fetal toxicities, severe edema, and `0.13 nM` c-MET oncology activity dictate `PK_SAFETY_BLOCK`.