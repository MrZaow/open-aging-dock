<!-- task_key=pk_cmax_audit:cd38_BROAD_04485 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Trilaciclib -> CD38 (`cd38_BROAD_04485`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, IV-Only Route, and Human Plasma Exposure
- **Clinical Regimen**: FDA-approved **intravenous-only** myeloprotectant (`COSELA`, `oral=false`, `parenteral=true` in ChEMBL): `240 mg/m²` via 30-min IV infusion within `4 h` prior to chemotherapy on chemotherapy days (OpenFDA).
- **Human Plasma PK (OpenFDA, `NCT04902885`, `PMC9338108`)**:
  - **Patient `Cmax` (`240 mg/m²` IV, `NCT04902885`)**: geometric mean **`776–1,007 ng/mL` (`1.74–2.26 µM` at MW `446.56`)**, `AUC0-inf = 2,200–2,878 h·ng/mL`.
  - **Healthy Volunteer `Cmax` (`200–240 mg/m²` IV, `PMC9338108`)**: **`1,603–1,770 ng/mL` (`3.59–3.96 µM`)**, `AUC0-inf = 2,698–3,115 h·ng/mL`.
  - **PPB, Distribution & Elimination (OpenFDA)**: **`69%` protein bound (`fu = 0.31`)**, yielding **unbound `Cmax = 539–699 nM` (patients) to `1,113–1,229 nM` (healthy)**; `Vss = 1,130 L`, `CL = 158 L/h`, **`t1/2 ≈ 14 h`** (`9.1–10.1 h` in `PMC9338108`). Metabolized by AO, CYP3A4, and CYP2C8 (`79.1%` fecal / `14%` renal); inhibits `MATE1`/`MATE2-K`/`OCT1`/`OCT2` (increases metformin `AUC` `1.65-fold`, `PMC9338108`). Direct human CSF PK was not reported (`PSA 91.21 Å²`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL3894860`)**: `max_phase=4.0`, `oral=false`, `parenteral=true`, `black_box_warning=0`, `withdrawn_flag=false`, first approved `2021`, `MW 446.56`, `ALogP 2.72`, `PSA 91.21`, `0` Ro5 violations, `QED 0.64`.
- **Off-Target Cell-Cycle Arrest vs. CD38**: Inhibits **CDK4/cyclin D1 (`IC50 = 0.8–1.0 nM`)**, **CDK2 (`1.66 nM`)**, and **CDK6/cyclin D3 (`4.0 nM`)**, inducing **nearly 100% G1 arrest in bone-marrow HSPCs** (`40%` reduction in marrow proliferation up to `32 h`, `PMID:33595690`, OpenFDA). Zero `CD38` bioactivity (`30` ChEMBL records; docking `-10.524 kcal/mol`, `RMSD 2.399 Å`).
- **Safety Blockers**: IV-only infusion requirement (`oral=false`), transient marrow/T-cell proliferation arrest, and **OpenFDA Warnings & Precautions** for **injection-site reactions/phlebitis/thrombophlebitis**, **acute drug hypersensitivity reactions**, and **interstitial lung disease (ILD)/pneumonitis**, plus **delayed QTc prolongation above `240 mg/m²`** and `≥10%` AST elevation/electrolyte abnormalities.

## 3. ClinicalTrials.gov & Rationale
- **Trials**: `48` total oncology trials (`2` in aging queries); zero `CD38` endpoints.
- **Conclusion**: Parenteral-only administration (`oral=false`), `0.8–4 nM` CDK4/2/6 marrow cell-cycle arrest, ILD/pneumonitis, acute hypersensitivity, and supratherapeutic QTc delay enforce `PK_SAFETY_BLOCK`.