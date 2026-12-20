<!-- task_key=pk_cmax_audit:cd38_BROAD_03147 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Olaparib -> CD38 (`cd38_BROAD_03147`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: **`300 mg` orally twice daily** (`600 mg/day`) with or without food (`Lynparza`, OpenFDA; `200 mg` BID for moderate renal impairment).
- **Bioavailability (%F) & Clearance**: Absolute oral `%F` is not established in the US label (`86%` radiolabeled mass-balance recovery over 7 days: `44%` urine, `42%` feces; `Tmax = 1.5 h`, `t1/2 = 14.9 ± 8.2 h`, `CL/F = 7.4 ± 3.9 L/h`, `Vd = 158 ± 136 L`, CYP3A-metabolized; OpenFDA).
- **Total & Unbound Plasma Cmax (OpenFDA)**:
  - Single `300 mg` dose: `Cmax = 5.4 µg/mL` (`32% CV`; `12.43 µM` at MW `434.47 g/mol`), `AUC = 39.2 µg·h/mL`.
  - Steady-state `300 mg` BID (`1.8×` accumulation): **`Cmax = 7.6 µg/mL` (`35% CV`; `17.49 µM`)**, `AUC = 49.2 µg·h/mL`.
  - In vitro plasma protein binding is **`~82%`** (`fu ≈ 0.18`; OpenFDA), yielding **`unbound Cmax ≈ 3.15 µM` (`3,150 nM`)**.
- **BBB / Brain Penetration**: `ALogP 2.35`, `PSA 86.37 Å²`; olaparib is an **ABCB1/P-gp efflux substrate** (PMID:27415012, PMID:32347934) with poor intact BBB penetration compared to niraparib (PMID:30647846, PMID:41023116). In the Phase I **OPARATIC** recurrent glioblastoma study (PMID:32347934), olaparib achieved `496 nM` median in tumor core (`71/71` specimens) and `512.3 nM` in tumor margin (`21/21` specimens).

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL521686`)**: Phase `4`, `oral=true`, `black_box_warning=0`, `withdrawn_flag=false`, first approved `2014`, `MW 434.47`, `ALogP 2.35`, `PSA 86.37`, `0` Ro5 violations, `QED 0.68`.
- **Targets vs. CD38**: Potent **PARP1 (`IC50 = 4.0–6.0 nM`), PARP2 (`IC50 = 1.0 nM`), and PARP3** inhibitor (`pChEMBL = 8.22–9.00`). Zero experimental `CD38` (`CHEMBL4660`) bioactivity across `2,083` ChEMBL records; docking `-10.901 kcal/mol` (`STABLE_BINDER`, `1.902 Å`). Note that PARP1 inhibition preserves intracellular NAD+ indirectly (PMID:33353981, PMID:42063312), rather than via CD38 inhibition.
- **OpenFDA Warnings (`Lynparza`)**: Despite `black_box_warning=0`, carries severe fatal/serious oncology warnings: **Myelodysplastic Syndrome/Acute Myeloid Leukemia (MDS/AML)** in `1.2%` (`26/2,219` patients; **`54%` [`14/26`] fatal**), **pneumonitis** (`1.0%`, some fatal), **venous thromboembolism / pulmonary embolism** (`8%` in mCRPC), **hepatotoxicity / DILI**, **Grade ≥3 AEs in `54%`** (`17%` anemia, PMID:25366685), and **embryo-fetal toxicity**.

## 3. ClinicalTrials.gov & Audit Conclusion
- `507` trials (`10` elderly/aging cancer queries such as `NCT07695259`), all oncologic. Genotoxic DNA-repair blockade causing fatal MDS/AML, pneumonitis, and VTE enforces `PK_SAFETY_BLOCK` despite high `3.15 µM` unbound exposure.