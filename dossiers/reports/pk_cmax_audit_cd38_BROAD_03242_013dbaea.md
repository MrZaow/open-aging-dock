<!-- task_key=pk_cmax_audit:cd38_BROAD_03242 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Paliperidone -> CD38 (`cd38_BROAD_03242`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Oral extended-release tablets `3–12 mg/day` once daily (`6 mg/day` initial/recommended; OpenFDA).
- **Bioavailability (%F) & PK**: Absolute oral bioavailability is **`28%`** (`Tmax ≈ 24 h`, `t1/2 ≈ 23 h`, steady state in `4–5 days`, peak:trough `1.7` at `9 mg`; high-fat meal increases `Cmax` `+60%` and `AUC` `+54%`; OpenFDA). `Vd = 487 L`, `59%` excreted unchanged in urine; renal impairment elevates exposure `1.5–4.8-fold` (OpenFDA).
- **Plasma Protein Binding & Cmax**: Plasma protein binding is **`74%`** (`fu = 0.26`, OpenFDA). Quantitative steady-state oral ER `Cmax` (`ng/mL`) was not printed in the retrieved OpenFDA 12.3 excerpt or retrieved EuropePMC abstracts.
- **BBB / CNS Penetration**: Lipophilic central agent (`MW 426.49`, `ALogP 3.08`, `PSA 84.39 Å²`), modulated by **P-gp (`ABCB1`)** (PMID:41582771, PMID:42654075), with amplified neurotoxicity and mortality in elderly dementia patients with BBB breakdown (PMID:43065708).

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL1621`)**: Phase `4`, `oral=True`, **`black_box_warning=1`**, `withdrawn_flag=False`, first approved `2006`, `MW 426.49`, `ALogP 3.08`, `PSA 84.39`, `0` Ro5 violations, `QED 0.69`.
- **Targets vs. CD38**: Potent **5-HT2A** (`CHEMBL224`, `Ki = 0.83 nM`, `pChEMBL = 9.08`) and **D2** (`CHEMBL217`, `Ki = 1.6 nM`, `pChEMBL = 8.80`) antagonist, with broad sub-15 nM monoaminergic off-targets (`α2C 2.7 nM`, `α2B 4.0 nM`, `5-HT7 6.8 nM`, `D3 7.5 nM`, `α1A 11.0 nM`). Zero experimental `CD38` bioactivity in ChEMBL (`282` records) or EuropePMC; docking `-10.634 kcal/mol` (`STABLE_BINDER`, RMSD `1.549 Å`).
- **Safety Blockers**: **FDA Boxed Warning** for **increased mortality in elderly patients with dementia-related psychosis** (OpenFDA), cerebrovascular stroke risk, neuroleptic malignant syndrome, **QT prolongation** (PMID:42678219), **tardive dyskinesia** (PMID:42487657), **neutropenia/leukopenia** (PMID:42924238), falls, orthostatic hypotension, and metabolic syndrome (OpenFDA).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `217` total trials (`NCT00299715`, `NCT00490971`, `NCT00757705`), `8` geriatric/elderly studies (`NCT00085748`, `NCT00752427`, `NCT02374567`), all psychiatric with zero CD38 or NAD+ endpoints.
- **Conclusion**: FDA elderly mortality Boxed Warning, severe neuropsychiatric/cardiac toxicity, and potent monoaminergic blockade with zero CD38 validation yield `PK_SAFETY_BLOCK`.