<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03982 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Selinexor -> 15-PGDH (`15pgdh_BROAD_03982`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Regimen (OpenFDA `XPOVIO`)**: `100 mg` orally once weekly (with bortezomib/dexamethasone) or `80 mg` orally on Days 1 & 3 each week (with dexamethasone).
- **Bioavailability (%F) & Kinetics**: Absolute `%F` is not quantified in the US label; `Tmax <= 4 h`, `t1/2 = 6–8 h`, `Vd/F = 133 L`, `CL/F = 18.6 L/h`, no clinically relevant accumulation, food-independent, and minimal CYP3A4 DDI (UGT/GST clearance; OpenFDA).
- **Total & Unbound Plasma Cmax (OpenFDA)**: Single-dose mean (SD) **`Cmax = 693 (201) ng/mL` (`1.56 µM`, `1,563 nM` at MW `443.31`)** at `100 mg`, **`680 (124) ng/mL` (`1.53 µM`)** at `80 mg`, and `442 ng/mL` (`997 nM`) at `60 mg`. With **`95%` plasma protein binding** (`fu = 0.05`, OpenFDA; `>95%` by ultrafiltration LC-MS/MS, PMID:40733127), **unbound `Cmax = 78 nM` (`100 mg`) / `77 nM` (`80 mg`)**.
- **BBB Penetration**: Crosses the blood-brain barrier (`ALogP 3.39`, `PSA 97.62 Å²`; not a P-gp/BCRP substrate, OpenFDA) with preclinical/clinical activity in CNS lymphoma, glioblastoma, and ependymoma (PMID:42080900, PMID:42865590, PMID:41957790), though quantitative human CSF concentrations were absent in retrieved abstracts.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL3545185`)**: Phase `4` (first approved `2019`), `oral=true`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 443.31`, `ALogP 3.39`, `PSA 97.62`, `0` Ro5 violations, `QED 0.36`.
- **Target vs. 15-PGDH**: Potent **Exportin-1 (`XPO1`, `CHEMBL5661`)** inhibitor (`EC50 = 12.0 nM`, `Kd = 18.74 nM`, `IC50 = 34.0 nM`, `pChEMBL 7.47–7.92`). **Zero experimental `15-PGDH` bioactivity** in ChEMBL (`150` records; `19` at `pChEMBL >= 5`). Docking `-10.535 kcal/mol` (`STABLE_BINDER`, RMSD `2.462 Å`). Preclinical anti-progerin/senescent glioma studies reflect `XPO1` pharmacology (PMID:42524887, PMID:42919430).
- **Safety Blockers (OpenFDA + EPMC)**: Warnings & Precautions include **severe thrombocytopenia, neutropenia, severe GI toxicity (nausea/vomiting/diarrhea/anorexia/weight loss), hyponatremia, serious infections, neurological toxicity (dizziness/confusion impairing driving), cataracts, and embryo-fetal toxicity** (`52.9%` Grade >=3 TEAEs in TOUCH, PMID:42438166; STORM/BOSTON, PMID:42909298).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `207` total trials (`NCT06853678`, `NCT06225310`, `NCT04216329`), `9` aging/older oncology trials (`NCT05028348`, `NCT02212561`); zero `15-PGDH` or non-oncology aging trials.
- **Conclusion**: Cytotoxic `XPO1` nuclear-export blockade (`12–19 nM` vs `78 nM` unbound `Cmax`) driving Grade >=3 cytopenias, hyponatremia, and neurotoxicity enforces `PK_SAFETY_BLOCK`.