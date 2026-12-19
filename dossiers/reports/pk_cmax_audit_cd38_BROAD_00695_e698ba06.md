<!-- task_key=pk_cmax_audit:cd38_BROAD_00695 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Bictegravir -> CD38 (`cd38_BROAD_00695`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `50 mg` orally once daily with or without food, formulated exclusively in fixed-dose combinations (`Biktarvy`: BIC/FTC/TAF `50/200/25 mg`, PMID:28867497, PMID:28867499, OpenFDA; or BIC/lenacapavir `75/50 mg`, PMID:42954667).
- **Bioavailability (%F) & Absorption**: Absolute `%F` is not established in the US label (no IV formulation; mass balance recovers `35%` urine, `60.3%` feces; high-fat meal increases `AUC` 24%, `Cmax` 13%; `Tmax = 2–4 h`, `t1/2 = 17.3 h`, OpenFDA). Metal cations reduce exposure up to `79%` via chelation (PMID:41313173).
- **Total & Unbound Plasma Cmax**: Steady-state mean (`%CV`) total **`Cmax = 6.15 µg/mL` (`13,690 nM` at MW `449.39`)** and `Ctrough = 2.61 µg/mL` (`5,808 nM`) (OpenFDA). However, plasma protein binding is **`>99%`** (albumin and α1-acid glycoprotein; PMID:32868324, OpenFDA), with measured human clinical unbound fractions of **`0.33%`** (range `0.11–0.92%`, PMID:34508640) and **`0.11%`** postpartum (PMID:42090286).
  - **Unbound plasma `Cmax`** = `13,690 nM × (0.0011–0.0033)` = **`15–45 nM`** (upper `<137 nM` at `1%`).
  - Steady-state intracellular PBMC-to-plasma ratio is **`0.038`** (`89% CV`, PMID:43012514).
- **BBB / CSF Penetration**: Limited CNS penetration (`PSA 100.87 Å²`; ABCB1/P-gp efflux substrate, PMID:39009738). In `24` patients with HIV CNS impairment (PMID:34508640), median unbound CSF bictegravir was **`4.4 ng/mL` (`9.8 nM`, range `1.6–9.6 ng/mL`)** (CSF unbound fraction `34%`).

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL3989866`)**: Phase `4`, `oral=true`, `black_box_warning=0` (single agent), `withdrawn_flag=false`, first approved `2018`, `MW 449.39`, `ALogP 1.63`, `PSA 100.87`, `0` Ro5 violations, `QED 0.74`.
- **Targets vs. CD38**: Potent **HIV-1 integrase** (`CHEMBL3471`) inhibitor (`EC50 = 1.0–3.1 nM`, `IC50 = 7.5 nM`, `pChEMBL 8.12–9.00`); inhibits **SLC22A2/OCT2** (`IC50 = 487 nM`, `pChEMBL = 6.31`). Zero CD38 activity in ChEMBL (`26` records; `assigned_target_hits=[]`); docking `-10.899 kcal/mol` (`MARGINAL_BINDER`).
- **Safety**: `Biktarvy` carries an FDA **Boxed Warning** for post-treatment acute exacerbation of Hepatitis B (OpenFDA), is contraindicated with dofetilide and rifampin, and is associated with INSTI-class weight gain (PMID:31606734). PBPK modeling supports standard dosing in elderly PLWH (PMID:33521960).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `146` total trials (`27` in aging/older PLWH queries, e.g. `NCT04222283` age >65y, `NCT06717581` age ≥60y DDIs), all HIV-focused; none target CD38 or NAD+ metabolism.
- **Conclusion**: Severe plasma protein binding (`fu = 0.11–0.33%`) restricts free plasma (`15–45 nM`), PBMC, and CSF (`9.8 nM`) bictegravir well below plausible engagement of unvalidated `MARGINAL_BINDER` CD38.