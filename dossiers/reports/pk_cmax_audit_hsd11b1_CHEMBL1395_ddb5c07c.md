<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL1395 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Methyltestosterone -> 11β-HSD1 (`hsd11b1_CHEMBL1395`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Regimen (OpenFDA)**: Oral `17α`-methylated synthetic androgen formulated in fixed combinations (`Esterified Estrogens and Methyltestosterone` / `Estratest`, cyclic 3 weeks on / 1 week off, short-term menopausal use only) and historical oral androgen replacement (PMID:41562957).
- **PK Parameters (%F, Cmax, Protein Binding)**: Unlike unmodified oral testosterone (`44%` first-pass hepatic clearance requiring `400 mg/day`), `17α`-methylation reduces hepatic first-pass inactivation and prolongs half-life (OpenFDA). However, **quantitative human oral `%F`, total/unbound `Cmax`, and plasma protein binding `%` were not reported** in the retrieved OpenFDA combo labels or EuropePMC abstracts (endogenous testosterone is `98%` bound to SHBG/albumin, OpenFDA, and ChEMBL records high-affinity human **SHBG binding `Kd = 3.72 nM`** for methyltestosterone).
- **BBB Penetration**: Lipophilic (`ALogP 4.27`, `PSA 37.30 Å²`, `HBD 1`), predicted in QSAR models to cross the BBB and placenta (PMID:39852245), with brain neuroendocrine disruption observed in teleost models (PMID:40101593).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL1395`)**: Phase `4` (first approved `1973`), `oral=true`, `topical=true`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 302.46`, `ALogP 4.27`, `PSA 37.30`, `0` Ro5 violations, `QED 0.73`.
- **Targets vs. 11β-HSD1**: Potent **Androgen Receptor (`CHEMBL1871`) agonist** (`Ki = 4.27 nM`, `IC50 = 6.40 nM`, `pChEMBL 8.19–8.37`), plus **Progesterone Receptor (`AC50 = 200 nM` human; `Ki = 33 nM` bovine)** and **Glucocorticoid Receptor (`AC50 = 440 nM`)**. **Zero experimental `HSD11B1` bioactivity** in ChEMBL (`2,117` records; `11` at `pChEMBL >= 5`); docking `-10.443 kcal/mol` (`STABLE_BINDER`, RMSD `2.349 Å`).
- **Safety Blockers (EPMC + OpenFDA)**:
  1. **17α-Alkylated Hepatotoxicity**: Causes **cholestatic liver injury, peliosis hepatis, and benign/malignant hepatic tumors**, which drove clinical abandonment of methyltestosterone in favor of oral testosterone undecanoate (PMID:41562957, PMID:39291780, PMID:36051334).
  2. **Geriatric & Endocrine Risk**: Listed in **AGS Beers Criteria** as Potentially Inappropriate in older adults (PMID:37139824, PMID:22376048); suppresses HPG axis/spermatogenesis (PMID:41869035) and combo labels carry estrogen endometrial cancer BBW (OpenFDA).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `358` total trials (`NCT00493987`, `NCT06084338`, `NCT06689085`), `76` aging queries (`NCT02679274` cycled testosterone in aging); zero `HSD11B1` trials.
- **Conclusion**: Classic `17α`-alkylated hepatotoxicity (cholestasis, peliosis hepatis, liver tumors), Beers Criteria geriatric risk, and `4.3 nM` AR virilization trigger `PK_SAFETY_BLOCK`.