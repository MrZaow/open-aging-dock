<!-- task_key=pk_cmax_audit:nlrp3_BROAD_00257 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Alectinib -> NLRP3 (`nlrp3_BROAD_00257`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: **`600 mg` orally twice daily** (`1,200 mg/day`) with food (`ALECENSA`, OpenFDA).
- **Bioavailability (%F) & PK**: Absolute oral bioavailability is **`37%`** (90% CI `34%–40%`, fed; high-fat meal increases alectinib + M4 `AUC` `3.1-fold`; `Tmax = 4 h`, `t1/2 = 33 h` parent / `31 h` M4, `6-fold` steady-state accumulation by Day 7, `CL/F = 81.9 L/h`, `Vd = 4,016 L`; OpenFDA).
- **Total & Unbound Plasma Cmax**: Steady-state geometric mean **`Cmax,ss = 665 ng/mL` (`1,378 nM` at MW `482.63`; 44% CV)** plus active metabolite M4 `246 ng/mL` (OpenFDA; `NCT01871805` multiple-dose `600 mg BID` fed `Cmax = 670–765 ng/mL`). Human plasma protein binding is **`>99%`** (`fu < 0.01`, OpenFDA), yielding **unbound `Cmax,ss < 13.8 nM`** (`<15.9 nM` in `NCT01871805`).
- **BBB / CSF Penetration**: Not a P-gp or BCRP substrate (OpenFDA); **human CSF concentrations approximate free plasma concentrations** (`<14 nM`; OpenFDA, PMID:38074113 PBPK model).

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL1738797`)**: Phase `4`, `oral=True`, `black_box_warning=0`, `withdrawn_flag=False`, first approved `2015`, `MW 482.63`, `ALogP 4.77`, `PSA 72.36`, `0` Ro5 violations, `QED 0.58`.
- **Targets vs. NLRP3**: Sub-nanomolar **ALK** (`CHEMBL4247`, `IC50 = 0.59 nM`, `pChEMBL = 9.23`; `EML4-ALK IC50 = 2.0 nM`) and **RET** (`CHEMBL2041`, `IC50 = 4.8 nM`) inhibitor. Zero experimental `NLRP3` bioactivity in ChEMBL (`695` records) or EuropePMC; docking `-10.553 kcal/mol` (`STABLE_BINDER`, RMSD `1.578 Å`).
- **Safety Blockers**: OpenFDA Warnings & Precautions span **8 organ toxicities**: **hepatotoxicity** (linked to hepatocyte mitochondrial pyroptosis, PMID:40727921), **ILD/pneumonitis**, **renal impairment**, **bradycardia**, **severe myalgia/CPK elevation**, **hemolytic anemia**, **hypertriglyceridemia/pancreatitis**, and **embryo-fetal toxicity**. In FAERS (`N = 8,602` reports), **`51.1%` were serious adverse events** (PMID:42723825).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `100` total trials (`1` in aging search `NCT04589845`), exclusively oncology (`NCT04302025`, `NCT05987956`).
- **Conclusion**: Multi-organ oncology toxicities (hepatotoxicity, ILD, hemolytic anemia, bradycardia), `<13.8 nM` unbound exposure, and `0.59 nM` ALK inhibition enforce `PK_SAFETY_BLOCK`.