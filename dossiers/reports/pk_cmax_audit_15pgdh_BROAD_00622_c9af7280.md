<!-- task_key=pk_cmax_audit:15pgdh_BROAD_00622 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Belinostat -> 15-PGDH (`15pgdh_BROAD_00622`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Route of Administration, and Human Plasma PK
- **Clinical Dosing Regimen**: Approved solely for **intravenous** infusion (`Beleodaq`, `oral=false`, `parenteral=true` in ChEMBL): `1,000 mg/m²` IV over 30 minutes once daily on Days 1–5 of a 21-day cycle for relapsed/refractory peripheral T-cell lymphoma (OpenFDA `Beleodaq`; MTD `1,000 mg/m²/d` in Phase I `PMID:18245542`; `600–1,400 mg/m²` in HCC `PMID:22915658`; `800–1,000 mg/m²` in AML/MDS `PMID:39821392`).
- **Clearance, %F, and Protein Binding**: No oral formulation is approved; extensive hepatic UGT1A1 glucuronidation (`CL = 1,240 mL/min`, approaching hepatic blood flow `1,500 mL/min`; plus CYP2A6/2C9/3A4) drives high first-pass loss (`PMID:41878837`, OpenFDA). Elimination **`t1/2 = 1.1 h`** (`0.3–1.3 h` in `PMID:18245542`), linear `Cmax`/AUC (`150–1,400 mg/m²`), Vd approximates total body water, and **`92.9%–95.8%` plasma protein binding** (`fu = 0.042–0.071`) across `500–25,000 ng/mL` (OpenFDA). Exact human `Cmax` values were not printed in the retrieved abstracts.
- **BBB Penetration**: P-gp substrate with limited tissue Vd (OpenFDA) and moderate polarity (`MW 318.35`, `ALogP 2.01`, `PSA 95.50 Å²`, `HBD 3`); parent belinostat has poor CNS profile compared to BBB-penetrant hybrid analogs (`PMID:41599622`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL408513`)**: Phase `4`, `oral=false`, `parenteral=true`, `black_box_warning=0`, `withdrawn_flag=false`, first approved `2014`, `MW 318.35`, `ALogP 2.01`, `PSA 95.50`, `0` Ro5 violations, `QED 0.45`.
- **Targets vs. 15-PGDH**: Pan-HDAC inhibitor (`CHEMBL2093865`) with picomolar/low-nanomolar potency on **HDAC1/2** (`Ki = 0.85 nM`, `pChEMBL = 9.07`), **HDAC3** (`Ki = 1.5 nM`), and **HDAC6** (`Ki = 1.6 nM`); `KCNH2` (`hERG`) `IC50 = 30,000 nM` (`18%` inhibition). Zero experimental `15-PGDH` bioactivity in ChEMBL (`439` total records); docking `-10.349 kcal/mol` (`MARGINAL_BINDER`, `RMSD 3.89 Å`).
- **Safety Blockers**: OpenFDA Warnings & Precautions cite **hematologic toxicity** (thrombocytopenia, neutropenia, anemia; `22.2%` Grade 3/4 neutropenia with carboplatin in `PMID:22366594`), **serious and fatal infections** (pneumonia, sepsis), **hepatotoxicity**, **tumor lysis syndrome**, **GI toxicity**, and **embryo-fetal toxicity** (plus Grade 3 atrial fibrillation and fatigue DLTs in `PMID:18245542`; `PMID:39474124`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `57` total trials (`NCT02680795`, `NCT00878800`, `NCT01839097`, `NCT00431340`), `6` in aging-filtered oncology queries (`NCT00589290`, `NCT01100944`, `NCT02381548`, `NCT00926640`); zero `15-PGDH` or geroprotection studies.
- **Conclusion**: IV-only cytotoxic pan-HDAC inhibition with severe myelosuppression, infection, and hepatic risks (`t1/2 1.1 h`) mandates `PK_SAFETY_BLOCK`.