<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL1170 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Testosterone Propionate -> 11β-HSD1 (`hsd11b1_CHEMBL1170`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Route of Administration, and Human PK
- **Clinical Formulation & Regulatory Status**: Phase 4 injectable androgen ester (`oral=false`, `parenteral=true`, first approved `1974` in ChEMBL), controlled as a **Schedule III** substance in the US and **Class C** drug in the UK (`PMID:41745854`). OpenFDA exact search for `testosterone propionate` returned not found (legacy intramuscular oil ester; modern US labels cover testosterone pellets/gels/undecanoate).
- **Esterase Hydrolysis & PK**: Administered intramuscularly (`PMID:42219501`), **not orally bioavailable**. Once absorbed, intact propionate ester is rapidly cleaved by blood and tissue esterases to free testosterone (demonstrated in `10` human subjects where ester levels dropped significantly ex vivo in serum vs NaF-stabilized plasma, `PMID:42219501`; `PMID:41898445`). Quantitative human `%F`, intact-ester `Cmax`, `fu`, and human CSF PK were absent from retrieved EuropePMC abstracts. Lipophilic (`MW 344.50`, `ALogP 4.84`, `PSA 43.37 Å²`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL1170`)**: Phase `4`, `oral=false`, `parenteral=true`, `black_box_warning=0`, `withdrawn_flag=false`, first approved `1974`, `MW 344.50`, `ALogP 4.84`, `PSA 43.37`, `0` Ro5 violations, `QED 0.67`.
- **Targets vs. 11β-HSD1**: Sub-nanomolar **Androgen Receptor (`CHEMBL1871`) agonist** (`Ki = 0.25 nM`, `pChEMBL = 9.60`; mouse `EC50 = 2.8 nM`, human `IC50 = 18.0 nM`), with potent off-target activity on **CYP17A1** (`IC50 = 56.0 nM`), **Glucocorticoid receptor** (`AC50 = 109.0 nM`), and **Progesterone receptor** (`AC50 = 328.0 nM`), plus `MAO-A`/`COX-1/2` (`AC50 = 10,000 nM`) and `KCNH2` (`AC50 = 30,000 nM`). Zero `HSD11B1` bioactivity in ChEMBL (`226` records); docking `-10.785 kcal/mol` (`STABLE_BINDER`, `RMSD 1.619 Å`).
- **Safety Blockers**: Supraphysiological/exogenous androgen exposure drives **prostatic hyperplasia** (standard preclinical BPH-induction agent at `3 mg/kg/day`, `PMID:43030201`, `PMID:41745854`, `PMID:42797523`), **HPG-axis suppression**, **erythrocytosis**, **virilization**, **adverse lipid changes**, **blood pressure elevation**, and **myocardial hypertrophy** (`PMID:43027978`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `54` total trials (`7` in aging-filtered queries, e.g., `NCT06689085`, `NCT02081300`, `NCT00847314`, `NCT04983940`), evaluating testosterone replacement/hypogonadism or prostate cancer; zero `HSD11B1` endpoints.
- **Conclusion**: Parenteral-only Schedule III androgen ester cleaved to testosterone with `0.25 nM` AR potency and severe endocrine/prostatic/CV risks triggers `PK_SAFETY_BLOCK`.